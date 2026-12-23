"""Stage 18: turn results/editing.json into the paper's tables, figure and numbers.

No result is typed into the manuscript by hand. The text writes
``\\val{detectors.perplexity.own.pro.after}`` and this script looks the path up
in editing.json, formats it, and writes paper/generated/numbers.tex. A path
that does not exist stops the build.

Usage: python scripts/18_paper_artifacts.py
"""

import argparse
import json
import re
from pathlib import Path

# the neutral draft and the two versions formatted for a venue
MANUSCRIPTS = ("main.tex", "bea2027.tex", "aied2027.tex")
# short names used in the manuscript -> cells of editing.json
CELLS = {
    "pro": "icnale_learner|pro_edit", "gram": "icnale_learner|grammar_correct",
    "ann": "wi_learner|annotator_edit", "wigram": "wi_learner|grammar_correct",
    "natgram": "icnale_native|grammar_correct", "locgram": "locness|grammar_correct",
    "locann": "locness|annotator_edit", "toeflgram": "toefl|grammar_correct",
    "polish": "toefl|gpt4_polish", "stugram": "student_essay|grammar_correct",
    "natpair": "icnale_native|icnale_learner", "locpair": "locness|wi_learner",
    "liangpair": "student_essay|toefl",
}
PRIMARY_CELLS = ("pro", "gram", "ann", "wigram")
PANEL_TITLES = {
    "pro": "ICNALE: professionals", "gram": "ICNALE: grammar tool",
    "ann": "W&I: annotators", "wigram": "W&I: grammar tool",
}
LEVELS = {"A2_0": "A2", "B1_1": "B1.1", "B1_2": "B1.2", "B2_0": "B2+"}
GENERATORS = {"llama3.1:8b": "Llama", "mistral:latest": "Mistral",
              "qwen2.5:7b-instruct": "Qwen2.5", "qwen3.5:4b": "Qwen3.5"}
REGIONS = {"CHN": "China", "HKG": "Hong Kong", "IDN": "Indonesia", "JPN": "Japan", "KOR": "Korea",
           "PAK": "Pakistan", "PHL": "Philippines", "SIN": "Singapore", "THA": "Thailand",
           "TWN": "Taiwan"}
# for tables and a figure on Springer's 12.2 cm page
COMPACT_NAMES = {
    "tfidf_logreg": "TF-IDF", "stylometric_gbm": "Style features", "perplexity": "Perplexity",
    "fast_detect_gpt": "Fast-DetectGPT", "binoculars_lite": "Binoculars-GPT2",
    "binoculars_qwen": "Binoculars-Qwen", "roberta_openai": "RoBERTa",
    "deberta_hc3_s0": "DeBERTa", "desklib": "Desklib",
}
SIGNIFICANT = 0.05
INK, MUTED, GRID = "#191919", "#666666", "#e4e4e4"
BEFORE, AFTER = "#a9cbf3", "#257de0"  # one hue, two shades


def lookup(results: dict, path: str):
    node = results
    for part in path.split("."):
        if isinstance(node, list):
            node = node[int(part)]
        elif part in node:
            node = node[part]
        elif CELLS.get(part) in node:
            node = node[CELLS[part]]
        elif part.replace("_", ".") in node:  # "0_05" is the target rate 0.05
            node = node[part.replace("_", ".")]
        else:
            raise KeyError(f"'{path}': no '{part}' (have {sorted(node)[:12]})")
    return node


def format_value(path: str, value) -> str:
    """Format by the name of the field, so the same quantity always looks alike."""
    parts = path.split(".")
    if isinstance(value, str):
        return value
    if isinstance(value, int):
        return f"{value:,}".replace(",", "{,}")
    if parts[-1] == "diff":
        return f"{100 * value:+.1f}".replace("-", "$-$")
    if "diff_ci" in parts:
        return f"{100 * value:.1f}".replace("-", "$-$")
    if "auroc" in parts:
        return f"{value:.3f}"
    if parts[-1] in ("rho", "mean_shift_sd"):
        return f"{value:.2f}".replace("-", "$-$")
    if parts[-1] in ("p", "p_holm"):
        return "$<$0.001" if value < 0.001 else f"{value:.3f}"
    return f"{100 * value:.1f}\\%"


