# Building the manuscript

| File | For | Limit |
|---|---|---|
| `main.tex` | Neutral draft with author name | none |
| `bea2027.tex` | BEA 2027, anonymous, ACL format, due 5 February 2027 | 8 pages before "Limitations" |
| `aied2027.tex` | AIED 2027 full paper, double-masked, Springer format, abstract due 22 January and paper due 1 February 2027 | 14 pages with references, no appendix |

Submit to one venue only. The venue files share `common.tex`, `generated/`,
`figures/` and `references.bib` with the neutral draft. Red text in brackets marks
what the authors must fill in or confirm. The BEA 2027 call was not posted when the
draft was written, so it follows the 2026 rules.

`bea2027.tex` needs `acl.sty` and `acl_natbib.bst` from
[acl-org/acl-style-files](https://github.com/acl-org/acl-style-files) in this folder.
`aied2027.tex` uses the `llncs` class that ships with TeX Live and MiKTeX.

Run `python scripts/18_paper_artifacts.py` from the repository root first. It
fills `generated/` and the figure from `results/editing.json`. Results are never
typed into the manuscripts by hand.

The manuscript uses BibTeX citations and a committed vector figure. Build it
with `latexmk` so references and cross-references receive all required passes:

```bash
cd paper
latexmk -pdf -file-line-error -halt-on-error -interaction=nonstopmode main.tex
```

Do not enable a LaTeX or Overleaf **draft/fast** compilation mode: that mode can
replace included graphics with filename boxes. A successful build must contain
a populated References section, resolved numbered citations, and the rendered
`figures/editing_effect.pdf` chart.

GitHub Actions performs the same build and rejects the output when the
bibliography is empty, citations or references are unresolved, or Figure 1 was
not read by the compiler. The workflow artifact contains `main.pdf`, `main.bbl`,
and `main.log` for inspection.
