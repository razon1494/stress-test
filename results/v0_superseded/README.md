# Superseded results (July and August 2026)

**Do not cite these files.** They are kept so the correction can be checked.
The current results are in [`../EDITING.md`](../EDITING.md) and
[`../editing.json`](../editing.json).

An audit in December 2026 found these errors:

1. **Native writers from two corpora were pooled, and one set was counted
   twice.** The CEFR table was labelled W&I+LOCNESS, but it also contained
   ICNALE essays. Its "Native" column held 34 LOCNESS and 123 ICNALE essays on
   clean text, and 34 and 65 after grammar correction. The ICNALE table then
   reported the same ICNALE essays again, as if a second corpus agreed. All 15
   essays behind the "15.2%" LOCNESS rate were ICNALE essays, and they are the
   same 15 behind the "23.1%" ICNALE rate. Every detector flagged 0 of the 34
   LOCNESS essays. The claim that native writers are flagged most in both
   corpora was wrong.
2. **Some essays were on both sides of the split.** ICNALE Edited Essays repeat
   texts from ICNALE Written Essays. 338 texts were loaded twice, and 146 of
   them sat in both the calibration and the evaluation set.
3. **AI-polished essays were labelled as human.** 91 TOEFL essays rewritten by
   GPT-4 were counted as unedited human text.
4. **Some annotator corrections were applied wrongly.** When two corrections
   start at the same character, the old code damaged the text. 472 of the 3,350
   W&I+LOCNESS essays contain such corrections, so the human-editing rates are
   affected.
5. **The ranking claim was not supported.** The draft said accuracy and
   reliability rank detectors in nearly opposite orders. The rank correlation
   between clean detection rate and worst-case detection rate is +0.21
   (p = 0.64, seven detectors).
6. **The calibration story was wrong.** The draft said that calibrating on the
   evaluation set had hidden the native-writer effect. The change came from
   adding the ICNALE natives to the "Native" column, not from the calibration
   split.
7. **The documented command does not reproduce the table.** `PER_DOMAIN.md`
   needs `--min-human-docs 20`, but the default is 30.

The hardness and quality-adjusted evasion results have no known coding error.
They were dropped because the quintile differences rest on one to six texts
each, and because the similarity cutoff was never checked by human annotators.