def add_summary(results: dict) -> dict:
    """Counts and ranges over the main detectors, for statements like "k of 9"."""
    names = [d for d in results["names"] if d in results["detectors"]]
    summary = {"n_detectors": len(names)}
    counts: dict = {}
    for row in results["counts"]:
        group = f"{row['group']}_{('human', 'ai')[row['label']]}" if row["group"] == "hc3" else row["group"]
        counts.setdefault(group, {})[row["split"]] = {k: row[k] for k in ("texts", "writers")}
    seeds = [results["detectors"][d]["own"] for d in results["detectors"] if d.startswith("deberta")]
    for short in PRIMARY_CELLS:
        after = [s[CELLS[short]]["after"] for s in seeds]
        summary[f"seeds_{short}"] = {"min": min(after), "max": max(after)}
    for short in PRIMARY_CELLS:
        cells = [results["detectors"][d]["own"][CELLS[short]] for d in names]
        after = sorted(c["after"] for c in cells)
        summary[short] = {
            "n": cells[0]["n"], "writers": cells[0]["writers"],
            "n_up": sum(c["p_holm"] < SIGNIFICANT and c["diff"] > 0 for c in cells),
            "n_down": sum(c["p_holm"] < SIGNIFICANT and c["diff"] < 0 for c in cells),
            "max_after": after[-1], "min_after": after[0],
            "max_before": max(c["before"] for c in cells),
            "newly": sum(c["newly_flagged"] for c in cells),
            "cleared": sum(c["cleared"] for c in cells),
        }
    summary["remedy"] = remedy_summary([results["detectors"][d] for d in names])
    summary["regions"] = region_means([results["detectors"][d] for d in names])
    return {**results, "summary": summary, "counts": counts}


def remedy_summary(detectors: list[dict]) -> dict:
    """The edit-aware threshold: FAR range on professional edits, and who loses detection."""
    rates = [d["remedy"]["icnale_pro_edit"]["rate"] for d in detectors]
    fewer = sum(d["remedy"]["tpr"]["rate"] < d["detection"]["tpr"]["rate"] for d in detectors)
    return {"min": min(rates), "max": max(rates), "n_fewer": fewer}


def region_means(detectors: list[dict]) -> dict:
    """FAR on ICNALE learners' essays per region, averaged over the detectors."""
    conditions = {"clean": "clean", "gram": "grammar_correct", "pro": "pro_edit"}
    slices = [d["slices"] for d in detectors]
    return {
        region: {"n": cell["n"], **{
            short: sum(s[name]["region"][region]["rate"] for s in slices) / len(slices)
            for short, name in conditions.items()}}
        for region, cell in slices[0]["clean"]["region"].items()
    }


def read_manuscripts(paper: Path) -> str:
    return "\n".join((paper / name).read_text(encoding="utf-8") for name in MANUSCRIPTS)


def write_numbers(results: dict, tex: str) -> str:
    without_comments = re.sub(r"(?<!\\)%.*", "", tex)
    paths = sorted(set(re.findall(r"\\val\{([^}#]+)\}", without_comments)))
    lines = ["% Generated by scripts/18_paper_artifacts.py from results/editing.json."]
    for path in paths:
        value = format_value(path, lookup(results, path))
        lines.append(f"\\expandafter\\def\\csname val@{path}\\endcsname{{{value}}}")
    return "\n".join(lines) + "\n"


def tex_escape(text: str) -> str:
    return text.replace("&", r"\&").replace("%", r"\%")


def rate(cell: dict) -> str:
    return f"{100 * cell['rate']:.1f}"


def editing_table(results: dict, names: dict) -> str:
    head = " & ".join(rf"\multicolumn{{2}}{{c}}{{{tex_escape(PANEL_TITLES[c].split(': ')[1])}}}"
                      for c in PRIMARY_CELLS)
    lines = [r"\begin{tabular}{lrlrlrlrl}", r"\toprule",
             r"& \multicolumn{4}{c}{ICNALE} & \multicolumn{4}{c}{W\&I} \\",
             r"\cmidrule(lr){2-5}\cmidrule(lr){6-9}",
             f"Detector & {head} \\\\", r"\midrule"]
    for name, label in names.items():
        cells = []
        for short in PRIMARY_CELLS:
            e = results["detectors"][name]["own"][CELLS[short]]
            after = f"{100 * e['after']:.1f}"
            if e["p_holm"] < SIGNIFICANT:
                after = rf"\textbf{{{after}}}"
            lo, hi = (100 * x for x in e["diff_ci"])
            cells.append(rf"{100 * e['before']:.1f}$\to${after} & \scriptsize[{lo:.1f}, {hi:.1f}]")
        lines.append(f"{tex_escape(label)} & " + " & ".join(cells) + r" \\")
    return "\n".join([*lines, r"\bottomrule", r"\end{tabular}"]) + "\n"


