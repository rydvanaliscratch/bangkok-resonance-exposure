# 2. Methods (authors' text; first draft 2.1-2.10 approved 17-20 Nov 2026; style pass approved 20 Nov 2026; language editing and fact-checking by Claude, see AI-USE-LOG.md)

## 2.1 Study design and pre-registration

This study set out to answer the question, “What fraction of Bangkok’s built stock has an estimated fundamental period within a factor of 1.25 of its local site period, and how is that fraction distributed across the city’s districts?” It was a desk study with no fieldwork, using open data and existing published measurements.

We wrote a pre-registration and froze it before any real data file was opened. It was frozen as the git tag v0.1-prereg (commit 615db02) on 13 October 2026; a git tag is a permanent, dated label in the project’s code history that anyone can check. Both authors confirmed it. The pre-registration set three hypotheses with the following thresholds:

- **H1:** half of the exposed cells lie in fewer than 10 of Bangkok’s 50 districts;
- **H2:** at least 60% of exposed cells are in the range of 15–40 storeys, where the storey count is the cell’s average net building height (GHSL ANBH) divided by 3.2 m and describes the cell, not any individual building;
- **H3:** at least 10% of the cells exposed under either formula change status when Eq. (1) is replaced by the ASCE 7 formula for “all other structural systems”, Eq. (3) (Section 2.4).

It also set the 100-cell rule: if fewer than 100 cells are exposed, H1–H3 are only described, not tested.

The pre-registration also fixed three checks of the method, each with a criterion set in advance. V1 compared the formula with periods measured in real Bangkok buildings under everyday conditions before the 28 March 2025 earthquake (Poovarodom et al., 2026); it passes if at least two-thirds are within ±25%. If it fails, the paper becomes a study of the ability of standard formulas to reproduce measured building periods, and the map is labelled unreliable. V2 compared the satellite heights with OpenStreetMap heights in at least 30 cells, each containing at least three OpenStreetMap buildings, and reported the correlation and bias. V3 compared the site-period layer with stations it was not built from; it passes if every station is within its published range or within ±25% of its period; if a station disagrees, the layer is not adjusted to fit it. On 12 October, before the freeze, we added three reporting choices that do not change any pass mark: a baseline that uses one city-wide site period, a 95% Clopper–Pearson interval for V1, and bootstrap intervals (2,000 resamples) for V2.

Every change made after the freeze was logged with its date and reason. None of these changes moved a threshold, and all are summarised in Table 1. The pre-registration contains one citation error: it names the source of our formula as “Yodsudjai et al. (2025)”; the correct reference is Ornthammarath et al. (2025a), with the same journal, formula and data. This error was found on 27 October, before any result existed.

Finally, this study is not a risk assessment and says nothing about individual buildings.

## 2.2 Study area and grid

The study area was a box from 100.30° to 100.95° E and 13.48° to 14.00° N. It covers all 50 districts of the Bangkok Metropolis as well as the edges of neighbouring provinces. We worked in WGS 84 / UTM zone 47N (EPSG:32647), a coordinate system measured in metres, and divided the area into a grid of 100 m × 100 m cells. This matches the 100 m resolution of the GHSL height data (Section 2.3), which use a different map projection, so their heights were averaged onto our grid. The grid contains 411,348 cells, of which 314,806 are built cells, defined as cells with a GHSL building height of at least 0.5 m; cells below that count as unbuilt. All statistics were computed over built cells.

The 50 districts come from Thailand’s official administrative boundaries (Royal Thai Survey Department), distributed by the UN’s Humanitarian Data Exchange (HDX) as the file tha_admin_boundaries.shp.zip (downloaded on 17 November 2026; licence: CC BY-IGO), and were cut to Bangkok by a script.

## 2.3 Building heights

Our satellite height data come from the data set GHS-BUILT-H, release R2023A, from the European Commission’s Joint Research Centre (JRC) (Pesaresi & Politis, 2023); it is free and open, and reuse is permitted if the source is acknowledged. This data set was built from two 30 m elevation maps (ALOS AW3D30 and NASA SRTM) and Sentinel-2 satellite images from 2017–2018, and it represents the year 2018.

