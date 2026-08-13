# Related-work notes and differentiation

These are working notes for the manuscript, not a systematic review or a claim
of definitive novelty. Every comparison should be checked against the cited
paper and its latest public version before submission.

## Positioning

STRESS-Test studies detector reliability under transformations using four
connected ideas:

1. apply transformations to both human and machine text;
2. freeze a decision threshold instead of relying only on ranking metrics;
3. evaluate composed, realistic transformation pipelines;
4. report quality-, hardness-, and subgroup-aware results alongside averages.

The intended contribution is the joint protocol. Several individual elements
already appear in prior work and should not be presented as independently novel.

**Priority note (important).** Ideas 2 and 4 are substantially anticipated by
SHIELD (Ayoobi, Shahriar & Mukherjee, 2025), which made the case for
fixed-threshold, low-FPR, stability-aware, hardness-aware detector evaluation.
Any draft claiming these as contributions of this work is wrong and must be
corrected. What remains ours: applying transformations symmetrically to human
text, measuring false accusation across writer demographics, gold human
editing as a condition, heterogeneous composed pipelines, per-example
detector-relative hardness, and per-example quality-conditioned evasion.

## Comparison with closely related work

| Work | Relevant contribution | Relationship to STRESS-Test |
|---|---|---|
| **SHIELD (Ayoobi, Shahriar & Mukherjee, arXiv:2507.15286)** | **Closest prior work.** Argues AUROC is inadequate for deployment; introduces W-AUROC (low-FPR-weighted), SFD (stability as FPR dispersion across Youden's-J operating points), and their non-compensatory product URSS; adds a hardness-controllable "humanification" procedure (RMM / AWS / RHL) over MI-ranked AI- vs human-associated vocabularies; 87.5k human + 612.5k LLM samples, 7 styles, 7 generators | **Establishes the premises we adopt** — fixed operating points, low-FPR emphasis, stability, hardness-awareness. These must not be claimed as novel here. Three scoped differences: (1) direction — their humanification transforms machine text only, we transform human text too; (2) "fairness" — theirs means fair comparison *between detectors*, ours means disparity *across writer groups*; (3) hardness — theirs is a knob on transformation intensity, ours is a per-example, detector-relative score. Their deployment-equity motivation (undeserved penalization of legitimately authored student work) is the harm we instrument on learner corpora |
| Esperanto (Ayoobi et al.) | Synthesized-phrase robustness for AI detection of text origination | Same group; earlier robustness-oriented benchmark, cited as context for their research line. Verify year (SHIELD's Table 1 cites 2024; Scholar lists ACM HT 2025) |
| Erosion of LLM Signatures (Shahriar, Ayoobi & Mukherjee) | Detectability of human vs LLM scientific ideas after iterative paraphrasing | Direct precedent for repeated-transformation analysis; our composition axis uses heterogeneous chains rather than repetition of a single operation |
| RAID (Dugan et al.) | Large detector benchmark with adversarial attacks and per-domain thresholds at a fixed FPR | Motivates domain-aware operating points and strong low-FPR baselines; STRESS-Test additionally studies symmetric human-side transformations and composition |
| DetectRL (Wu et al.) | Evaluates attacks across human and machine text using AUROC/F1 | Motivates testing whether threshold-free summaries conceal false-accusation drift at a fixed operating point |
| DIPPER (Krishna et al.) | Controlled paraphrasing and evaluation at 1% FPR | Establishes paraphrase robustness as a central detector failure mode and motivates the operating point used here |
| Sadasivan et al. | Recursive paraphrasing, quality analysis, spoofing, and theoretical limits on detection | Motivates repeated transformations, explicit quality control, and caution about universal detector claims |
| Liang et al. | Documents detector bias against non-native English writing and analyzes perplexity as a mechanism | Motivates writer/register slices and the investigation of benign editing effects |
| MAGE | Multi-generator and multi-domain detection benchmark | Provides a natural future source for generator-diverse validation beyond the current HC3 core |
| M4GT-Bench | Multilingual and multi-generator evaluation | Provides a future multilingual extension; the current repository does not implement that extension |
| HC3 | Paired human/ChatGPT answers across five domains | Supplies the current machine-text core and therefore limits generator diversity |

## Claims that the current evidence can support

- Clean TPR and transformation robustness can rank detector families
  differently in the current HC3-based experiment.
- Fixed-threshold analysis exposes false-accusation movement that AUROC alone
  cannot localize.
- Detector vulnerabilities differ by mechanism: surface, likelihood, and
  supervised transformer detectors respond differently to the same changes.
- Writing-register slices are heterogeneous and cannot be reduced to a simple
  native/non-native ordering.

These are preliminary observations from the present data and calibration
regimes. They should not be generalized to commercial detectors, unseen
generators, or deployment populations without further experiments.

## Differentiation hypotheses still requiring confirmation

- No prior benchmark jointly covers symmetric transformations, realistic
  composition, fixed-threshold FAR **stratified by writer group**, per-example
  quality filtering, and per-example hardness. (Narrowed after reading SHIELD,
  which covers fixed thresholds and hardness-aware evaluation on the
  machine-text side.)
- Quality-adjusted evasion adds useful information beyond aggregate
  quality/attack-success trade-offs.
- A detector-relative hardness definition is more informative than a universal
  text-only difficulty score.
- Register and predictability explain subgroup FAR differences better than
  native status alone.

The first hypothesis requires a broader literature search. The remaining three
require independent calibration, completed human annotation, more generators,
and confirmatory statistical analyses.

## Submission checklist for related-work claims

- Verify paper titles, authors, venues, and version dates from primary sources.
  Esperanto's year and full author list are still unconfirmed.
- Confirm RAID and DetectRL transformation/composition details from their code
  and appendices.
- Re-read SHIELD before submission and confirm it does not report human-side
  FPR under transformation or any writer-demographic slice; the differentiation
  in this document depends on that being accurate.
- Review recent benchmarks of human-edited machine text, including Beemo-style
  evaluations.
- Replace categorical language such as “first,” “only,” or “none” with a scoped
  statement unless the literature search justifies it.
- Cite a source next to every quantitative comparison.