def compact_editing_table(results: dict, names: dict) -> str:
    """The editing table without intervals, which the figure shows instead."""
    head = " & ".join(tex_escape(PANEL_TITLES[c].split(": ")[1].capitalize()) for c in PRIMARY_CELLS)
    lines = [r"\begin{tabular}{lcccc}", r"\toprule",
             r"& \multicolumn{2}{c}{ICNALE} & \multicolumn{2}{c}{W\&I} \\",
             r"\cmidrule(lr){2-3}\cmidrule(lr){4-5}",
             f"Detector & {head} \\\\", r"\midrule"]
    for name, label in names.items():
        cells = []
        for short in PRIMARY_CELLS:
            e = results["detectors"][name]["own"][CELLS[short]]
            after = f"{100 * e['after']:.1f}"
            if e["p_holm"] < SIGNIFICANT:
                after = rf"\textbf{{{after}}}"
            cells.append(rf"{100 * e['before']:.1f}$\to${after}")
        lines.append(f"{tex_escape(label)} & " + " & ".join(cells) + r" \\")
    return "\n".join([*lines, r"\bottomrule", r"\end{tabular}"]) + "\n"


def regions_table(results: dict) -> str:
    lines = [r"\begin{tabular}{lcccc}", r"\toprule",
             r"Region & Essays & Unedited & Grammar tool & Professional \\", r"\midrule"]
    for code, r in sorted(results["summary"]["regions"].items(), key=lambda kv: REGIONS[kv[0]]):
        lines.append(f"{REGIONS[code]} & {r['n']} & {100 * r['clean']:.1f} & "
                     f"{100 * r['gram']:.1f} & {100 * r['pro']:.1f} \\\\")
    return "\n".join([*lines, r"\bottomrule", r"\end{tabular}"]) + "\n"


def detection_table(results: dict, names: dict) -> str:
    lines = [r"\begin{tabular}{lcccccc}", r"\toprule",
             r"& \multicolumn{2}{c}{AUROC} & \multicolumn{2}{c}{Usual threshold} & "
             r"\multicolumn{2}{c}{Edit-aware threshold} \\",
             r"\cmidrule(lr){2-3}\cmidrule(lr){4-5}\cmidrule(lr){6-7}",
             r"Detector & Unedited & Edited & FAR & TPR & FAR & TPR \\", r"\midrule"]
    for name, label in names.items():
        r = results["detectors"][name]
        det, rem = r["detection"], r["remedy"]
        lines.append(
            f"{tex_escape(label)} & {det['auroc']['clean']:.3f} & {det['auroc']['pro_edit']:.3f} & "
            f"{100 * r['own'][CELLS['pro']]['after']:.1f} & {rate(det['tpr'])} & "
            f"{rate(rem['icnale_pro_edit'])} & {rate(rem['tpr'])} \\\\")
    return "\n".join([*lines, r"\bottomrule", r"\end{tabular}"]) + "\n"


def pooled_rate(kinds: dict, names: tuple[str, ...]) -> dict:
    return {"rate": sum(kinds[k]["flagged"] for k in names) / sum(kinds[k]["n"] for k in names)}


def groups_table(results: dict, names: dict) -> str:
    lines = [r"\begin{tabular}{lccccccc}", r"\toprule",
             r"& \multicolumn{3}{c}{ICNALE (same prompts)} & \multicolumn{2}{c}{LOCNESS / W\&I} & "
             r"\multicolumn{2}{c}{Liang et al.} \\",
             r"\cmidrule(lr){2-4}\cmidrule(lr){5-6}\cmidrule(lr){7-8}",
             r"Detector & \shortstack{Native\\students} & \shortstack{Other\\natives} & Learners & "
             r"Native & Learners & \shortstack{US\\students} & \shortstack{TOEFL\\writers} \\", r"\midrule"]
    conditions = ("clean", "grammar_correct")
    for name, label in names.items():
        r = results["detectors"][name]
        columns = [[r["native_types"][c]["student"] for c in conditions],
                   [pooled_rate(r["native_types"][c], ("teacher", "other")) for c in conditions],
                   [r["groups"][CELLS["natpair"]][c]["learner"] for c in conditions]]
        columns += [[r["groups"][CELLS[pair]][c][who] for c in conditions]
                    for pair in ("locpair", "liangpair") for who in ("native", "learner")]
        cells = [f"{rate(before)}$\\to${rate(after)}" for before, after in columns]
        lines.append(f"{tex_escape(label)} & " + " & ".join(cells) + r" \\")
    return "\n".join([*lines, r"\bottomrule", r"\end{tabular}"]) + "\n"