We used the ANBH layer (average net building height), which gives the average height over only the built-up part of each 100 m cell, from tile R8_C28. We chose ANBH over the gross version (AGBH) because AGBH averages over the whole cell, empty ground included, so tall buildings are diluted even more. The tile was downloaded by a script on 30 October 2026 and placed on our grid as described in Section 2.2. As defined for H2 (Section 2.1), we converted heights into storeys by dividing each cell’s average height by 3.2 m. Each cell’s height is an average, not the height of any individual building (see Section 2.9, A2).

## 2.4 Building periods

We estimated each cell’s building period T (in seconds) from its height H (in metres) with

&nbsp;&nbsp;&nbsp;&nbsp;T = 0.019 H &nbsp;&nbsp;&nbsp;&nbsp;(1)

(Ornthammarath et al., 2025a, eq. 17). Equation (1) was fitted to periods measured in 74 Bangkok reinforced-concrete buildings, 7–142 m tall. It describes T1, the longer of a building’s two main sway periods; the paper also gives T2 = 0.017H for the shorter direction, which we did not use. It describes everyday, small-amplitude sway, not the stronger shaking of an earthquake. We applied it to each cell’s average height from Section 2.3.

Equation (1) is only fitted for heights of 7–142 m. Our tallest cell average is 71 m, so no cell lies above that range, but 170,118 of the 314,806 built cells (54%) are below 7 m. Those cells have periods below about 0.13 s, much too short to match the ground (Section 2.5), so they cannot affect the count of exposed cells.

For comparison we also used three other formulas:

&nbsp;&nbsp;&nbsp;&nbsp;T = 0.069 N, with N = H / 3.2 m the number of storeys &nbsp;&nbsp;&nbsp;&nbsp;(2)

&nbsp;&nbsp;&nbsp;&nbsp;T = 0.0488 H<sup>0.75</sup> &nbsp;&nbsp;&nbsp;&nbsp;(3)

&nbsp;&nbsp;&nbsp;&nbsp;T = 0.0466 H<sup>0.9</sup> &nbsp;&nbsp;&nbsp;&nbsp;(4)

Equation (2) is the storey form from the same paper (Ornthammarath et al., 2025a, eq. 16). Equations (3) and (4) are the ASCE 7-22 approximate periods for “all other structural systems” and for concrete moment-resisting frames (ASCE, 2021, Table 12.8-2); ASCE 7 gives their coefficients in foot units, which we converted to metres. Only Eq. (3) is used for the H3 test; Eq. (4) is reported alongside but is not the test, as the pre-registration states.

## 2.5 Site periods

Earthquake recordings in the Bangkok basin show a main peak at long periods, about 5–7.5 s, and smaller peaks between 0.5 and 2 s (Ornthammarath et al., 2023, Fig. 9). The ~1 s peak comes from the shallow soft clay; the long-period peak comes from the deep basin sediments. We used the ~1 s peak for the main map and for H1–H3. We decided this on 10 November 2026, before any site-period value was entered, for two reasons: (a) the pre-registered H2 band of 15–40 storeys only makes sense near a 1–2 s site period; and (b) under Eq. (1), a 6 s peak would need cell-average heights of 253–395 m, far above the tallest cell average of 71 m.

The site-period values come from microtremor measurements (recordings of the ground’s small everyday vibrations) reported by Poovarodom et al. (2013), a Thailand Science Research and Innovation (TSRI) report, project RDG5330026. The report lists 149 sites; 23 showed no clear peak and were left out, leaving 126. Only 19 of these lie inside the study area; the other 107 are in surrounding provinces. A script read the coordinate and period tables of the report (Tables 4.12 and 4.15), and one author (S.M.H.S.) checked 20 random rows against the report by hand, without seeing the script’s values; all 20 agreed exactly (coordinates and periods).

