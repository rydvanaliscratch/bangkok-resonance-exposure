# AI use log

Venues increasingly ask about this (engrXiv/EarthArXiv screen for it; some student journals ban AI-drafted prose).
This log makes the answer easy and honest.

## Policy for this project

- **Code:** written with Claude (Anthropic). Every equation is listed in EQUATIONS.md and was re-derived by Rydvanali.
  The team checked the code's outputs against hand calculations (see tests/test_pipeline.py).
- **Prose, literature summaries, interpretation:** written by the authors. No AI-drafted text in the paper.
- **Data entry:** done by the authors from primary sources, each row cited.

## Entries

| Date | Who | Tool | What it was used for | What we checked |
|---|---|---|---|---|
| 2026-09-25 | Rydvanali | Claude | Wrote the analysis pipeline, gates, figure scripts and tests | Tests pass on synthetic data; equations to be re-derived (EQUATIONS.md) |
| 2026-10-10 | Rydvanali | Claude | Before the pre-registration freeze: fixed H3 in scripts/06_sensitivity.py so its denominator matches PREREGISTRATION.md (cells exposed under either formula, not all built cells); added a test for it | Tests pass (3 passed); on synthetic data the old denominator gave 1.1%, the correct one 70% |
| 2026-10-12 | Rydvanali | Claude | Coded the pre-registered additions: 100-cell rule, uniform-site-period baseline, V1 Clopper–Pearson interval, V2 bootstrap intervals; added tests | 4 tests pass; interval checked against the textbook value (7/10 → 0.348–0.933) |
| 2026-10-13 | Rydvanali | Claude | V1 `condition` column: verdict on ambient (pre-earthquake) periods only, during/after reported; test added | 4 tests pass; a 'during' row 40% off does not change the verdict |
| | | | | |

## Suggested statement for the paper

> The analysis code was written with the assistance of Claude (Anthropic). All equations were derived and
> verified by the authors, and the code is openly available (DOI). The text, literature review and
> interpretation are the authors' own.
