"""Stage 15: run the grammar tool over every essay, human and machine.

Calibration essays are corrected too, so stage 17 can test a remedy: setting
the threshold on edited rather than unedited writing.

CoEdIT-large with the prompt and greedy decoding shown on its model card. Two
details: sentences from many essays are batched together by length, which
is much faster, and very long run-on sentences are split first so the output
limit can never cut off part of a learner's essay.

Resumable. Each row stores a hash of the text it was made from, so a rebuilt
corpus can never pair an old correction with a new original.

Usage: python scripts/15_grammar_correct_essays.py
"""

import argparse
import hashlib
import json
from dataclasses import replace
from pathlib import Path

from stress_test.data import load_manifest
from stress_test.data.essays import normalize_format
from stress_test.data.sources import load_jsonl, write_jsonl
from stress_test.transforms.model_backed import GrammarCorrection, _split_sentences

MAX_WORDS_PER_CALL = 80
MAX_NEW_TOKENS = 256
BATCH_SIZE = 128
ESSAYS_PER_CHUNK = 400
STUDY_CORPORA = {"icnale", "wi", "locness", "liang", "machine"}


def source_sha(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()[:16]


def tool_inputs(text: str) -> list[str]:
    """Sentences, with any run-on longer than the limit cut into pieces."""
    pieces = []
    for sentence in _split_sentences(text):
        words = sentence.split()
        pieces += [" ".join(words[i:i + MAX_WORDS_PER_CALL])
                   for i in range(0, len(words), MAX_WORDS_PER_CALL)]
    return pieces


def correct_essays(texts: list[str]) -> list[str]:
    import torch
    from transformers import AutoModelForSeq2SeqLM, AutoTokenizer

    if not hasattr(correct_essays, "model"):
        name = GrammarCorrection.model_name
        correct_essays.tokenizer = AutoTokenizer.from_pretrained(name)
        correct_essays.model = AutoModelForSeq2SeqLM.from_pretrained(
            name, dtype=torch.bfloat16).eval().to("cuda")
    tokenizer, model = correct_essays.tokenizer, correct_essays.model

    jobs = [(i, piece) for i, text in enumerate(texts) for piece in tool_inputs(text)]
    order = sorted(range(len(jobs)), key=lambda k: len(jobs[k][1]))
    outputs = [""] * len(jobs)
    for start in range(0, len(order), BATCH_SIZE):
        ids = order[start:start + BATCH_SIZE]
        batch = tokenizer(
            [GrammarCorrection.prompt_template.format(sentence=jobs[k][1]) for k in ids],
            return_tensors="pt", padding=True).to("cuda")
        with torch.no_grad():
            generated = model.generate(**batch, max_new_tokens=MAX_NEW_TOKENS, do_sample=False)
        for k, text in zip(ids, tokenizer.batch_decode(generated, skip_special_tokens=True)):
            outputs[k] = text
    corrected: list[list[str]] = [[] for _ in texts]
    for (i, _), text in zip(jobs, outputs):
        corrected[i].append(text)
    return [normalize_format(" ".join(parts)) for parts in corrected]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", default="data/processed/essay_study")
    args = parser.parse_args()

    data = Path(args.data)
    split = load_manifest(data / "split_manifest.json")
    out = data / "conditions" / "grammar_correct.jsonl"
    wanted = {r.doc_id: r for r in load_jsonl(data / "clean.jsonl")
              if split[r.doc_id] in ("test", "calib") and r.meta["corpus"] in STUDY_CORPORA}
    done = [r for r in (load_jsonl(out) if out.exists() else [])
            if r.doc_id in wanted and r.meta.get("source_sha") == source_sha(wanted[r.doc_id].text)]
    write_jsonl(done, out)
    finished = {r.doc_id for r in done}
    # test essays first: the calibration essays only serve the remedy analysis
    todo = sorted((r for d, r in wanted.items() if d not in finished),
                  key=lambda r: split[r.doc_id] == "calib")
    print(f"{len(done)} done, {len(todo)} to correct", flush=True)
    for start in range(0, len(todo), ESSAYS_PER_CHUNK):
        chunk = todo[start:start + ESSAYS_PER_CHUNK]
        with out.open("a", encoding="utf-8") as fh:
            for record, text in zip(chunk, correct_essays([r.text for r in chunk])):
                row = replace(record, text=text, transform="grammar_correct",
                              meta={**record.meta, "source_sha": source_sha(record.text)})
                fh.write(json.dumps(row.to_dict(), ensure_ascii=False) + "\n")
        print(f"{start + len(chunk)}/{len(todo)}", flush=True)


if __name__ == "__main__":
    main()
