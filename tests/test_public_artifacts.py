"""Guardrails for the public artifacts.

The README table, the paper's tables and every number in its text must match
results/editing.json, and withdrawn claims must not come back.
"""

from __future__ import annotations

import importlib.util
import re
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]


def _read(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


def _artifacts_script():
    path = ROOT / "scripts" / "18_paper_artifacts.py"
    spec = importlib.util.spec_from_file_location("paper_artifacts", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ARTIFACTS = _artifacts_script()
MANUSCRIPTS = [f"paper/{name}" for name in ARTIFACTS.MANUSCRIPTS]
ANONYMOUS_MANUSCRIPTS = ["paper/bea2027.tex", "paper/aied2027.tex"]


def test_committed_tables_and_numbers_match_the_results_file() -> None:
    results, names = ARTIFACTS.load_results(ROOT / "results" / "editing.json")
    expected = ARTIFACTS.tex_files(results, names, ARTIFACTS.read_manuscripts(ROOT / "paper"))
    for name, content in expected.items():
        assert _read(f"paper/generated/{name}") == content, f"{name}: rerun stage 18"
    readme = _read("README.md")
    assert ARTIFACTS.fill_readme(readme, ARTIFACTS.readme_table(results, names)) == readme


def test_every_detector_and_seed_is_in_the_results() -> None:
    results, names = ARTIFACTS.load_results(ROOT / "results" / "editing.json")
    assert set(names) == set(results["names"])
    assert {"deberta_hc3_s1", "deberta_hc3_s2"} <= set(results["detectors"])


def test_pooled_rate_weights_groups_by_size() -> None:
    kinds = {"teacher": {"flagged": 1, "n": 10}, "other": {"flagged": 9, "n": 30}}
    assert ARTIFACTS.pooled_rate(kinds, ("teacher", "other")) == {"rate": 0.25}


def test_summary_reports_the_range_and_cost_of_the_edit_aware_threshold() -> None:
    def detector(rate: float, usual_tpr: float, aware_tpr: float) -> dict:
        return {"remedy": {"icnale_pro_edit": {"rate": rate}, "tpr": {"rate": aware_tpr}},
                "detection": {"tpr": {"rate": usual_tpr}}}

    summary = ARTIFACTS.remedy_summary(
        [detector(0.011, 0.5, 0.4), detector(0.024, 0.9, 0.9), detector(0.02, 0.1, 0.2)])
    assert summary == {"min": 0.011, "max": 0.024, "n_fewer": 1}


def test_slices_table_shows_each_level_before_and_after_editing() -> None:
    def levels(rate: float) -> dict:
        return {"cefr": {level: {"rate": rate, "n": 10} for level in ARTIFACTS.LEVELS}}

    detector = {"slices": {"clean": levels(0.01), "pro_edit": levels(0.1)},
                "detection": {"tpr_by_generator": {g: 0.5 for g in ARTIFACTS.GENERATORS}}}
    table = ARTIFACTS.slices_table({"detectors": {"d": detector}}, {"d": "D"})
    assert table.count("1.0$\\to$10.0") == len(ARTIFACTS.LEVELS)


def test_region_means_average_the_detectors() -> None:
    def detector(clean: float, tool: float, pro: float) -> dict:
        rates = {"clean": clean, "grammar_correct": tool, "pro_edit": pro}
        return {"slices": {c: {"region": {"JPN": {"rate": r, "n": 80}}} for c, r in rates.items()}}

    means = ARTIFACTS.region_means([detector(0.0, 0.02, 0.1), detector(0.02, 0.04, 0.3)])
    assert means == {"JPN": {"n": 80, "clean": 0.01, "gram": 0.03, "pro": 0.2}}


def test_compact_editing_table_bolds_only_significant_changes() -> None:
    def cell(p_holm: float) -> dict:
        return {"before": 0.01, "after": 0.05, "p_holm": p_holm}

    own = {ARTIFACTS.CELLS[c]: cell(p) for c, p in zip(ARTIFACTS.PRIMARY_CELLS, (0.01, 0.2, 0.01, 0.9))}
    table = ARTIFACTS.compact_editing_table({"detectors": {"d": {"own": own}}}, {"d": "D"})
    assert table.count("1.0$\\to$\\textbf{5.0}") == 2
    assert table.count("1.0$\\to$5.0") == 2


def test_compact_names_cover_every_detector() -> None:
    _, names = ARTIFACTS.load_results(ROOT / "results" / "editing.json")
    assert list(ARTIFACTS.COMPACT_NAMES) == list(names)


def test_numbers_ignore_comments_and_keep_text_after_a_percent_sign() -> None:
    tex = "% written \\val{path}\nat 5\\% it is \\val{a.0_05.after}"
    numbers = ARTIFACTS.write_numbers({"a": {"0.05": {"after": 0.341}}}, tex)
    assert "val@a.0_05.after\\endcsname{34.1\\%}" in numbers
    assert "val@path" not in numbers


def test_unknown_result_path_stops_the_build() -> None:
    with pytest.raises(KeyError):
        ARTIFACTS.lookup({"detectors": {}}, "detectors.no_such_detector.own")


@pytest.mark.parametrize(
    ("path", "value", "expected"),
    [
        ("a.after", 0.0834, "8.3\\%"),
        ("a.diff", -0.012, "$-$1.2"),
        ("a.diff_ci.0", 0.05, "5.0"),
        ("a.auroc.clean", 0.98765, "0.988"),
        ("a.p_holm", 0.00001, "$<$0.001"),
        ("counts.n", 1578, "1{,}578"),
    ],
)
def test_number_formats(path: str, value: float, expected: str) -> None:
    assert ARTIFACTS.format_value(path, value) == expected


def test_withdrawn_claims_and_placeholders_are_absent() -> None:
    public_text = "\n".join(
        _read(path) for path in ("README.md", "CITATION.cff", "results/EDITING.md", *MANUSCRIPTS)
    )
    for banned in ("<your-username>", "%%", "nearly opposite orders", "under review",
                   "most-flagged", "in both fairness corpora"):
        assert banned not in public_text, banned


@pytest.mark.parametrize("manuscript", MANUSCRIPTS)
def test_paper_citations_and_graphics_resolve(manuscript: str) -> None:
    paper = _read(manuscript)
    bibliography = _read("paper/references.bib")
    bib_keys = set(re.findall(r"@[A-Za-z]+\{([^,]+),", bibliography))

    cited_keys: set[str] = set()
    for group in re.findall(r"\\cite(?:p|t|alp)?\{([^}]+)\}", paper):
        cited_keys.update(key.strip() for key in group.split(","))
    assert cited_keys <= bib_keys, f"missing bibliography keys: {sorted(cited_keys - bib_keys)}"

    for graphic in re.findall(r"\\includegraphics(?:\[[^]]*\])?\{([^}]+)\}", paper):
        assert (ROOT / "paper" / graphic).exists(), f"missing paper graphic: {graphic}"


@pytest.mark.parametrize("manuscript", ANONYMOUS_MANUSCRIPTS)
def test_review_versions_do_not_identify_the_authors(manuscript: str) -> None:
    source = _read(manuscript).lower()
    for identifying in ("rahman", "arifur", "razon", "stress-test", "@gmail"):
        assert identifying not in source, identifying


@pytest.mark.parametrize("manuscript", MANUSCRIPTS)
def test_paper_environments_are_balanced(manuscript: str) -> None:
    paper = _read(manuscript)
    stack: list[str] = []
    for match in re.finditer(r"\\(begin|end)\{([^}]+)\}", paper):
        kind, environment = match.groups()
        if kind == "begin":
            stack.append(environment)
        else:
            assert stack, f"unmatched end for {environment}"
            assert stack.pop() == environment, f"misnested environment: {environment}"
    assert not stack, f"unclosed environments: {stack}"


@pytest.mark.parametrize(
    "document",
    [
        "README.md",
        "docs/related_work.md",
        "docs/reproducibility.md",
        "docs/result_provenance.md",
        "docs/zero_budget_plan.md",
        "results/v0_superseded/README.md",
    ],
)
def test_local_markdown_links_resolve(document: str) -> None:
    source = ROOT / document
    for target in re.findall(r"\[[^]]+\]\(([^)]+)\)", source.read_text(encoding="utf-8")):
        if "://" in target or target.startswith("mailto:") or target.startswith("#"):
            continue
        path = target.split("#", 1)[0]
        assert (source.parent / path).resolve().exists(), f"broken link in {document}: {target}"