We filled in the gaps between the sites by straight-line (linear) interpolation between neighbouring sites, inside the outline of the sites only, with no extrapolation beyond them. Because the sites surround the study area, every cell received a value. The resulting layer ranges from 0.49 to 1.02 s across the study area, with a median of 0.74 s.

The layer has two weaknesses. First, each site has only one value, so the layer has no uncertainty range. Second, studies disagree: Subedi et al. (2021) measured somewhat higher values than the layer at four sites, and Pornsopin et al. (2024) report 2–5 s for Bangkok, a different peak. Subedi et al.’s (2021) five sites were not used to build the layer; they serve as the independent check V3 (Section 2.7).

## 2.6 Resonance index and exposure

To compare the building and the ground, we computed for each cell the ratio

&nbsp;&nbsp;&nbsp;&nbsp;R = T<sub>building</sub> / T<sub>site</sub> &nbsp;&nbsp;&nbsp;&nbsp;(5)

A cell is in resonance, which we call exposed, when

&nbsp;&nbsp;&nbsp;&nbsp;0.80 ≤ R ≤ 1.25 &nbsp;&nbsp;&nbsp;&nbsp;(6)

that is, within a factor of 1.25 either way, because 0.80 = 1 / 1.25. This window was fixed in the pre-registration. It is a convention, not a physical resonance band: published studies use different criteria, from overlapping frequency ranges (Gangone et al., 2023) to 0.5–1.5 times the site period (Keçeli & Cevher, 2018).

We also tested four other windows, 0.90–1.11, 0.85–1.18, 0.75–1.33 and 0.70–1.43, all built the same way. We also varied the storey height (3.0, 3.2 and 3.5 m) and used the four formulas of Section 2.4. As the pre-registered baseline, we repeated the same calculation with one city-wide site period (the median over built cells, 0.74 s) instead of the map, to see whether the map changes the answer. For H1, each cell was assigned to the district containing its centre, and cells outside Bangkok’s 50 districts were not counted.

## 2.7 Checks of the method

**V1.** The measured periods come from Fig. 5 of Poovarodom et al. (2026), which shows everyday (ambient) periods of 112 Bangkok buildings, 8.5–242 m tall, measured before the 2025 earthquake. The values appear only as dots on a graph, not in a table. The dots were turned into numbers by a script (`scripts/digitise_fig5.py`, written with an AI assistant, Claude, Anthropic) that read the dot positions from the figure. We checked the script in two ways. (a) One author (R.Y.) compared 20 randomly chosen dots by hand (seed 20261101) with a 5 m / 5% tolerance; after one round of fixes, 19 of 20 agreed. The one failure was then fixed, which removed 15 false detections, all of which were viewed by eye. (b) A line fitted through the script’s dots gave a slope of 0.0200, against the paper’s 0.0202, within the 3% limit set in advance.

Only buildings 150 m or taller count for the V1 verdict. Equation (1) was fitted on buildings up to 142 m, so taller buildings cannot be among its fitting buildings (with an 8 m margin for reading error). This rule was set on 27 October 2026, after the pre-registration but before any dot was read. Each building was tested once, using the longer of its two periods (the paper joins a building’s two dots with a line). Four dots at 205 m lie on one line and could not be assigned clearly; we read them as two buildings and computed and reported all three possible pairings (decided on 10 November, before the authors saw the V1 result; the AI assistant had run the check while testing the code, as recorded in the decision log). We then calculated a 95% Clopper–Pearson interval for the result.

**V2.** The comparison data were 24,469 OpenStreetMap (OSM) buildings with a height, downloaded on 30 October 2026 (licence: ODbL). Each building’s height was taken from its height tag where present (only 6% of buildings had one) and was otherwise estimated as its number of levels × 3.2 m. We compared the GHSL height with the average OSM height in cells with at least three OSM buildings, and computed the correlation (Pearson r and Spearman ρ), the mean difference and the median ratio, each with a 95% bootstrap interval (2,000 resamples).

