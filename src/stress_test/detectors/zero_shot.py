"""Zero-shot statistical detectors: perplexity threshold, Fast-DetectGPT
(analytic sampling discrepancy), Binoculars. Lazy torch imports; model sizes
chosen for Kaggle free tier (see docs/zero_budget_plan.md).

NOTE: Binoculars here defaults to a small same-tokenizer pair
('Binoculars-lite'); the original paper uses falcon-7b / falcon-7b-instruct.
Report the deviation explicitly in the paper.
"""

from __future__ import annotations

from functools import lru_cache

import numpy as np

from stress_test.detectors.base import Detector

POSITIONS_PER_CHUNK = 64


@lru_cache(maxsize=3)
def _causal_lm(model_name: str):
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer

    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForCausalLM.from_pretrained(model_name)
    model.eval()
    if torch.cuda.is_available():
        model = model.to("cuda")
    return tokenizer, model


def _next_token_logits(model_name: str, text: str):
    """Returns (logits, tokens they predict) for one text, on the model device."""
    import torch

    tokenizer, model = _causal_lm(model_name)
    ids = tokenizer(text, return_tensors="pt", truncation=True, max_length=512)
    ids = {k: v.to(model.device) for k, v in ids.items()}
    with torch.no_grad():
        logits = model(**ids).logits[0]
    return logits[:-1], ids["input_ids"][0][1:]


def _logprob_chunks(targets, *logits):
    """Yields (targets, log-probabilities per model) a few positions at a time.
    For a 150k vocabulary, the matrices for a whole text do not fit on a 6 GB
    card next to two models."""
    import torch.nn.functional as F

    for start in range(0, len(targets), POSITIONS_PER_CHUNK):
        part = slice(start, start + POSITIONS_PER_CHUNK)
        yield targets[part], *(F.log_softmax(x[part].float(), dim=-1) for x in logits)


def _observed(logprobs, targets):
    return logprobs.gather(-1, targets.unsqueeze(-1)).squeeze(-1)


class PerplexityDetector(Detector):
    """score = -mean NLL: machine text is (typically) low-perplexity under a
    reference LM, so higher score = more machine-like."""

    name = "perplexity"

    def __init__(self, model_name: str = "gpt2"):
        self.model_name = model_name

    def score(self, texts: list[str]) -> np.ndarray:
        out = []
        for text in texts:
            logits, targets = _next_token_logits(self.model_name, text)
            total = sum(_observed(lp, t).sum() for t, lp in _logprob_chunks(targets, logits))
            out.append(float(total) / len(targets))
        return np.asarray(out)


class FastDetectGPT(Detector):
    """Analytic conditional sampling discrepancy (Bao et al., ICLR 2024):
    d = (sum log p(x_t) - sum mu_t) / sqrt(sum var_t), with mu/var taken under
    the model's own next-token distribution. Higher = more machine-like."""

    name = "fast_detect_gpt"

    def __init__(self, model_name: str = "gpt2-large"):
        self.model_name = model_name

    def score(self, texts: list[str]) -> np.ndarray:
        out = []
        for text in texts:
            logits, targets = _next_token_logits(self.model_name, text)
            surplus = variance = 0.0
            for t, logprobs in _logprob_chunks(targets, logits):
                probs = logprobs.exp()
                mu = (probs * logprobs).sum(-1)
                surplus = surplus + (_observed(logprobs, t) - mu).sum()
                variance = variance + ((probs * logprobs.square()).sum(-1) - mu.square()).sum()
            out.append(float(surplus / variance.clamp(min=1e-8).sqrt()))
        return np.asarray(out)


class BinocularsLite(Detector):
    """B(x) = PPL_observer(x) / X-PPL(observer, performer): near 1 for machine
    text, higher for human (Hans et al., ICML 2024). score = -B so that higher
    = more machine-like, matching the Detector convention.

    Observer/performer must share a tokenizer."""

    name = "binoculars_lite"

    def __init__(self, observer: str = "gpt2", performer: str = "distilgpt2",
                 name: str = "binoculars_lite"):
        self.observer = observer
        self.performer = performer
        self.name = name

    def score(self, texts: list[str]) -> np.ndarray:
        out = []
        for text in texts:
            obs_logits, targets = _next_token_logits(self.observer, text)
            perf_logits, _ = _next_token_logits(self.performer, text)
            log_ppl = cross_entropy = 0.0
            for t, observer, performer in _logprob_chunks(targets, obs_logits, perf_logits):
                log_ppl = log_ppl - _observed(observer, t).sum()
                # observer's predictions under the performer's distribution
                cross_entropy = cross_entropy - (performer.exp() * observer).sum()
            # both are sums over the same positions, so the means' ratio is the same
            out.append(float(-log_ppl / cross_entropy.clamp(min=1e-8)))
        return np.asarray(out)
