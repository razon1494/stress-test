"""Supervised neural detectors: pretrained RoBERTa detector for inference, and
notes for the DeBERTa-v3 fine-tune (train on Kaggle, ~2 GPU-h; training data
must be CLEAN text only, split by source document — see data/splits.py).
"""

from __future__ import annotations

from functools import lru_cache

import numpy as np

from stress_test.detectors.base import Detector


@lru_cache(maxsize=2)
def _clf_pipeline(model_name: str):
    from transformers import pipeline

    # max_length must be explicit: DeBERTa-v3's tokenizer has no real
    # model_max_length, so bare truncation=True truncates nothing and long
    # docs OOM the O(L^2) disentangled attention on small GPUs
    return pipeline(
        "text-classification", model=model_name, truncation=True, max_length=512, top_k=None
    )


class TransformerDetector(Detector):
    """Wraps any HF text-classification detector checkpoint — pretrained hub
    models or a local fine-tune. ``machine_label`` is the class name that means
    'machine-generated' for that checkpoint (the OpenAI RoBERTa detector uses
    'Fake'; our own fine-tunes use 'machine')."""

    def __init__(
        self,
        model_name: str = "openai-community/roberta-base-openai-detector",
        machine_label: str = "Fake",
        name: str = "roberta_openai",
    ):
        self.model_name = model_name
        self.machine_label = machine_label
        self.name = name

    def _logits(self, texts: list[str]) -> list[dict[str, float]]:
        results = _clf_pipeline(self.model_name)(texts, batch_size=8, function_to_apply="none")
        by_label = [{r["label"]: r["score"] for r in scores} for scores in results]
        if by_label and self.machine_label not in by_label[0]:
            raise ValueError(
                f"label '{self.machine_label}' not in {sorted(by_label[0])}; "
                f"set machine_label for {self.model_name}"
            )
        return by_label

    def score(self, texts: list[str]) -> np.ndarray:
        """Logit margin, not probability: probabilities saturate at 1.0 in
        float32, exactly where a 1%-FPR threshold has to discriminate."""
        return np.asarray([
            row[self.machine_label] - max(v for k, v in row.items() if k != self.machine_label)
            for row in self._logits(texts)
        ])

    def predict_proba(self, texts: list[str]) -> np.ndarray:
        return 1.0 / (1.0 + np.exp(-self.score(texts)))


@lru_cache(maxsize=1)
def _desklib(model_name: str):
    """Encoder + mean pooling + one linear unit, as published on the model card."""
    import torch
    from huggingface_hub import hf_hub_download
    from safetensors.torch import load_file
    from transformers import AutoConfig, AutoModel, AutoTokenizer

    config = AutoConfig.from_pretrained(model_name)
    weights = load_file(hf_hub_download(model_name, "model.safetensors"))
    encoder = AutoModel.from_config(config).float()
    encoder.load_state_dict(
        {k.removeprefix("model."): v for k, v in weights.items() if k.startswith("model.")})
    head = torch.nn.Linear(config.hidden_size, 1)
    head.load_state_dict({"weight": weights["classifier.weight"], "bias": weights["classifier.bias"]})
    device = "cuda" if torch.cuda.is_available() else "cpu"
    return AutoTokenizer.from_pretrained(model_name), encoder.eval().to(device), head.to(device)


class DesklibDetector(Detector):
    """desklib/ai-text-detector-v1.01 (2025), a DeBERTa-v3-large detector
    trained on many generators. Score = raw logit."""

    name = "desklib"

    def __init__(self, model_name: str = "desklib/ai-text-detector-v1.01"):
        self.model_name = model_name

    def score(self, texts: list[str]) -> np.ndarray:
        import torch

        tokenizer, encoder, head = _desklib(self.model_name)
        out: list[float] = []
        for i in range(0, len(texts), 8):
            batch = tokenizer(texts[i:i + 8], return_tensors="pt", padding=True,
                              truncation=True, max_length=768).to(encoder.device)
            with torch.no_grad(), torch.autocast(encoder.device.type, dtype=torch.bfloat16):
                hidden = encoder(**batch).last_hidden_state
            mask = batch["attention_mask"].unsqueeze(-1).float()
            with torch.no_grad():
                pooled = (hidden.float() * mask).sum(1) / mask.sum(1).clamp(min=1e-9)
                out.extend(head(pooled).squeeze(-1).tolist())
        return np.asarray(out)
