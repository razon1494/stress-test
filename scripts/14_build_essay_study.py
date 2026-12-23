"""Stage 14: build the editing-study corpus.

Writes, under --out (git-ignored; ICNALE and W&I must not be redistributed):
  clean.jsonl           unedited human essays, HC3 pairs, machine essays
  split_manifest.json   doc_id -> train | val | calib | test
  conditions/*.jsonl    pro_edit, annotator_edit, gpt4_polish (same doc_ids)

HC3 plays two roles only: training data for the supervised detectors and a
general-text calibration pool. Its train/val assignment is unchanged.

Usage: python scripts/14_build_essay_study.py
"""

import argparse
from collections import Counter
from dataclasses import replace
from pathlib import Path

from stress_test.data import build_manifest, save_manifest
from stress_test.data.essays import (
    assign_essay_split,
    check_no_leakage,
    drop_duplicate_texts,
    load_icnale,
    load_liang,
    load_wi_locness_essays,
    normalize_format,
)
from stress_test.data.sources import load_hc3, load_jsonl, write_jsonl

HC3_CORE_PER_DOMAIN = 500
HC3_WITH_CALIBRATION_PER_DOMAIN = 900
SPLIT_PRIORITY = {"train": 0, "val": 1, "test": 2, "calib": 3, "unused": 4}


def hc3_records(min_words: int) -> tuple[list, dict[str, str]]:
    """The original HC3 pairs plus extra human answers used only to calibrate."""
    everything = list(load_hc3(max_per_domain=HC3_WITH_CALIBRATION_PER_DOMAIN))
    core_ids = {r.doc_id for r in load_hc3(max_per_domain=HC3_CORE_PER_DOMAIN)}
    short = {r.doc_id for r in everything if len(r.text.split()) < min_words}
    core = [r for r in everything if r.doc_id in core_ids and r.doc_id not in short]
    extra = [r for r in everything
             if r.doc_id not in core_ids and r.label == 0 and len(r.text.split()) >= min_words]
    split = {d: ("test" if s == "calib" else s) for d, s in build_manifest(core).items()}
    split.update({r.doc_id: "calib" for r in extra})
    records = [replace(r, text=normalize_format(r.text), meta={"corpus": "hc3"})
               for r in core + extra]
    return records, split


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default="data/processed/essay_study")
    parser.add_argument("--machine", default="data/generated/machine_essays.jsonl")
    parser.add_argument("--min-words", type=int, default=50)
    parser.add_argument("--calib-writers-per-region", type=int, default=80)
    args = parser.parse_args()

    icnale, pro = load_icnale()
    wi, annotator = load_wi_locness_essays()
    liang, polished = load_liang()
    essays = [r for r in icnale + wi + liang if len(r.text.split()) >= args.min_words]
    split = assign_essay_split(essays, args.calib_writers_per_region)

    machine = []
    if Path(args.machine).exists():
        machine = [replace(r, text=normalize_format(r.text), meta={**r.meta, "corpus": "machine"})
                   for r in load_jsonl(args.machine)]
        split.update({r.doc_id: "test" for r in machine})
    hc3, hc3_split = hc3_records(args.min_words)
    split.update(hc3_split)

    records = drop_duplicate_texts(
        essays + machine + hc3, {d: SPLIT_PRIORITY[s] for d, s in split.items()})
    # an HC3 test pair is only useful whole
    n_sides = Counter(r.doc_id for r in records if r.source_dataset == "hc3")
    records = [r for r in records if split[r.doc_id] != "unused" and not (
        r.source_dataset == "hc3" and split[r.doc_id] == "test" and n_sides[r.doc_id] < 2)]
    kept = {r.doc_id for r in records}
    split = {d: s for d, s in split.items() if d in kept}
    check_no_leakage([r for r in records if r.label == 0], split)

    out = Path(args.out)
    write_jsonl(records, out / "clean.jsonl")
    save_manifest(split, out / "split_manifest.json")
    for name, rows in (("pro_edit", pro), ("annotator_edit", annotator), ("gpt4_polish", polished)):
        n = write_jsonl([r for r in rows if split.get(r.doc_id) == "test"],
                        out / "conditions" / f"{name}.jsonl")
        print(f"{name}: {n} edited essays")
    counts = Counter((r.domain if r.source_dataset != "hc3" else "hc3", r.label, split[r.doc_id])
                     for r in records)
    for key, n in sorted(counts.items()):
        writers = {r.meta.get("writer_id") for r in records
                   if (r.domain if r.source_dataset != "hc3" else "hc3") == key[0]
                   and split[r.doc_id] == key[2]}
        print(f"{key[0]:16s} label={key[1]} {key[2]:6s} n={n:5d} writers={len(writers)}")


if __name__ == "__main__":
    main()
