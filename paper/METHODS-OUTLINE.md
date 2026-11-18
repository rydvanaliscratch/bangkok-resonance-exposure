# Methods: outline and fact sheet (NOT paper text)

Drafted by Claude on 10 Nov 2026 as a checklist. **Every sentence of the paper is written by Rydvanali and Hamza.**
Use your own words; this file only lists what each subsection must contain and where each fact comes from.
Numbers that are RESULTS (counts, r values, verdicts) go in Results, not here.

## 2.1 Study design and pre-registration
- Desk study, open data plus published measurements; no fieldwork.
- Pre-registration sealed 13 Oct 2026, git tag `v0.1-prereg` (commit 615db02), before any real data file was opened. [PREREGISTRATION.md]
- H1 (< 10 of 50 districts hold half the exposed cells), H2 (>= 60% of exposed cells 15-40 storeys), H3 (>= 10% of cells flip with ASCE 7). 100-cell rule. [PREREGISTRATION.md]
- Every later change listed with date and reason; pass marks never moved. [PREREG-CHANGES.md: 18 rows; DECISIONS.md]
- Not a risk assessment; nothing about individual buildings. [PREREGISTRATION.md, last section]
- JHSS reviewers praise checks done before claims: say plainly that predictions and checks were fixed in advance. [JHSS-DESIGN-NOTES.md line 59]

## 2.2 Study area and grid
- Box 100.30-100.95 E, 13.48-14.00 N; WGS 84 / UTM 47N (EPSG:32647); 100 m cells. [src/resonance/config.py]
- 411,348 cells, of which 314,806 built (GHSL height >= 0.5 m). [results/heights_summary.json]
- Bangkok's 50 districts: HDX COD-AB Thailand (Royal Thai Survey Department), file tha_adm_rtsd_itos_20210121_SHP.zip, cut by scripts/make_districts.py; version date + licence from Hamza (PENDING). [DECISIONS.md 15 Nov]

## 2.3 Building heights
- GHSL GHS-BUILT-H R2023A, ANBH (average net building height = average height over the built surface of the cell), epoch 2018, 100 m, tile R8_C28; downloaded by Hamza 30 Oct 2026. [DECISIONS.md 30 Oct]
- Why ANBH, not AGBH: dilutes towers less. [DECISIONS.md 25 Sep]
- Storeys = height / 3.2 m (varied 3.0 / 3.5). [PREREGISTRATION.md]

## 2.4 Building periods
- Equation 1: T = 0.019 H (Ornthammarath et al. 2025a, J. Build. Eng. 100:111691, eq. 17; NOTE there is a second 2025 Ornthammarath paper (2025b, Bull. Earthq. Eng.) on Bangkok ground motion: cite them as 2025a and 2025b; fitted to 74 Bangkok RC buildings, 7-142 m; T1 = the longer of the two directions). [EQUATIONS.md E1; DECISIONS.md 27 Oct]
- One sentence on the 'Yodsudjai' name in the pre-registration (same paper). [DECISIONS.md 27 Oct; AI-USE-LOG.md 10 Nov]
- Comparison formulas: T = 0.069 N; ASCE 7 'all other systems' 0.0488 H^0.75 (the H3 test); ASCE 7 concrete moment frame 0.0466 H^0.9. [EQUATIONS.md E2-E4]