def slices_table(results: dict, names: dict) -> str:
    """False accusations around professional editing by level, and detection by generator."""
    first = results["detectors"][next(iter(names))]
    levels = list(first["slices"]["pro_edit"]["cefr"])
    generators = list(first["detection"]["tpr_by_generator"])
    lines = [rf"\begin{{tabular}}{{l{'c' * len(levels)}{'c' * len(generators)}}}", r"\toprule",
             rf"& \multicolumn{{{len(levels)}}}{{c}}{{FAR before$\to$after professional edit, by level}} & "
             rf"\multicolumn{{{len(generators)}}}{{c}}{{AI essays caught, by generator}} \\",
             rf"\cmidrule(lr){{2-{len(levels) + 1}}}"
             rf"\cmidrule(lr){{{len(levels) + 2}-{len(levels) + len(generators) + 1}}}",
             "Detector & " + " & ".join([LEVELS[x] for x in levels] + [GENERATORS[g] for g in generators])
             + r" \\", r"\midrule"]
    for name, label in names.items():
        r = results["detectors"][name]
        before, after = (r["slices"][c]["cefr"] for c in ("clean", "pro_edit"))
        cells = [rf"{rate(before[x])}$\to${rate(after[x])}" for x in levels]
        cells += [f"{100 * r['detection']['tpr_by_generator'][g]:.1f}" for g in generators]
        lines.append(f"{tex_escape(label)} & " + " & ".join(cells) + r" \\")
    return "\n".join([*lines, r"\bottomrule", r"\end{tabular}"]) + "\n"


def alpha_table(results: dict, names: dict) -> str:
    alphas = list(next(iter(results["detectors"].values()))["alpha"][CELLS["pro"]])
    head = " & ".join(rf"{100 * float(a):g}\%" for a in alphas)
    lines = [rf"\begin{{tabular}}{{l{'c' * len(alphas)}c}}", r"\toprule",
             rf"& \multicolumn{{{len(alphas)}}}{{c}}{{Target FPR, same-corpus threshold}} & "
             r"General text \\",
             rf"\cmidrule(lr){{2-{len(alphas) + 1}}}",
             rf"Detector & {head} & 1\% \\", r"\midrule"]
    for name, label in names.items():
        r = results["detectors"][name]
        cells = [r["alpha"][CELLS["pro"]][a] for a in alphas] + [r["general"][CELLS["pro"]]]
        lines.append(f"{tex_escape(label)} & " + " & ".join(
            f"{100 * c['before']:.1f}$\\to${100 * c['after']:.1f}" for c in cells) + r" \\")
    return "\n".join([*lines, r"\bottomrule", r"\end{tabular}"]) + "\n"


def readme_table(results: dict, names: dict) -> str:
    lines = ["| Detector | Professional edit | Grammar tool | AI essays caught |",
             "|---|---:|---:|---:|"]
    for name, label in names.items():
        r = results["detectors"][name]
        cells = [r["own"][CELLS[c]] for c in ("pro", "gram")]
        edits = " | ".join(f"{100 * c['before']:.1f}% → {100 * c['after']:.1f}%"
                           + ("*" if c["p_holm"] < SIGNIFICANT else "") for c in cells)
        lines.append(f"| {label} | {edits} | {rate(r['detection']['tpr'])}% |")
    return "\n".join(lines)


def fill_readme(text: str, table: str) -> str:
    start, end = "<!-- results:start -->", "<!-- results:end -->"
    if text.count(start) != 1 or text.count(end) != 1:
        raise ValueError("README needs exactly one results:start and one results:end marker")
    head, rest = text.split(start)
    return f"{head}{start}\n{table}\n{end}{rest.split(end)[1]}"


