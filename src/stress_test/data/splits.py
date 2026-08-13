"""Contamination-safe splitting.

Rules (any violation invalidates the benchmark — tests enforce rule 1):
1. Split by doc_id: a source document and ALL its machine/transformed
   counterparts land in exactly one split.
2. Assignment is a deterministic hash of doc_id — stable across runs and
   machines, no RNG state to lose.
3. OOD slices additionally hold out entire generators / domains.
4. Transformed variants exist ONLY in test; detector training sees clean
   train-split data only.
5. Threshold calibration is held out from evaluation: every "test*" bucket
   has a disjoint "calib*" sibling, carved out by an INDEPENDENT hash (not a
   sub-range of the primary one), so calibration selection doesn't correlate
   with the primary train/val/test assignment. Detectors are calibrated on
   "calib*" documents only and evaluated on "test*" documents only — no
   document is ever used for both, closing the in-sample calibration leak.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

SPLITS = ("train", "val", "calib", "test")


def _primary_bucket(doc_id: str) -> float:
    """UNSALTED — bit-for-bit identical to the pre-calib-split hash formula.
    Train/val membership must never move: models already trained on the old
    train split (e.g. models/deberta_hc3) stay valid only if this is stable."""
    digest = hashlib.sha256(doc_id.encode()).hexdigest()
    return int(digest, 16) % 10_000 / 10_000


def _salted_bucket(doc_id: str, salt: str) -> float:
    """Independent hash for decisions that must NOT correlate with the
    primary bucket (e.g. calib-vs-test selection within the test pool)."""
    digest = hashlib.sha256(f"{salt}:{doc_id}".encode()).hexdigest()
    return int(digest, 16) % 10_000 / 10_000


def assign_split(doc_id: str, train: float = 0.7, val: float = 0.1, calib_of_test: float = 0.35) -> str:
    bucket = _primary_bucket(doc_id)
    if bucket < train:
        return "train"
    if bucket < train + val:
        return "val"
    return "calib" if _salted_bucket(doc_id, "calib") < calib_of_test else "test"


def _ood_split(doc_id: str, kind: str, calib_of_test: float) -> str:
    return (
        f"calib_ood_{kind}" if _salted_bucket(doc_id, f"calib_ood_{kind}") < calib_of_test
        else f"test_ood_{kind}"
    )


def build_manifest(
    records: list,
    holdout_generators: tuple[str, ...] = (),
    holdout_domains: tuple[str, ...] = (),
    calib_of_test: float = 0.35,
) -> dict:
    """doc_id -> split. OOD holdouts go to dedicated test slices regardless of
    their hash bucket, with their own calib/test carve-out so per-domain and
    per-generator thresholds are also held out (see module docstring, rule 5)."""
    # NOTE: OOD branches use plain assignment (not setdefault) so they always
    # win over a sibling record's in-distribution assignment, regardless of
    # which record for a shared doc_id is iterated first (human/machine pairs
    # share doc_id but differ in `generator`, so order is not guaranteed).
    manifest: dict[str, str] = {}
    for record in records:
        if record.generator in holdout_generators:
            manifest[record.doc_id] = _ood_split(record.doc_id, "generator", calib_of_test)
        elif record.domain in holdout_domains:
            manifest[record.doc_id] = _ood_split(record.doc_id, "domain", calib_of_test)
        else:
            manifest.setdefault(
                record.doc_id, assign_split(record.doc_id, calib_of_test=calib_of_test)
            )
    return manifest


def save_manifest(manifest: dict, path: str | Path) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "n_docs": len(manifest),
        "checksum": hashlib.sha256(
            json.dumps(manifest, sort_keys=True).encode()
        ).hexdigest(),
        "assignments": manifest,
    }
    path.write_text(json.dumps(payload, indent=2), encoding="utf-8")


def load_manifest(path: str | Path) -> dict:
    payload = json.loads(Path(path).read_text(encoding="utf-8"))
    return payload["assignments"]


def subsample_doc_pairs(records: list, limit: int) -> list:
    """Deterministic doc-level subsample for laptop-scale runs: keeps
    human/machine pairs intact and is stable across machines (hash order,
    no RNG state)."""
    doc_ids = sorted(
        {r.doc_id for r in records},
        key=lambda d: hashlib.sha256(d.encode()).hexdigest(),
    )
    keep = set(doc_ids[:limit])
    return [r for r in records if r.doc_id in keep]
