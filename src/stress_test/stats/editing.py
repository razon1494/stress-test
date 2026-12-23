"""Paired statistics for the editing study.

Two choices matter here:

- The unit of resampling is the WRITER, because ICNALE and W&I writers
  contribute more than one essay.
- Intervals resample the calibration writers as well as the test writers. The
  threshold is an estimate (a 99th percentile), and intervals that treat it as
  known are too narrow.
"""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np

N_BOOT = 2000
N_PERM = 100_000


def threshold_at(clean_human_scores: Sequence[float], alpha: float) -> float:
    """Flag when score > threshold; at most ``alpha`` of these scores exceed it."""
    scores = np.asarray(clean_human_scores, dtype=float)
    if scores.size == 0:
        raise ValueError("need clean human scores to set a threshold")
    return float(np.quantile(scores, 1.0 - alpha, method="higher"))


def _codes(labels: Sequence) -> tuple[np.ndarray, int]:
    unique, codes = np.unique(np.asarray(labels), return_inverse=True)
    return codes, len(unique)


def _draw_weights(codes: np.ndarray, n_clusters: int, rng: np.random.Generator) -> np.ndarray:
    """How often each row appears when clusters are resampled with replacement."""
    return np.bincount(rng.integers(0, n_clusters, n_clusters), minlength=n_clusters)[codes]


def bootstrap_thresholds(
    calib_scores: Sequence[float], calib_writers: Sequence, alpha: float,
    n_boot: int = N_BOOT, seed: int = 0,
) -> np.ndarray:
    """Threshold re-estimated on resampled calibration writers."""
    scores = np.asarray(calib_scores, dtype=float)
    order = np.argsort(scores)
    ordered = scores[order]
    codes, n_clusters = _codes(calib_writers)
    codes = codes[order]
    rng = np.random.default_rng(seed)
    out = np.empty(n_boot)
    for b in range(n_boot):
        cumulative = np.cumsum(_draw_weights(codes, n_clusters, rng))
        position = np.ceil((cumulative[-1] - 1) * (1.0 - alpha))
        out[b] = ordered[np.searchsorted(cumulative, position, side="right")]
    return out


def _interval(draws: np.ndarray) -> list[float]:
    return [float(x) for x in np.quantile(draws, [0.025, 0.975])]


def flag_rate(
    scores: Sequence[float], writers: Sequence, threshold: float,
    boot_thresholds: np.ndarray, seed: int = 1,
) -> dict:
    """Share of texts flagged, with an interval over writers and calibration."""
    values = np.asarray(scores, dtype=float)
    codes, n_clusters = _codes(writers)
    rng = np.random.default_rng(seed)
    draws = np.empty(len(boot_thresholds))
    for b, t in enumerate(boot_thresholds):
        w = _draw_weights(codes, n_clusters, rng)
        draws[b] = (w * (values > t)).sum() / w.sum()
    return {"rate": float((values > threshold).mean()), "ci": _interval(draws),
            "flagged": int((values > threshold).sum()), "n": int(values.size),
            "writers": n_clusters}


def writer_sign_flip_p(change: Sequence[float], writers: Sequence,
                       n_perm: int = N_PERM, seed: int = 2) -> float:
    """Two-sided test that editing does not change flagging. Each writer's total
    change keeps or flips its sign as a block."""
    codes, n_clusters = _codes(writers)
    totals = np.bincount(codes, weights=np.asarray(change, dtype=float), minlength=n_clusters)
    totals = totals[totals != 0]
    if totals.size == 0:
        return 1.0
    rng = np.random.default_rng(seed)
    observed = abs(totals.sum())
    hits, done, block = 0, 0, 10_000
    while done < n_perm:
        size = min(block, n_perm - done)
        signs = rng.integers(0, 2, (size, totals.size)) * 2 - 1
        hits += int((np.abs(signs @ totals) >= observed - 1e-9).sum())
        done += size
    return (hits + 1) / (n_perm + 1)


def paired_editing_effect(
    before: Sequence[float], after: Sequence[float], writers: Sequence,
    threshold: float, boot_thresholds: np.ndarray, seed: int = 1,
) -> dict:
    """False-accusation rate before and after editing the same essays."""
    x, y = np.asarray(before, dtype=float), np.asarray(after, dtype=float)
    if x.shape != y.shape:
        raise ValueError("before and after must describe the same essays")
    codes, n_clusters = _codes(writers)
    flagged_before, flagged_after = x > threshold, y > threshold
    rng = np.random.default_rng(seed)
    draws = np.empty((len(boot_thresholds), 3))
    for b, t in enumerate(boot_thresholds):
        w = _draw_weights(codes, n_clusters, rng)
        pre, post = (w * (x > t)).sum() / w.sum(), (w * (y > t)).sum() / w.sum()
        draws[b] = pre, post, post - pre
    change = flagged_after.astype(float) - flagged_before
    return {
        "n": int(x.size), "writers": n_clusters,
        "before": float(flagged_before.mean()), "before_ci": _interval(draws[:, 0]),
        "after": float(flagged_after.mean()), "after_ci": _interval(draws[:, 1]),
        "diff": float(change.mean()), "diff_ci": _interval(draws[:, 2]),
        "newly_flagged": int((~flagged_before & flagged_after).sum()),
        "cleared": int((flagged_before & ~flagged_after).sum()),
        "p": writer_sign_flip_p(change, writers),
    }
