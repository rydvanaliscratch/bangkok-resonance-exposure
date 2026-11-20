# Results: fact sheet (NOT paper text) — every number copied from results/*.json|csv on 20 Nov 2026
Drafted by Claude as a checklist; the authors write every sentence. Numbers only; interpretation goes in Discussion.

## 3.1 V1 — the formula against measured towers (results/gate_v1.json) [Fig 5 left]
- Verdict set: 8 buildings >= 150 m, longer period of each; pass mark >= 2/3 within +/-25% (i.e. 6 of 8).
- T = 0.019H, three readings of the 205 m chain: 5/8 (62.5%; 95% CI 24-92%), 4/8 (50%; 16-84%), 4/8 (50%; 16-84%) -> FAIL under every reading. Close calls within 3% of the +/-25% limit: none.
- Every failure: a tower swaying more slowly than predicted (formula error about -30% to -36%); no tower failed by swaying faster.
- Median error: -3% (reading 1), -18% (readings 2-3).
- Other formulas, same 8 buildings (reported alongside, never the verdict): T = 0.069N 4/8 or 5/8; ASCE other 2/8 or 1/8 (median -30% / -43%); ASCE concrete frame 3/8 or 4/8 (median +43% / +20%).
- Sensitivity (logged 12 Nov): with the chain left out, 4 of 6 = exactly 2/3 -> PASS at the mark. Not the verdict.
- Secondary result (added after pre-registration, Section 2.8 iv): all 47 buildings of Fig 5 (longer period, chains and 142-150 m excluded): 28/47 = 60% within +/-25% (95% CI 44-74%), median error -13%. Every marker: 53/82 = 65% (two markers of one building are not independent).

## 3.2 V2 — satellite vs OSM heights (results/gate_v2.json) [Fig 5 right]
- 1,540 cells with >= 3 OSM buildings (criterion >= 30 met).
- Pearson r = 0.41 (95% CI 0.36-0.46); Spearman rho = 0.51 (0.46-0.55); mean difference GHSL - OSM = +3.9 m (3.2-4.4); median ratio GHSL/OSM = 1.34 (1.31-1.37).
- By OSM cell-mean band (DECISIONS 10 Nov): 0-10 m (667 cells) GHSL median 12.4 vs OSM 6.9; 10-20 m (709) 17.1 vs 13.4; 20-40 m (123) 25.4 vs 26.0; 40-80 m (30) 29.1 vs 50.9; >= 80 m (11) 35.4 vs 110.0. Tallest OSM cell 158 m read as 42.7 m by GHSL.

## 3.3 V3 — the ground layer against independent stations (results/gate_v3.csv) [Fig 3]
- AIT outside the area. CU 0.73 vs 0.79 s (-8%), KU 0.64 vs 0.68 (-5%), TMD 0.69 vs 0.85 (-19%): agree. MU 0.64 vs 0.86 (-25.1%): disagrees, just outside.
- 3 of 4 agree; the criterion is EVERY station -> NOT MET. Layer lower than the station at all four. Layer not adjusted (sealed rule).

## 3.4 Main map and H1-H3 (results/exposure_summary.json, exposure_by_district.csv, sensitivity_H3.json) [Figs 4, 7]
- Layer 0.49-1.02 s (median 0.74). Exposed: 999 of 314,806 built cells (0.32%); among cells inside the formula's fitted range (7-142 m): 999 of 144,688 (0.69%).
- Exposed cells' heights: 29 m / 35 m / 45 m (5th / 50th / 95th percentile). >= 100 exposed, so H1-H3 tested.
- H1 SUPPORTED: 886 of the 999 in Bangkok's districts; half in 4 districts (Vadhana 167, Pathum Wan 130, Khlong Toei 95, Bang Rak 87); counted against all 999, 5 districts (+ Chatuchak 80); 25 districts have none.
- H2 NOT SUPPORTED: 0.7% of exposed cells are 15-40 storeys (threshold 60%).
- H3 SUPPORTED: 761 of 1,759 cells exposed under either formula change status with ASCE 'other' = 43% (threshold 10%). (ASCE concrete frame: no overlap at all, 9,577 cells all differ.)

## 3.5 Baseline and sensitivity (results/baseline_uniform_site.json, sensitivity.csv) [Fig 6]
- Baseline (one site period, 0.74 s): 865 exposed vs 999 with the map; 236 of 1,050 cells exposed under either differ (22%).
- Windows, T = 0.019H: 0.90-1.11: 449 (0.14%); 0.85-1.18: 705; 0.80-1.25: 999 (0.32%); 0.75-1.33: 1,378; 0.70-1.43: 1,879 (0.60%).
- Main window, other formulas: 0.069N 2,045 / 1,633 / 1,163 cells (storey 3.0 / 3.2 / 3.5 m); ASCE other 1,758 (0.56%); ASCE concrete frame 8,578 (2.7%).

## 3.6 Added analyses: building level (results/osm_building_level.json) — label: added after pre-registration, exploratory
- 24,469 OSM buildings with a height: 23,693 under 15 storeys, 657 with 15-40, 119 over 40.
- Everyday: ~1 s layer at each building: 334 match (306 under 15 storeys, 28 with 15-40, none over 40; 26-51 m). 6 s band (4.0-7.6 s): 16 match, all over 40 storeys (173-318 m) = 16 of the 119 towers; at exactly 6.0 s: 5.
- During shaking (x1.30): ~1 s layer 804 (all under 15 storeys); 6 s band 104 of 119 towers (130-318 m); at 6.0 s: 6.
