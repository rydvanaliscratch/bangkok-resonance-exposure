# FINAL REVIEW, pass 2 · 27 Nov 2026 · whole paper + repository as it would go public · reviewer: Claude
Angles: earthquake engineer, statistician, reproducibility reviewer, preprint moderator, a reader of the public repo.
Pass 1 fixes re-read in place (all applied correctly).

Verdict: ONE BLOCKING ISSUE (R1, a release decision), otherwise minor fixes.

## Blocking
| # | Problem | Evidence | Options |
|---|---|---|---|
| R1 | Making the repo public publishes Dr Ornthammarath's private reply, which fix 1 just removed from the paper | CORRESPONDENCE.md row 4 (his reply's content); DECISIONS.md 13 Nov rows; PREREG-CHANGES.md row 17; paper/METHODS-OUTLINE.md line 54. Also in git history, so deleting the lines now would not hide it | A: post the preprint with the repo still private, make it public (and get the Zenodo DOI) after he replies; B: rewrite the history to remove the sentences (tag v0.1-prereg unaffected), Hamza re-clones; C: publish as is (contradicts fix 1) |

## Minor (paper)
| # | Where | Problem | Proposed fix |
|---|---|---|---|
| n1 | Methods 2.10 | "re-derived all 13 equations" but the paper numbers only (1)-(6); a reader will look for 13 | "re-derived all 13 equations used in the code (EQUATIONS.md)" |
| n2 | Methods 2.10, Discussion 4.6, E5 | depend on R1: if A, "is in a public repository" -> "will be made public" and the DOI line changes | wording follows the R1 choice |
| n3 | PDF (EarthArXiv moderation) | each page must show it is a non-peer-reviewed preprint, or the title page must | header on every page: "Non-peer-reviewed preprint submitted to EarthArXiv" |
| n4 | Fig. 5(a) | errors plus building heights let a reader work back to the 8 measured periods (T = 0.019H / (1 + error)) | no change; say so in the email to Prof. Poovarodom |

## Minor (repository, before it goes public)
| # | File | Problem | Proposed fix |
|---|---|---|---|
| g1 | README.md | does not say the key results: V1 failed, so the map is labelled unreliable; a reader of the repo alone would take the map at face value | add a 3-line "Status" paragraph (results + link to the preprint) |
| g2 | README.md licence table | data/inputs/osm_buildings.geojson is OSM data (ODbL) but only gate_v2_cells.csv is listed; district licence says "see HDX page" | list osm_buildings.geojson as ODbL; districts "CC BY-IGO" |
| g3 | CITATION.cff | Hamza's affiliation "Future World, Bahria Town" | "Future World Roots Schools and Colleges, Karachi, Pakistan" |
| g4 | requirements.txt | package versions not pinned; a reader in a year may get different versions | Captain runs one command on his Mac to save the exact versions (requirements-lock.txt) |

## Checked and fine
- Earthquake engineer: V1 failure scope stated (towers only; map cells 29-45 m untested, 4.1); x 1.30 for all buildings named as a limitation (4.5); no shaking, damping or strength modelled and "not a risk map" (4.2).
- Statistician: n = 8 with exact intervals; bootstrap for V2; H1 and H2 verdicts also hold with the site layer raised (3 districts; 12.0% in 15-40 storeys, Results 3.5).
- Units: equations state s and m; Eq. (3) and (4) coefficients recomputed from ASCE feet values (0.0488, 0.0466) correct.
- Pre-registration items (ANBH, 0.5 m built-cell rule, 3.2 m storeys, Clopper-Pearson, bootstrap) are in PREREGISTRATION.md, so they correctly do not appear in Table 1.
- OSM business e-mail addresses inside osm_buildings.geojson are public OSM tags (ODbL), not personal data we collected.
- engrXiv: submissions temporarily disabled since 20 Nov 2026 (engrxiv.org home page); EarthArXiv stays the target. Do not post to both.
