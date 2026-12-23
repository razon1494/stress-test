"""The zero-shot scores are computed a few positions at a time to save GPU
memory. These tests compare them with the formulas applied in one piece."""

import numpy as np
import pytest

torch = pytest.importorskip("torch")
transformers = pytest.importorskip("transformers")

from stress_test.detectors import zero_shot  # noqa: E402

VOCAB = 40


class _LetterTokenizer:
    def __call__(self, text, return_tensors, truncation, max_length):
        ids = [ord(c) % VOCAB for c in text][:max_length]
        return {"input_ids": torch.tensor([ids])}


def _tiny_model(seed):
    torch.manual_seed(seed)
    config = transformers.GPT2Config(vocab_size=VOCAB, n_positions=512, n_embd=16,
                                     n_layer=1, n_head=2)
    return transformers.GPT2LMHeadModel(config).eval()


@pytest.fixture
def models(monkeypatch):
    built = {"a": _tiny_model(0), "b": _tiny_model(1)}
    monkeypatch.setattr(zero_shot, "_causal_lm", lambda name: (_LetterTokenizer(), built[name]))
    return built


def _full_logprobs(model, text):
    ids = _LetterTokenizer()(text, "pt", True, 512)["input_ids"]
    with torch.no_grad():
        logits = model(input_ids=ids).logits[0][:-1].float()
    return torch.log_softmax(logits, dim=-1), ids[0][1:]


# shorter than one chunk, exactly on a chunk boundary, and several chunks long
TEXTS = ["short text", "x" + "ab" * (zero_shot.POSITIONS_PER_CHUNK // 2), "The cat sat. " * 30]


def test_perplexity_matches_the_formula(models):
    expected = []
    for text in TEXTS:
        logprobs, targets = _full_logprobs(models["a"], text)
        expected.append(float(logprobs[range(len(targets)), targets].mean()))
    np.testing.assert_allclose(zero_shot.PerplexityDetector("a").score(TEXTS), expected, rtol=1e-5)


def test_fast_detect_gpt_matches_the_formula(models):
    expected = []
    for text in TEXTS:
        logprobs, targets = _full_logprobs(models["a"], text)
        probs = logprobs.exp()
        mean = (probs * logprobs).sum(-1)
        variance = (probs * logprobs**2).sum(-1) - mean**2
        observed = logprobs[range(len(targets)), targets].sum()
        expected.append(float((observed - mean.sum()) / variance.sum().sqrt()))
    np.testing.assert_allclose(zero_shot.FastDetectGPT("a").score(TEXTS), expected, rtol=1e-4)


def test_binoculars_matches_the_formula(models):
    expected = []
    for text in TEXTS:
        observer, targets = _full_logprobs(models["a"], text)
        performer, _ = _full_logprobs(models["b"], text)
        log_ppl = -observer[range(len(targets)), targets].mean()
        cross_entropy = -(performer.exp() * observer).sum(-1).mean()
        expected.append(float(-log_ppl / cross_entropy))
    np.testing.assert_allclose(zero_shot.BinocularsLite("a", "b").score(TEXTS), expected, rtol=1e-5)
