# FINAL REVIEW, pass 1 · 27 Nov 2026 · whole paper (front matter, 1-4.7, end matter) · reviewer: Claude (FINAL-REVIEWER.md)

Verdict: MINOR FIXES (no number is wrong; no verdict changes). Top 3: P1 (chain-rule timing), P2 (archive claim), P4 (overclaim in 4.3).

Numbers traced (C1-C2): every number in the Abstract, Results 3.1-3.6, Discussion and Conclusion checked against
results/gate_v1.json, gate_v2.json, gate_v3.json, exposure_summary.json, baseline_uniform_site.json, sensitivity_H3.json,
sensitivity.csv, site_scaled_sensitivity.json, osm_building_level.json: all traced OK (0 untraced).
Release safety: no private or copyrighted file (data/private, measured_buildings.csv, gate_v1.csv, fig5 png, PDFs) has
ever been committed in any branch; safe to make the repo public.
Words: no "first", "novel", "proves", "causes", "significant"; collapse not linked to resonance (Introduction says so).

## Must fix before posting
| # | Where | Problem | Proposed fix | Kind |
|---|---|---|---|---|
| P1 | Methods 2.7, para 2 | "decided on 10 November, before V1 was run" - the decision log (PREREG-CHANGES row 12) says the AI assistant had already run V1 while testing the code; only the AUTHORS had not seen it | "(decided on 10 November, before the authors saw the V1 result; the AI assistant had run the check while testing the code, as recorded in the decision log)" | fact/honesty |
| P2 | Discussion 4.6, last sentence | "the code and all open input data are publicly archived with a Zenodo DOI" - the raw GHSL tile is not in the repo (too large; a script downloads it); the derived height grid is | "because the code, the derived grids and the open input data (or the script that downloads them) are publicly archived with a Zenodo DOI" | fact |
| P3 | Discussion 4.1, para 1 | "our larger check of the 47 buildings" now lacks the fix-1 caveat that Methods 2.8 (iv) and Results 3.1 carry | "In our secondary check of the 47 buildings that could be read separately, which may include buildings used to fit the formula, 28 (...)" | fact (consistency with fix 1) |
| P4 | Discussion 4.3, para 1, last sentence | "indicating that most of Bangkok's tallest mapped towers move into step with the deep basin under strong shaking" states as a finding what is a scenario (x 1.30 for every building) | "...104 of the 119 towers match the slow ground period; so if their periods lengthen by about 30% in strong shaking, most of Bangkok's tallest mapped towers would match it (Sections 2.8, 3.6)" | overclaim (A5) |
| P5 | Methods 2.1 and 2.8 (end) | "all are summarised in Table X" / "Table X lists every change" - Table X leaves out two notes about obtaining the 2026 paper; and "Table X" is a placeholder | "Table 1" everywhere; 2.8: "Table 1 lists every change to the methods made after pre-registration; the full list, including two notes, is PREREG-CHANGES.md in the repository" | fact + format |
| P6 | Abstract and Conclusion | "Of 314,806 built cells, 999 (0.32%) were exposed" - these are cells of the study box, which includes neighbouring provinces (113 of the 999 lie outside Bangkok) | add "in the study area": "Of 314,806 built cells in the study area, ..." (Abstract) and "Out of the 314,806 built cells in the study area" (Conclusion) | fact |

## Minor
| # | Where | Problem | Proposed fix | Kind |
|---|---|---|---|---|
| m1 | Results 3.1, 3.2 | "(Fig. 5, left)" / "(Fig. 5, right)" but the caption uses (a) and (b) (C5) | "(Fig. 5a)" / "(Fig. 5b)" | consistency |
| m2 | Methods 2.10 | "for help installing ... and for the wording of one decision-log entry and for wording help on" (double "and for"; Claude's own edit today) | "for help installing the software environment, for the wording of one decision-log entry, and for wording help on Discussion Sections 4.3, 4.4 and 4.6" | grammar |
| m3 | Methods 2.5 | "Poovarodom, Chanpheng & Warnitchai (2013)" - everywhere else (APA, 3 authors) "Poovarodom et al. (2013)" | "Poovarodom et al. (2013)" | style |
| m4 | Reference list | 2013 report publisher written as "Thailand Research Fund"; Methods 2.5 calls it a TSRI report; the PDF's Thai cover could not be read to confirm | publisher "Thailand Science Research and Innovation (TSRI)", matching Methods | consistency |

## Authors' choice (would add an argument, so only the authors can write it)
| # | Where | Reviewer question | Option |
|---|---|---|---|
| D1 | Introduction, last paragraph | The research question quoted is the map question, but the sealed V1-fail rule makes the formula test the paper's main question (title and abstract already do this). A reviewer may ask why the Introduction doesn't say so. | Hamza adds one sentence, or leave (the title, abstract and 4.1 already explain it) |
| D2 | 4.5 Limitations | B11 generalisability: nothing says what does not transfer (other cities, steel or other systems, other earthquakes) | one sentence by Captain, or leave |
| D3 | Introduction | B7: "exposure, not risk" is stated in Methods 2.1, 4.2, 4.5, Abstract and Conclusion, but not in the Introduction | leave (covered) or a clause by Hamza |