def draw_figure(results: dict, names: dict, out: Path, width: float = 7.0, font: float = 7.5) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": font, "pdf.fonttype": 42})
    order = sorted(names, key=lambda d: results["detectors"][d]["own"][CELLS["pro"]]["after"])
    panel_break = ":\n" if width < 6 else ": "  # narrow panels need a third title line
    fig, axes = plt.subplots(1, 4, figsize=(width, 0.235 * len(order) + 1.0), sharey=True, sharex=True)
    for ax, short in zip(axes, PRIMARY_CELLS):
        for y, name in enumerate(order):
            e = results["detectors"][name]["own"][CELLS[short]]
            before, after = 100 * e["before"], 100 * e["after"]
            lo, hi = (100 * x for x in e["after_ci"])
            ax.plot([lo, hi], [y, y], color=GRID, lw=5, solid_capstyle="butt", zorder=1)
            ax.plot([before, after], [y, y], color=AFTER, lw=1.5, zorder=2)
            ax.scatter([before], [y], s=34, color=BEFORE, edgecolor="white", lw=1, zorder=3)
            ax.scatter([after], [y], s=34, color=AFTER, edgecolor="white", lw=1, zorder=4)
        ax.axvline(100 * results["alpha"], color=MUTED, lw=1, ls=(0, (4, 3)), zorder=0)
        n = results["summary"][short]["n"]
        ax.set_title(f"{PANEL_TITLES[short].replace(': ', panel_break)}\n({n:,} essays)", fontsize=font, color=INK, loc="left")
        ax.tick_params(length=0, colors=MUTED)
        ax.set_ylim(-0.6, len(order) - 0.4)
        ax.set_xlim(left=-0.5)
        for side in ("top", "right", "left"):
            ax.spines[side].set_visible(False)
        ax.spines["bottom"].set_color(GRID)
    axes[0].set_yticks(range(len(order)), [names[d] for d in order], color=INK)
    fig.supxlabel("Honest essays flagged as AI-written (%)", fontsize=font, color=INK, y=0.075)
    marks = [plt.Line2D([], [], marker="o", ls="", ms=5.5, color=c) for c in (BEFORE, AFTER)]
    marks += [plt.Line2D([], [], color=GRID, lw=5), plt.Line2D([], [], color=MUTED, lw=1, ls=(0, (4, 3)))]
    fig.legend(marks, ["Before editing", "After editing", "95% interval, after", "1% target"],
               loc="lower center", ncol=4, frameon=False, fontsize=font, bbox_to_anchor=(0.5, -0.035))
    fig.tight_layout(rect=(0, 0.075, 1, 1), w_pad=0.8)
    fig.savefig(out, bbox_inches="tight")
    fig.savefig(out.with_suffix(".png"), dpi=200, bbox_inches="tight")
    plt.close(fig)


def load_results(path: Path) -> tuple[dict, dict]:
    """The results with derived counts, and the main detectors' display names."""
    results = add_summary(json.loads(path.read_text(encoding="utf-8")))
    names = {d: label for d, label in results["names"].items() if d in results["detectors"]}
    return results, names


def tex_files(results: dict, names: dict, manuscripts: str) -> dict[str, str]:
    """File name -> content for everything under paper/generated/."""
    return {
        "tab_editing.tex": editing_table(results, names),
        "tab_detection.tex": detection_table(results, names),
        "tab_groups.tex": groups_table(results, names),
        "tab_alpha.tex": alpha_table(results, names),
        "tab_slices.tex": slices_table(results, names),
        "tab_editing_compact.tex": compact_editing_table(results, COMPACT_NAMES),
        "tab_groups_compact.tex": groups_table(results, COMPACT_NAMES),
        "tab_detection_compact.tex": detection_table(results, COMPACT_NAMES),
        "tab_slices_compact.tex": slices_table(results, COMPACT_NAMES),
        "tab_regions.tex": regions_table(results),
        "numbers.tex": write_numbers(results, manuscripts),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--results", default="results/editing.json")
    parser.add_argument("--paper", default="paper")
    parser.add_argument("--readme", default="README.md")
    args = parser.parse_args()

    paper, readme = Path(args.paper), Path(args.readme)
    results, names = load_results(Path(args.results))
    (paper / "generated").mkdir(exist_ok=True)
    (paper / "figures").mkdir(exist_ok=True)
    for name, content in tex_files(results, names, read_manuscripts(paper)).items():
        (paper / "generated" / name).write_text(content, encoding="utf-8")
    draw_figure(results, names, paper / "figures" / "editing_effect.pdf")
    draw_figure(results, COMPACT_NAMES, paper / "figures" / "editing_effect_narrow.pdf",
                width=4.8, font=6.5)
    readme.write_text(fill_readme(readme.read_text(encoding="utf-8"), readme_table(results, names)),
                      encoding="utf-8")
    print(f"wrote {paper / 'generated'}, {paper / 'figures'} and the table in {readme}")


if __name__ == "__main__":
    main()
