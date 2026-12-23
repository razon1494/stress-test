"""Corpus for the editing study: does editing get honest writers accused?

This module exists because the first version of the fairness analysis had three
data errors, each of which it now rules out by construction:

1. ICNALE Edited Essays repeat texts from ICNALE Written Essays. They were
   loaded as separate documents, so one essay could sit in both the calibration
   and the evaluation pool. Here each (writer, topic) is ONE record, and the
   professional edit is a condition of that record.
2. Splits were made per essay although ICNALE and W&I writers contribute
   several. Splits are now made per writer.
3. GPT-4-polished TOEFL essays were counted as clean human text. They are now
   an edited condition of the essay they came from.

Corpora are never pooled: every record names its ``corpus``.
"""

from __future__ import annotations

import hashlib
import json
import unicodedata
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from dataclasses import replace
from pathlib import Path

from stress_test.data.non_native import apply_gold_edits
from stress_test.data.schema import Record, make_doc_id

ICNALE_WE_ROOT = "data/external/icnale/ICNALE_WE_2.6/WE_0_Unclassified_Unmerged"
ICNALE_EE_ROOT = "data/external/icnale/ICNALE_EE_3.1/ICNALE_EE_3.1/EE_0_Unclassified_Unmerged"
WI_ROOT = "data/external/wi+locness/json"
LIANG_ROOT = "data/external/liang_toefl_src/Data_and_Results/Human_Data"

# the acute and grave accents are common learner substitutes for an apostrophe
_PLAIN_QUOTES = str.maketrans({
    "\u201c": '"', "\u201d": '"', "\u201e": '"',
    "\u2018": "'", "\u2019": "'", "\u00b4": "'", "`": "'",
})


def normalize_format(text: str) -> str:
    """Single spaces, plain quotes and NFKC characters. The grammar tool rejoins
    sentences with spaces and its tokenizer rewrites characters such as
    full-width commas, so unnormalized originals would differ from their
    corrected versions in formatting as well as wording."""
    return " ".join(unicodedata.normalize("NFKC", text.translate(_PLAIN_QUOTES)).split())


def text_key(text: str) -> str:
    """Case- and format-insensitive identity, for duplicate detection."""
    return normalize_format(text).lower()


def _hash(value: str) -> str:
    return hashlib.sha256(value.encode()).hexdigest()


# last field of an ICNALE native writer's file name
NATIVE_TYPES = {"XX_1": "student", "XX_2": "teacher", "XX_3": "other"}


def _read_all(paths: list[Path], workers: int = 32) -> list[str]:
    """Threaded because ICNALE is thousands of small files, often on a synced
    or network drive where each open waits on I/O."""
    def read(path: Path) -> str:
        return normalize_format(path.read_text(encoding="utf-8-sig"))

    with ThreadPoolExecutor(workers) as pool:
        return list(pool.map(read, paths))


def _icnale_files(root: str | Path, suffix: str = "") -> dict[tuple[str, str, str], tuple[Path, str]]:
    """(region, topic, student) -> (path, CEFR label). File prefixes vary
    (WE_, EE_, W_), so only the fields after the prefix identify an essay."""
    root = Path(root)
    if not root.exists():
        raise FileNotFoundError(f"{root} not found: unzip the ICNALE archive here first")
    files = {}
    for path in sorted(root.glob(f"*{suffix}.txt")):
        parts = path.stem.removesuffix(suffix).split("_")
        if len(parts) >= 5:
            files[(parts[1], parts[2], parts[3])] = (path, "_".join(parts[4:]))
    return files


def load_icnale(
    we_root: str | Path = ICNALE_WE_ROOT, ee_root: str | Path = ICNALE_EE_ROOT
) -> tuple[list[Record], list[Record]]:
    """(originals, professional edits). One original per (writer, topic)."""
    written = _icnale_files(we_root)
    originals_ee = _icnale_files(ee_root, "_ORIG")
    edits = _icnale_files(ee_root, "_EDIT")
    keys = sorted(written)
    paired = [k for k in keys if k in originals_ee and k in edits]
    texts = dict(zip(keys, _read_all([(originals_ee if k in edits and k in originals_ee
                                       else written)[k][0] for k in keys])))
    edited_texts = dict(zip(paired, _read_all([edits[k][0] for k in paired])))
    originals, edited = [], []
    for key in keys:
        region, topic, student = key
        cefr, has_edit = written[key][1], key in edited_texts
        native = region.upper() == "ENS"
        record = Record(
            text=texts[key], label=0,
            doc_id=make_doc_id("_".join(key), "icnale"),
            domain="icnale_native" if native else "icnale_learner", source_dataset="icnale",
            meta={"corpus": "icnale", "writer_id": f"icnale_{region}_{student}",
                  "native": native, "region": region, "topic": topic,
                  "cefr": "N" if native else cefr, "has_pro_edit": has_edit,
                  "native_type": NATIVE_TYPES[cefr] if native else None},
        )
        originals.append(record)
        if has_edit:
            edited.append(replace(record, text=edited_texts[key], transform="pro_edit"))
    return originals, edited


