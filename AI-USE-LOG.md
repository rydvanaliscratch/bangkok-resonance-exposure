# AI use log

Venues increasingly ask about this (engrXiv/EarthArXiv screen for it; some student journals ban AI-drafted prose).
This log makes the answer easy and honest.

## Policy for this project

- **Code:** written with Claude (Anthropic). Every equation is listed in EQUATIONS.md; Rydvanali re-derives each one and ticks it there (in progress, not yet complete).
  The team checked the code's outputs against hand calculations (see tests/test_pipeline.py).
- **Prose, literature summaries, interpretation:** written by the authors. No AI-drafted text in the paper.
- **Data entry:** done by the authors from primary sources, each row cited.
- **Repository documentation** (README, HOW-TO-RUN, INPUTS, EQUATIONS, these logs, and the wording of DECISIONS.md entries marked "Claude recorded/recommended/drafted"): drafted by Claude, checked and approved by the authors. It is not part of the paper.

## Entries

| Date | Who | Tool | What it was used for | What we checked |
|---|---|---|---|---|
| 2026-09-25 | Rydvanali | Claude | Wrote the analysis pipeline, gates, figure scripts and tests | Tests pass on synthetic data; equations to be re-derived (EQUATIONS.md) |
| 2026-10-10 | Rydvanali | Claude | Before the pre-registration freeze: fixed H3 in scripts/06_sensitivity.py so its denominator matches PREREGISTRATION.md (cells exposed under either formula, not all built cells); added a test for it | Tests pass (3 passed); on synthetic data the old denominator gave 1.1%, the correct one 70% |
| 2026-10-12 | Rydvanali | Claude | Coded the pre-registered additions: 100-cell rule, uniform-site-period baseline, V1 Clopper–Pearson interval, V2 bootstrap intervals; added tests | 4 tests pass; interval checked against the textbook value (7/10 → 0.348–0.933) |
| 2026-10-13 | Rydvanali | Claude | V1 `condition` column: verdict on ambient (pre-earthquake) periods only, during/after reported; test added | 4 tests pass; a 'during' row 40% off does not change the verdict |
| 2026-10-26 | Rydvanali | Claude | Wrote the task guide for Hamza (Project2-Hamza-guide.docx, outside the repo); JHSS fit review | Read and sent by Rydvanali |
| 2026-10-27 | Rydvanali | Claude | Found the citation error (the formula paper is Ornthammarath et al. 2025, not "Yodsudjai"); drafted the V1 overlap rule and Fig 5 digitising rules (approved by Rydvanali, DECISIONS.md); rendered Fig 5 page as an image; sent one email to Dr Ornthammarath from Rydvanali's school account via Chrome, with Rydvanali's approval of the exact text (CORRESPONDENCE.md #4) | Rydvanali read and approved each rule and the email text before it was logged or sent |
| 2026-10-28 | Rydvanali | Claude | Replaced template placeholders (<Author 1>, <Author 2>) in LICENSE and README with the authors' names; corrected the formula citation in code comments and EQUATIONS.md | Rydvanali spotted the placeholders |
| 2026-10-30 | Rydvanali | Claude | Viewed a 70 dpi copy of Fig 5's page only to read the axis labels after a wrong calibration (no marker value read); drafted the V1 counting-unit rule (option B, approved by Rydvanali) | Rydvanali approved before any dot was read |
| 2026-11-01 | Rydvanali | Claude | Moved Hamza's two 30 Oct rows into the DECISIONS.md table (formatting only); drafted the amendment that has Claude's script read the Fig 5 markers, with Rydvanali's overlay and 20-marker checks | Approved by Rydvanali before any marker was read |
| 2026-11-01/02 | Rydvanali | Claude | Wrote scripts/digitise_fig5.py (reads the Fig 5 Mode-1 markers); after Rydvanali's 20-marker check found 3 failures, added the 'all-round' and 'not-a-solid-mass' tests | Rydvanali ran the script himself (identical output), did the overlay check and read 20 random markers by eye |
| 2026-11-03/04 | Rydvanali | Claude | After Rydvanali's run-2 check found check 5 (M018) false, added the closed-ring test to scripts/digitise_fig5.py and the 'solid_mass' flag; viewed close-ups of every dropped and every solid-mass detection; moved the run-2 check records to check20_run2/ | Rydvanali re-ran the script himself (identical output, same md5) and approved the fix and both decisions (DECISIONS 2026-11-04); Rydvanali checked the 15 removed detections in one close-up sheet (no third 20-marker check needed: no remaining marker moved; DECISIONS 2026-11-09) |
| 2026-11-10 | Rydvanali | Claude | Rewrote gates/v1_formula_check.py for the 27 Oct / 30 Oct / 10 Nov V1 rules (verdict set, longer marker, chain interpretations, R9 close calls, secondary results; test-data behaviour unchanged); merged the DECISIONS.md conflict with Hamza's V2 entry (both kept verbatim); checked 1 s site-period sources (Subedi 2021, Pornsopin 2024); critical review of the whole project; drafted PREREG-CHANGES.md; fixed Hamza's affiliation in CITATION.cff/.zenodo.json | Rydvanali approved each decision before it was logged; V1 not yet run by the authors |
| 2026-11-10 | Rydvanali | Claude | ORIGIN OF THE 'YODSUDJAI' ERROR (recorded for honesty): the wrong first-author name first appears in Claude's literature notes of 20 Sep 2026 (earthquake-project-options.md, outside the repo), with the correct journal, volume, title and formula; it was copied into the project plan and the sealed pre-registration without checking the PDF's author list. Claude found it on 27 Oct when reading the PDF | An AI citation error, caught before any result; the paper is identified unambiguously in the pre-registration by journal, year, formula and building count |
| 2026-11-15 | Rydvanali | Claude | Found the Poovarodom et al. 2013 TSRI report (149 Bangkok-area microtremor sites); wrote scripts/extract_rdg2013_sites.py, which reads site IDs, coordinates (Table 4.12) and TP (Table 4.15) from the PDF text, and built the new site_periods_points.csv (126 sites with a peak), hvsr_stations.csv (Subedi's 5 sites for V3) and a blind 20-site check sheet; wrote Hamza's task 4b guide | Page numbers checked against the PDF; 20 random rows to be checked blind by Hamza; Subedi values were checked by Rydvanali on 10 Nov |
| | | | | |

## Suggested statement for the paper

> The analysis code was written with an AI coding assistant (Claude, Anthropic) and verified by the authors
> against hand calculations and tests; the text and interpretation are the authors' own.
