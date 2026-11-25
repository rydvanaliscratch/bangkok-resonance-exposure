# AI use log

Venues increasingly ask about this (engrXiv/EarthArXiv screen for it; some student journals ban AI-drafted prose).
This log makes the answer easy and honest.

## Policy for this project

- **Code:** written with Claude (Anthropic). Every equation is listed in EQUATIONS.md; Rydvanali re-derives each one and ticks it there (NOT YET DONE as of 15 Nov 2026; must be done before submission, or this sentence is removed).
  The team checked the code's outputs against hand calculations (see tests/test_pipeline.py).
- **Prose, literature summaries, interpretation:** written by the authors. No AI-drafted text in the paper.
- **Data entry and extraction:** values read from figures and tables by Claude-written scripts (Fig 5 of Poovarodom et al. 2026: scripts/digitise_fig5.py; Poovarodom et al. 2013 site table: scripts/extract_rdg2013_sites.py) or typed by Claude (Subedi et al. 2021, 5 rows), then checked by the authors against the source (Fig 5: two blind 20-marker checks and an overlay check by Rydvanali; Subedi: all 15 numbers by Rydvanali; Poovarodom 2013: blind 20-site check by Hamza, pending). Each row cites its source. (Corrected 15 Nov 2026: this line earlier said 'done by the authors', which stopped being true when the scripts were introduced on 1 and 15 Nov.)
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
| 2026-11-15 | Rydvanali | Claude | Corrected two policy lines that were no longer true (data entry; equation re-derivation status); added the 'Who did what' table and the checklist for the paper's AI statement; wrote scripts/make_districts.py and Hamza's districts guide | Rydvanali asked for these on 15 Nov after reading the log |
| 2026-11-23 | Rydvanali | Claude | Fact-check and grammar check of Hamza's Introduction draft (author-written): sentence table with sources, 28 proposed changes listed one by one, nothing edited before approval (paper/INTRODUCTION-CHECK.md); verified Hamza's look-ups A1-A3 | Every claim checked against the source text (publisher pages, PDFs in data/private/literature, TSER2025 abstracts, news reports). Claude also found 5 errors in its OWN 21 Nov task-B notes and recorded them |
| 2026-11-24 | Rydvanali | Claude | Applied the approved fact and grammar fixes (1-28, D1-D6) to Hamza's Introduction and, at Rydvanali's request, cut and linked sentences to fix three weak spots (changes 29-35: deletions and linking words only, no new content) | Each change listed in paper/INTRODUCTION-CHECK.md; word count 798; Hamza's approval pending |
| 2026-11-25 | Rydvanali | Claude | Full-paper check (citations, overlaps, wording) with fixes listed in DECISIONS.md; removed titles from figures (code change); joined the authors' caption facts into full figure-caption sentences (the authors approve or rewrite them) | Figures checked against results files and viewed; one unsupported citation found and corrected against the source |
| | | | | |

## Who did what (contributions; added 15 Nov 2026 so the log shows the whole picture, not only the AI's part)

| | Rydvanali (lead author) | Hamza (co-author) | Claude (AI assistant, not an author) |
|---|---|---|---|
| Question and design | Chose this project from several options; set the hypotheses and pass marks; sealed the pre-registration | Confirmed the pre-registration and the V1 rule before sealing | Proposed the project idea, plan and draft hypotheses (Sep-Oct) |
| Decisions after the seal | Made every decision in DECISIONS.md (chose among options, sometimes asked for changes, e.g. splitting linked markers) | Confirmed the 10 Nov decisions | Drafted options and recommendations; recorded them |
| Data | Obtained the 2026 paper from its author; checked Fig 5 (overlay, two blind 20-marker checks, 15 removed detections); checked all Subedi values; downloaded the 2013 report | Downloaded the GHSL heights and 24,469 OSM buildings; ran scripts 1-3 and gate V2; districts file and 20-site check (in progress) | Found sources; wrote the scripts that read Fig 5 and the 2013 table |
| Code and runs | Ran every script on his own computer and confirmed identical output | Ran scripts 1-3 and V2 | Wrote all analysis code and tests |
| Correspondence | Wrote and sent the emails (one, 27 Oct, sent via Chrome by Claude with his approval of the exact text) | - | Drafted email texts on request |
| Paper | Writes Methods, Results, half the Discussion | Writes Introduction, literature check, half the Discussion | Outlines and fact-checks. From 17 Nov 2026: language editing (grammar) and fact-checking of drafts the authors wrote first; each change approved by the authors; no new arguments or whole paragraphs |

## What the paper's AI statement must cover (the authors write the wording)
The statement must not be narrower than this log. It must mention: (1) the analysis code; (2) the scripts that extracted data
from Fig 5 and from the 2013 site table, and the authors' checks of them; (3) help finding sources and drafting decision rules
and reviews of the project; (4) language editing and fact-checking of author-written drafts (from 17 Nov 2026);
(5) that interpretation and decisions are the authors', and the text was drafted and approved by them.

## Earlier suggested statement (superseded 15 Nov 2026: too narrow, see above)

> The analysis code was written with an AI coding assistant (Claude, Anthropic) and verified by the authors
> against hand calculations and tests; the text and interpretation are the authors' own.

## Other AI tools (added 21 Nov 2026)
- Hamza (S.M.H.S.) reported via Rydvanali on 21 Nov 2026: he used **Gemini (Google)** for his 9 Nov DECISIONS.md line (the one ending '[cite: 1]') and, clarified on 21 Nov, for help installing Miniforge (the Python environment). Gemini did no research, analysis or paper writing. The paper's AI statement must name Gemini as well as Claude.
- 21 Nov 2026: Hamza also used **Claude (his own account)** for the literature search 3a-3e (report pasted by Rydvanali). Its findings were cross-checked by Claude in Rydvanali's session; one error found (it named the 2026 JEE paper 'Ko et al.'; the PDF shows Poovarodom as first author). Final record: paper/LITERATURE-CHECK.md. The AI statement must mention AI-assisted literature searching, with sources checked by the authors.
- 24 Nov 2026: Hamza (via Rydvanali) used NO AI tool to write the Introduction (about five hours, from the task-B notes and sources given to him). The only AI involvement in the Introduction is Claude's fact-check and language edits (paper/INTRODUCTION-CHECK.md), approved by both authors.
