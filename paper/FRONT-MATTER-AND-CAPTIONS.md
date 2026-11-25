# Title, abstract, keywords and figure captions: corrected, WAITING FOR APPROVAL (25 Nov 2026)

The authors' text (Rydvanali, 25 Nov), with Claude's grammar and fact fixes. **Captions are an exception:** Rydvanali wrote only the facts
column, so Claude joined those facts to the description of what each figure draws (read from scripts/07_figures.py and the figures
themselves). The authors must read and approve or rewrite every caption, and the AI statement must say Claude drafted caption wording
from the authors' facts.

## Title
Rydvanali's option 2, joined into one line (it was two sentences):

> **Testing standard height-to-period formulas against measured tall buildings in Bangkok, and mapping where building and site periods match**

Optional ending (authors' choice): "…match: a pre-registered study".

## Abstract (one paragraph; every number checked against Results)

On 28 March 2025, a magnitude 7.7 earthquake about 1,000 km away shook Bangkok's tall buildings. The city sits on a deep, soft basin that amplifies slow shaking, and resonance occurs when building and ground periods match. We asked how well standard height-to-period formulas reproduce the measured periods of Bangkok's towers, and where building and site periods match. This was a pre-registered desk study using open data: satellite heights for 100 m cells (GHSL), the formula T = 0.019H, a site-period layer from 126 microtremor sites, a match window of 0.80–1.25, and three checks (V1–V3) with pass marks set in advance. In V1, 4 or 5 of the 8 towers of 150 m or more were within ±25%, against a pass mark of 6; V1 therefore failed, every failure being a tower that swayed more slowly than predicted, and the map is labelled unreliable. In V2, satellite heights were only moderately related to OpenStreetMap heights (r = 0.41) and read tall cells far too low. In V3, the site-period layer agreed with three of four independent stations, but the criterion required every station, and the layer was lower at all four. Of 314,806 built cells, 999 (0.32%) were exposed. Half of those inside Bangkok lay in 4 of its 50 districts (H1 supported); only 0.7% were 15–40 storeys (H2 not supported); and 43% changed status under an ASCE 7 formula (H3 supported). In a building-level check added after pre-registration, 16 of the 119 OpenStreetMap buildings over 40 storeys matched the slow basin period (4.0–7.6 s) in everyday sway, and 104 did when periods were made 30% longer. Because the count depends strongly on choices (449 to 1,879 cells across windows), the map shows a pattern rather than a precise count, and it describes exposure, not risk. All code and data are openly available.

**Changes:**
1. "We then asked" → "We asked" (nothing comes before it to follow).
2. "So the map is labelled unreliable." → joined into the V1 sentence with "and".
3. "The V1/V2/V3 check found that…" → "In V1/V2/V3, …" (shorter).
4. "The map showed 999 of 314,806…" → "Of 314,806 built cells, 999 (0.32%) were exposed."
5. "43% changed…" and "16 of the 119…" started sentences with numerals, so they were rejoined.
6. "This was added after pre-registration." moved to the front of its sentence, so the reader knows before reading the numbers.
7. "Code and data are open" → "All code and data are openly available" (true at release, when the repo goes public).

## Keywords (13)
Bangkok; site resonance; fundamental period; site period; microtremor (HVSR); building height; GHSL; OpenStreetMap; long-period ground motion; soft-soil basin; period formula; exposure mapping; pre-registration

Change: **added "Bangkok"**. It's the word most people will search for.

## Figure captions (drafted by Claude from the authors' facts; authors to approve)

**Figure 1.** Distribution of periods across the 100 m cells of the study area (share of cells; logarithmic period axis). Solid lines: estimated building periods from Eq. (1), T = 0.019H (blue), and from the ASCE 7 formula for all other structural systems, Eq. (3) (orange), using 2018 GHSL cell heights. Dashed line: site period of built cells. Grey bands: period ranges amplified in Bangkok on 28 March 2025, 1–3 s and 5–7 s (Ornthammarath et al., 2025b).

**Figure 2.** Estimated building period, T = 0.019H, for each 100 m cell (logarithmic colour scale, s). Heights: GHSL ANBH, release R2023A, year 2018, averaged over each cell. Coordinates: UTM zone 47N (km).

**Figure 3.** Site-period layer for the ~1 s peak (s), interpolated linearly between microtremor sites. Black dots: sites used to build the layer (126 sites from Poovarodom et al., 2013; only 19 lie inside the mapped area). White triangles: the four independent V3 stations inside the area (Subedi et al., 2021). Thin lines: Bangkok's 50 district boundaries.

**Figure 4.** Exposed cells (red; 0.80 ≤ R ≤ 1.25; 999 cells) and built cells that are not exposed (grey), using T = 0.019H and 100 m cells: (a) the whole study area, where the dashed box marks (b) a 20 km × 20 km zoom on central Bangkok. Lines: district boundaries. The map is labelled unreliable because the formula test V1 failed (Section 4.1).

**Figure 5.** (a) V1: error of T = 0.019H (%) for the 8 buildings of 150 m or more, ordered by height; circles are within ±25% (grey band), crosses outside. The dotted line joins the two possible values for the 205 m chain, which depend on how its markers are paired. 4–5 of the 8 were within ±25%, against a pass mark of 6. Measured periods digitised from Fig. 5 of Poovarodom et al. (2026); buildings are not named. (b) V2: GHSL height against mean OpenStreetMap height for the 1,540 cells with at least three OSM buildings; the line marks equal heights.

**Figure 6.** Share of built cells exposed (%) for five resonance windows and four period formulas: Eq. (1), T = 0.019H; Eq. (2), T = 0.069N with 3.2 m storeys; Eq. (3), ASCE 7 all other structural systems; and Eq. (4), ASCE 7 concrete moment-resisting frames. Dotted line: the pre-registered window, 0.80–1.25. The one-site-period baseline is not shown (Section 3.5).

**Figure 7.** Exposed cells in the 15 Bangkok districts with the most exposed cells (bars, left axis) and their cumulative share of the 886 exposed cells inside Bangkok (line, right axis; dotted line at 50%). Red: the four districts that together hold half. Twenty-five of the 50 districts have no exposed cell.