**V3.** The stations used for this check were the five microtremor sites of Subedi et al. (2021), which measured the same ~1 s peak but come from a different study with different instruments and were not used to build the layer. Only four could be compared, because one site (AIT) lies outside the study area and so has no layer value. At each station, the layer’s value was compared with the station’s measured period.

## 2.8 Analyses added after pre-registration

Five analyses were added after pre-registration. Each was decided and logged before its numbers were computed, and none is used for H1–H3 or the checks.

(i) *Building-level check.* Because the 100 m cell averages reach only 71 m, the map cannot resolve individual towers. We therefore used the 24,469 OSM buildings from V2: each building’s period is Eq. (1) applied to its own height, with the same window, Eq. (6) (decided on 10 November). A limitation is that OSM covers only tagged buildings, skewed towards large central ones, and 94% of heights come from floor counts × 3.2 m. The results are therefore reported as counts only, and no single building is named.

(ii) *Deep-basin peak.* The buildings were also compared with the deep-basin peak, using the published range of 4.0–7.6 s (Pananont et al., 2026; Miranda et al., 2025) and a central value of 6.0 s. A 6 s cell map was not drawn, because no cell average comes close to the 253–395 m needed (Section 2.5).

(iii) *Shaking during an earthquake.* To represent strong shaking, every building’s period was multiplied by 1.30 (decided on 10 November). Yamanaka et al. (2025) found that most tower periods estimated from videos of the 28 March 2025 earthquake were longer than Eq. (1), with a regression through them about 30% above it; we used 1.30 as this typical value, not a maximum.

(iv) *Secondary V1 result.* The result for all 47 buildings that could be read separately in Fig. 5 of Poovarodom et al. (2026) (not only those ≥ 150 m; the 205 m chain and the ambiguous 142–150 m band were excluded) is reported as a secondary result. Neither paper lists its buildings, so it could not be confirmed that these buildings are separate from the 74 used to fit the formula. The verdict stays on the pre-decided ≥ 150 m set.

(v) *Site layer raised.* Because V3 found the layer lower than the station at all four stations, every site period was multiplied by k = 1.18, the mean station-to-layer ratio, and the main-map counts were repeated. This rule was set on 25 November 2026, before the analysis was run, and the result is not used for H1–H3.

Table 1 lists every change to the methods made after pre-registration, with its date and reason; the full list, including two notes, is PREREG-CHANGES.md in the repository.

## 2.9 Assumptions

- **A1.** We assumed buildings sway at their everyday period, Eq. (1). In reality, periods are about 30% longer during strong shaking (Section 2.8), and Poovarodom et al. (2026) report permanent lengthening of up to 40% after the earthquake. Everyday matches may therefore not be the matches during an earthquake, and towers move closer to the slow ~6 s ground period.
- **A2.** We assumed a cell’s average height stands for its buildings. In reality, averaging compresses heights towards the middle: V2 shows that the tallest cells read about one third of their OSM height, while low cells read too high (see Results). The map therefore misses towers; exposed cells mark clusters of mid-rise buildings, not single tall ones.
- **A3.** We assumed one storey is 3.2 m. In reality, storey heights vary. The effect is small, and we tested 3.0 and 3.5 m (Section 2.6).
- **A4.** We assumed the ground layer is correct between sites. In reality, the layer rests on 126 sites, only 19 of them inside the study area, each with one value, joined by straight-line interpolation. Subedi et al. (2021) measured higher values than the layer at all four check stations (see Results). If the true site periods are longer, the matching buildings are taller than our map suggests.
- **A5.** We assumed heights from 2018 describe Bangkok today, but towers built after 2018 are missing. Our map therefore probably has too few tall cells, so exposure is probably under-counted.
- **A6.** We assumed OSM heights are correct (building-level check). In reality, 94% come from floor counts × 3.2 m, and OSM favours large central buildings. The building-level counts therefore describe mapped buildings only, not all of Bangkok.
- **A7.** We assumed the ground behaves the same in strong shaking. In reality, the soft clay softens in strong shaking, so the site period also gets longer. Since both periods get longer, the effect on R can go either way.
- **A8.** We assumed the formula works outside its fitted range (7–142 m). In reality, 54% of built cells are below 7 m, which is harmless (Section 2.4), and V1 tested the formula on towers above 142 m (Section 2.7). For towers, the formula’s periods are probably too short: every V1 failure was a tower swaying more slowly than predicted (see Results).

