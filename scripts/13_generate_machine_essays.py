"""Stage 13: machine-written essays on the two ICNALE prompts.

HC3 answers are the wrong register for judging detectors on student essays, so
this stage asks several open-weight models (served locally by Ollama) to write
on exactly the prompts ICNALE writers received, at the same requested length.
Only the public prompt wording is sent to the models; no corpus text is.

Output rows use the canonical Record schema and are safe to redistribute.
Generation is resumable: finished doc_ids are skipped.

Usage: python scripts/13_generate_machine_essays.py --per-model 48
"""

import argparse
import json
import urllib.request
from pathlib import Path

from stress_test.data.schema import Record, make_doc_id

OLLAMA_URL = "http://localhost:11434/api/generate"
DEFAULT_MODELS = ("qwen3.5:4b", "qwen2.5:7b-instruct", "llama3.1:8b", "mistral:latest")
TOPICS = {
    "PTJ0": "It is important for college students to have a part-time job.",
    "SMK0": "Smoking should be completely banned at all the restaurants in the country.",
}
STYLES = {
    "plain": "",
    "student": " Write the way a college student would write in class.",
    "personal": " Include a specific example from your own experience.",
    "simple": " Use simple words and short sentences.",
}
MIN_WORDS = 120
REQUEST_TIMEOUT_S = 180


def build_prompt(topic: str, style: str) -> str:
    return (
        f'Do you agree or disagree with the following statement? "{TOPICS[topic]}" '
        "Write an essay of 200 to 300 words giving reasons and specific details "
        f"to support your opinion.{STYLES[style]} Output only the essay text, "
        "without a title or headings."
    )


def generate(model: str, prompt: str, seed: int) -> str:
    body = json.dumps({
        "model": model, "prompt": prompt, "stream": False, "think": False,
        "options": {"temperature": 0.8, "top_p": 0.95, "seed": seed, "num_predict": 600,
                    "num_ctx": 1024},  # prompt and essay fit; keeps the model on the GPU
    }).encode()
    request = urllib.request.Request(OLLAMA_URL, body, {"Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=REQUEST_TIMEOUT_S) as response:
        return json.load(response)["response"].strip()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default="data/generated/machine_essays.jsonl")
    parser.add_argument("--models", nargs="*", default=list(DEFAULT_MODELS))
    parser.add_argument("--per-model", type=int, default=48)
    args = parser.parse_args()

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    done = set()
    if out.exists():
        done = {json.loads(line)["doc_id"] for line in out.open(encoding="utf-8")}

    topics, styles = list(TOPICS), list(STYLES)
    for model in args.models:
        written = 0
        for i in range(args.per_model):
            topic, style = topics[i % len(topics)], styles[(i // len(topics)) % len(styles)]
            doc_id = make_doc_id(f"{model}|{topic}|{style}|{i}", "machine_essay")
            if doc_id in done:
                continue
            text = generate(model, build_prompt(topic, style), seed=i)
            if len(text.split()) < MIN_WORDS:
                print(f"{model} #{i}: skipped, only {len(text.split())} words", flush=True)
                continue
            record = Record(
                text=text, label=1, doc_id=doc_id, domain="icnale_machine", generator=model,
                source_dataset="machine_essay",
                meta={"topic": topic, "style": style, "seed": i},
            )
            with out.open("a", encoding="utf-8") as fh:
                fh.write(json.dumps(record.to_dict(), ensure_ascii=False) + "\n")
            written += 1
        print(f"{model}: wrote {written} essays", flush=True)


if __name__ == "__main__":
    main()