## 2.5 Site periods
- Bangkok basin has peaks near 1, 3 and 6 s (cite Ornthammarath et al. 2023 Fig 9, NOT pers. comm.). Explain the two physically: ~1 s shallow soft clay; ~6 s deep basin sediments (bedrock ~500-900 m: Ornthammarath et al. 2025 BEE). [CORRESPONDENCE.md #1]
- Peak used for the primary map and H1-H3: ~1 s, decided 10 Nov before any value entered; reasons (H2 band, formula's fitted range, cell averages). [DECISIONS.md 10 Nov]
- Data (changed 15 Nov, before the main map): 126 microtremor-HVSR sites with a peak (of 149; 23 'No peak' left out) from Poovarodom, Chanpheng & Warnitchai 2013 (TSRI report RDG5330026, Tables 4.12 + 4.15), extracted by script (scripts/extract_rdg2013_sites.py); 20 random rows checked blind by Hamza. Earlier 5-site version (Subedi 2021) recorded in the log. [data/inputs/site_periods_points.csv; DECISIONS.md 15 Nov]
- ONLY 19 of the 126 sites lie inside the study box; the other 107 are in surrounding provinces and shape the layer at the edges [DECISIONS.md 18 Nov]. Say both numbers.
- Layer: linear interpolation inside the points' outline, no extrapolation; layer 0.49-0.74-1.02 s (min-median-max); covers the whole study box. [scripts/04_site_periods.py; DECISIONS.md 15 Nov]
- Say openly: one value per site (so central = possible = robust); the studies disagree somewhat (Subedi's values are higher; Pornsopin et al. 2024 report 2-5 s for Bangkok). [DECISIONS.md 10 and 15 Nov]

## 2.6 Resonance index and exposure
- Equation: R = T_building / T_site; a cell is exposed if 0.80 <= R <= 1.25 (within a factor 1.25 either way). [EQUATIONS.md E5-E6]
- WHERE 0.8-1.25 COMES FROM: needs a citation (open item for the literature check). [JHSS-DESIGN-NOTES.md item 4]
- Sensitivity: windows 0.90-1.11 ... 0.70-1.43; storey heights; formulas. [config.py SENSITIVITY_*]
- Baseline (pre-registered): one city-wide site period = median of the layer over built cells. [EQUATIONS.md E13]
- H1-H3 metrics and the 100-cell rule. [PREREGISTRATION.md]

## 2.7 Checks of the method (gates)
- V1: source Poovarodom et al. 2026 Fig 5 (ambient, pre-earthquake, 112 buildings); markers read by a script; human checks (two random 20-marker checks, seed 20261101, 5 m / 5% rule; the 15 removed detections viewed); R8 control slope 0.0200 vs paper 0.0202; verdict set >= 150 m (overlap rule) using the longer marker per building; 205 m chain read as two pairs, all pairings; pass >= 2/3 within +/-25%; Clopper-Pearson 95% interval. [DECISIONS.md 27 Oct-10 Nov; PREREG-CHANGES.md 4-12]
- V2: OSM buildings (Overpass, 30 Oct 2026, ODbL); height tag else levels x 3.2 m; cells with >= 3 OSM buildings; r, rho, bias, median ratio; bootstrap 2,000 resamples, seed 20261012. [gates/v2_osm_heights.py; DECISIONS.md 30 Oct, 9 Nov]
- V3: the 5 Subedi et al. 2021 sites, not used in the layer (AIT lies outside the box, so 4 are compared); criterion: every independent station within +/-25% of its T0. [data/inputs/hvsr_stations.csv; DECISIONS.md 15 Nov]

## 2.8 Analyses added after pre-registration (label each one)
- 6 s deep-basin scenario: 4.0-7.6 s range (Pananont et al. 2026; NZ delegation TSER2025) and 6.0 s. [DECISIONS.md 10 Nov]
- Building-level check with OSM heights (script 8). [DECISIONS.md 10 Nov]
- During-earthquake periods x 1.30 (Yamanaka et al. TSER2025). [DECISIONS.md 10 Nov]
- After V1: the all-buildings V1 result relabelled on the basis of Dr Ornthammarath's reply (withheld; withdrawn 27 Nov). [DECISIONS.md 13-15 Nov]

## 2.9 Assumptions (JHSS item 10: numbered, each with its expected direction of bias)
- A1 Ambient formula; real periods lengthen in strong shaking (direction: everyday matches shift in a quake; see 2.8).
- A2 A cell-average height is not any building's height (V2: tall cells read about 1/3 of OSM; towers invisible to the map).
- A3 Storey height 3.2 m (varied).
- A4 Site layer: 126 sites, but only 19 inside the box, one value per site (UPDATED 18 Nov; the old '5 points, 21% coverage' is out of date).
- A5 GHSL epoch 2018: towers built after 2018 are missing (fewer tall cells).
- A6 OSM heights mostly levels x 3.2 m; OSM skewed to large central buildings.
- A7 Soil treated as linear: no lengthening of the site period in strong shaking.
- A8 Formula applied above its fitted range (> 142 m) for towers; this is what V1 tests.

## 2.10 Software, reproducibility and AI use
- Python environment `brx`; 4 automated tests pass; all code on GitHub; Zenodo DOI (pending); pre-registration tag. [HOW-TO-RUN.md; RELEASE-AND-DOI.md]
- AI use, honestly: code and the Fig 5 reading script written by Claude (Anthropic), checked by the authors; text by the authors. [AI-USE-LOG.md]