## 2.10 Software, reproducibility and AI use

We used Python 3.11.17 with the packages NumPy, pandas, SciPy, Matplotlib, rasterio, GeoPandas, pyproj and Shapely. To check that the code works, four automated tests run the whole pipeline on made-up data with known answers; all of them pass. One script (`run_all.py`) runs every step in order. All code, the pre-registration (tag v0.1-prereg), the decision log and the table of changes are in a public GitHub repository (https://github.com/rydvanaliscratch/bangkok-resonance-exposure), archived on Zenodo (https://doi.org/10.5281/zenodo.24629061). The values read from Fig. 5 of Poovarodom et al. (2026) are kept private, because the paper is copyrighted and we promised the author not to share it; only our summary results are shared. All other inputs are openly or freely available: GHSL, OSM (under the ODbL licence), the HDX boundaries (CC BY-IGO) and the 2013 TSRI report.

The analysis and figure code was written with an AI coding assistant (Claude, Anthropic). To check it, the authors ran every script themselves, re-derived by hand all 13 equations used in the code (EQUATIONS.md) and ran the automated tests. The scripts that read the Fig. 5 dots and the 2013 site tables were also written with the AI assistant; the authors checked them by hand (Section 2.7: 20 dots; Section 2.5: 20 rows). The AI assistant also helped with finding sources, drafting options for decisions (the authors made every decision), reviewing the project, language editing and fact-checking of drafts the authors wrote first, joining the authors' facts into figure captions, and compiling the table of changes, the data availability statement and the reference list. One author (S.M.H.S.) also used Gemini (Google) for help installing the software environment, for the wording of one decision-log entry, and for wording help on Discussion Sections 4.3, 4.4 and 4.6; it was not used for the analysis. All decisions and interpretation were the authors’, the sections were drafted by the authors, and every AI edit was approved by them.

<!-- References (to be checked by Hamza): Pesaresi & Politis (2023) doi:10.2905/85005901-3A49-48DD-9D19-6261354F56FE; Ornthammarath et al. (2025a) J. Build. Eng. 100:111691 doi:10.1016/j.jobe.2024.111691; ASCE (2022) ASCE/SEI 7-22 Table 12.8-2; Ornthammarath et al. (2023) Geoenvironmental Disasters 10:28; Poovarodom, Chanpheng & Warnitchai (2013) TSRI RDG5330026; Subedi et al. (2021) Front. Built Environ. 7:651902; Pornsopin et al. (2024) Prog. Appl. Sci. Technol. 14(1):42-53; Poovarodom et al. (2026) J. Earthq. Eng. doi:10.1080/13632469.2026.2676969; OpenStreetMap contributors (2026) ODbL; Clopper & Pearson (1934); Efron (1979); Pananont et al. (2026) Seismol. Res. Lett. doi:10.1785/0220250388; Yamanaka, Wenzel, Tsuno, Matsuoka, Kishiki, Hirano, Kosaka, Maruyama, Shoji, Poovarodom, Likhitsuwan, Ornthammarath & Warnitchai (2025) Earthquake response of high-rise buildings due to long-period ground motions in the Bangkok Metropolitan Area during the 2025 Myanmar earthquake, TSER2025 extended abstract; Miranda, Stolte, Bhatta, Baird, Hogan, Bothara & Sim (2025) Preliminary reflections from the New Zealand Learning from Earthquakes delegation, TSER2025 extended abstract; Gangone et al. (2023) Bull. Earthq. Eng. 21:3273-3296 doi:10.1007/s10518-023-01644-8; Keçeli & Cevher (2018) J. Appl. Earthsci. 17(2):203-224 doi:10.30706/uybd.463982 -->