def load_wi_locness_essays(root: str | Path = WI_ROOT) -> tuple[list[Record], list[Record]]:
    """(originals, annotator-corrected versions). Gold edits are character
    offsets into the raw text, so they are applied before any stripping."""
    originals, edited = [], []
    for path in sorted(Path(root).glob("*.json")):
        band = path.name[0]
        native = band == "N"
        with path.open(encoding="utf-8") as fh:
            for line in fh:
                row = json.loads(line)
                if not row["text"].strip():
                    continue
                record = Record(
                    text=normalize_format(row["text"]), label=0,
                    doc_id=make_doc_id(str(row["id"]), "wi_locness"),
                    domain="locness" if native else "wi_learner", source_dataset="wi_locness",
                    meta={"corpus": "locness" if native else "wi", "native": native,
                          # LOCNESS has no writer field; each essay counts as one writer
                          "writer_id": f"wi_{row.get('userid') or row['id']}",
                          "cefr": "N" if native else row["cefr"]},
                )
                originals.append(record)
                corrected = apply_gold_edits(row["text"], row.get("edits") or [])
                edited.append(replace(
                    record, text=normalize_format(corrected), transform="annotator_edit"))
    return originals, edited


def load_liang(root: str | Path = LIANG_ROOT) -> tuple[list[Record], list[Record]]:
    """(originals, GPT-4-polished TOEFL essays). The polished file lists the
    essays in the same order as the originals."""
    def rows(folder: str) -> list[str]:
        path = Path(root) / folder / "data.json"
        return [normalize_format(r["document"]) for r in json.loads(path.read_text(encoding="utf-8"))]

    def record(text: str, folder: str, i: int, native: bool) -> Record:
        return Record(
            text=text, label=0, doc_id=make_doc_id(f"{folder}_{i}", "liang"),
            domain="student_essay" if native else "toefl", source_dataset="liang",
            meta={"corpus": "liang", "native": native, "writer_id": f"liang_{folder}_{i}"},
        )

    toefl = [record(t, "toefl", i, False) for i, t in enumerate(rows("TOEFL_real_91"))]
    native = [
        record(text, folder, i, True)
        for folder in ("HewlettStudentEssay_real_88", "CollegeEssay_real_70")
        for i, text in enumerate(rows(folder))
    ]
    polished = [
        replace(r, text=t, transform="gpt4_polish")
        for r, t in zip(toefl, rows("TOEFL_gpt4polished_91"), strict=True)
    ]
    return toefl + native, polished


def assign_essay_split(records: list[Record], calib_writers_per_region: int = 80) -> dict[str, str]:
    """doc_id -> "calib" | "test" | "unused", decided per WRITER.

    - ICNALE learners with a professional edit are test. Calibration writers
      are drawn from the others, equally per region; the rest are unused.
    - W&I learners: half the writers calibrate, half are tested.
    - Native writers and the small Liang set are test only, so every threshold
      is defined by learners' unedited essays or by general web text.
    """
    edited_writers = {r.meta["writer_id"] for r in records if r.meta.get("has_pro_edit")}
    candidates: dict[str, set[str]] = defaultdict(set)
    for r in records:
        if r.domain == "icnale_learner" and r.meta["writer_id"] not in edited_writers:
            candidates[r.meta["region"]].add(r.meta["writer_id"])
    calib_writers = {
        w for writers in candidates.values()
        for w in sorted(writers, key=lambda w: _hash(f"calib:{w}"))[:calib_writers_per_region]
    }

    def split(r: Record) -> str:
        writer = r.meta["writer_id"]
        if r.domain == "icnale_learner":
            if writer in edited_writers:
                return "test"
            return "calib" if writer in calib_writers else "unused"
        if r.domain == "wi_learner":
            return "calib" if int(_hash(f"calib:{writer}"), 16) % 2 == 0 else "test"
        return "test"

    return {r.doc_id: split(r) for r in records}


def drop_duplicate_texts(records: list[Record], priority: dict[str, int]) -> list[Record]:
    """Keeps one record per distinct (label, text); lower priority value wins,
    then input order."""
    ranked = sorted(range(len(records)), key=lambda i: (priority.get(records[i].doc_id, 0), i))
    seen: set[tuple[int, str]] = set()
    keep = set()
    for i in ranked:
        key = (records[i].label, text_key(records[i].text))
        if key not in seen:
            seen.add(key)
            keep.add(i)
    return [r for i, r in enumerate(records) if i in keep]


def check_no_leakage(records: list[Record], split: dict[str, str]) -> None:
    """Raises if a writer or a text appears on both sides of the evaluation."""
    for name, key_of in (
        ("writer", lambda r: r.meta.get("writer_id")),
        ("text", lambda r: text_key(r.text)),
    ):
        sides: dict[str, set[str]] = defaultdict(set)
        for r in records:
            key = key_of(r)
            if key is not None and split[r.doc_id] != "unused":
                sides[key].add("test" if split[r.doc_id] == "test" else "fit")
        leaked = [k for k, s in sides.items() if len(s) > 1]
        if leaked:
            raise ValueError(f"{len(leaked)} {name}(s) appear in both fitting and test data")
