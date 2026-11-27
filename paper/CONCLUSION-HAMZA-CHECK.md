# 4.7 Conclusion: Claude's check of Hamza's draft (27 Nov 2026). APPROVED 27 Nov (all 24 changes; Rydvanali, with Hamza's agreement relayed). Text moved into paper/DISCUSSION-DRAFT.md 4.7.

Rule (17 Nov): grammar and wrong/missing facts only; no new arguments. G = grammar/wording, F = fact, M = missing fact, O = optional.
Every number checked against results/exposure_summary.json, paper/RESULTS-DRAFT.md and the abstract (FRONT-MATTER-AND-CAPTIONS.md).

## Numbers check (all equal the Abstract)
| Number in draft | Source | OK? |
|---|---|---|
| 8 towers >= 150 m; 4 or 5 within ±25%; pass mark 6 | Results 3.1; gate_v1.json | yes |
| every failure slower than predicted | Results 3.1 (−30% to −36%) | yes |
| 999 of 314,806 (0.32%) | Results 3.4; exposure_summary.json | yes |
| half in 4 districts | Results 3.4: half of the **886 inside Bangkok** (479); 5 districts if counted against all 999 | yes, but must say "inside Bangkok" (change 13) |
| 29–45 m | exposure_summary.json: 5th–95th percentiles 28.8, 34.8, 44.9 m (cell averages) | yes ("most" = 90%) |
| 0.7% in 15–40 storeys | Results 3.4: 7 of the 999 **exposed** cells | yes, needs "of them" (change 15) |
| 449 to 1,879 across windows | Results 3.5 | yes |
| 43% | Results 3.4: 761 of the 1,759 cells exposed under **at least one** formula | yes, needs "of the cells exposed under either formula" (change 16) |
| 16 and 104 of 119 towers >= 40 storeys; ×1.30 | Results 3.6; osm_building_level.json | yes |

## Changes
| # | Sentence | Hamza's words | Proposed | Type | Why |
|---|---|---|---|---|---|
| 1 | 1 | "study basically used" | "study used" | G | informal |
| 2 | 1 | "open source data" | "open data" | F | "open source" means software whose code is public; our inputs are open data (Abstract: "open data") |
| 3 | 1 | "investigate and analyse" | "investigate" | G/O | same meaning twice |
| 4 | 1 | "periods overlap" | "periods match" | F | our test is a ratio window (0.80–1.25) called "match"; "overlap of frequency ranges" is a different method (Gangone et al., 2023) |
| 5 | 2 | "measuring 150 m or taller" | "of 150 m or more" | G/O | same wording as the Abstract |
| 6 | 2 | "produced only four or five matches within the ±25% range" | "placed only four or five within ±25% of their measured periods" | F | "match" means resonance elsewhere in the paper; "±25% of what" was missing |
| 7 | 2 | "target of six" | "pass mark of six" | G | the paper's defined term |
| 8 | 3 | "with every mismatch showing that the buildings swayed" | "and every failure was a tower that swayed" | F | "mismatch" again sounds like resonance; each failure is one tower (Results 3.1) |
| 9 | 4 | "Under our pre-defined rule, this meant that the resulting map had to be" | "Under our pre-registered rule, the resulting map is therefore" | F + G | the rule was sealed in the pre-registration (13 Oct); "this meant that" repeats sentence 3 |
| 10 | 5 | "It should therefore be treated" | "It should be treated" | G | "therefore" now in sentence 4 |
| 11 | 5 | "an indication of possible exposure rather than an accurate count of affected buildings" | "a pattern of possible exposure rather than a precise count" | F | the map counts 100 m cells, not buildings; "affected" suggests damage |
| 12 | 5 | (missing) | add ", and it describes exposure, not risk" | M | required watch-out; in the Abstract |
| 13 | 7 | "Around half of these were located across the four central districts of Bangkok" | "Around half of those inside Bangkok lay in 4 of its 50 districts, all central" | F | half of the 886 inside Bangkok, not of all 999 (that needs 5 districts); Bangkok has more than four central districts |
| 14 | 7 | "most exposed cells representing buildings around 29–45 m tall" | "most exposed cells had average heights of about 29–45 m" | F | these are 100 m cell averages, not single buildings |
| 15 | 8 | "Only 0.7% fell" | "Only 0.7% of them fell" | F | 0.7% of the exposed cells (7 of 999), not of all cells |
| 16 | 10 | "43% of cells changed their exposure status when the ASCE 7 formula" | "43% of the cells exposed under either formula changed status when an ASCE 7 formula" | F | 43% = 761 of 1,759; "43% of cells" would mean ~135,000 cells. Two ASCE 7 formulas exist; this is "all other structural systems" |
| 17 | 11 | "under everyday sway assumptions" | "in everyday sway" | G | shorter; same as Abstract |
| 18 | 12 | "extended by 30%" | "made 30% longer, to represent strong shaking" | M/O | says what the 30% stands for (Methods 2.8) |
| 19 | 13 | "reports following the 2025 earthquake that hit" | "reports from the 2025 earthquake" | G | "that hit" is unfinished |
| 20 | 13 | "be treat as direct certain confirmation" | "be treated as confirmation" | G | "treat" → "treated"; "direct certain" double |
| 21 | 13 | "of building damage or resonance" | "of resonance" | F | we never studied damage, and the 2025 reports we compare with (Section 4.3) are recorded ground motions and measured periods; "damage" next to "resonance" invites a link to building collapse, which the paper must never suggest |
| 22 | 14 | "the study in itself highlights the limitations" | "the study highlights the limits" | G | filler |
| 23 | 14 | "open-source building data" | "open building data" | F | as change 2 |
| 24 | 15 | "natural periods from individual towers, reliable single building height data, and additional ground monitoring stations" | "natural periods of individual towers, reliable single-building heights and more site-period measurement stations" | F + G | we need one-off site-period measurements (like the V3 stations), not continuous earthquake monitoring; hyphen |

## Not fixes (authors' choice)
- Length: about 330 words in 4 paragraphs; the guide suggested 150–200 words in one paragraph. Fine to keep; shorter is easier to match with the Abstract.
- No new facts or citations; no "first"; no "at risk"; no collapse link (after change 21). Exploratory label present ("exploratory").

## Corrected text (all changes applied, including optional ones)

This pre-registered desk study used open data to investigate how accurately standard height-to-period formulas can predict the natural periods of Bangkok's tall buildings, and to identify areas where building and ground periods match. When tested against eight towers of 150 m or more, the formula T = 0.019H placed only four or five within ±25% of their measured periods, falling short of our pre-registered pass mark of six. This meant that the V1 check failed, and every failure was a tower that swayed more slowly than the formula predicted. Under our pre-registered rule, the resulting map is therefore labelled unreliable. It should be treated as a pattern of possible exposure rather than a precise count, and it describes exposure, not risk.

Out of the 314,806 built cells analysed, 999 (0.32%) were classified as exposed. Around half of those inside Bangkok lay in 4 of its 50 districts, all central, and most exposed cells had average heights of about 29–45 m. Only 0.7% of them fell within the 15–40-storey category. However, the results changed considerably depending on the assumptions used, with the number of exposed cells ranging from 449 to 1,879 across different matching windows. Furthermore, 43% of the cells exposed under either formula changed status when an ASCE 7 formula was used instead.

Moreover, a separate exploratory analysis of the 119 OpenStreetMap buildings of 40 storeys or more found that 16 matched the slow basin period in everyday sway. This number increased to 104 when building periods were made 30% longer, to represent strong shaking. While these findings are consistent with reports from the 2025 earthquake, they should not be treated as confirmation of resonance.

Overall, the study highlights the limits of relying on standard formulas and open building data alone. More measured natural periods of individual towers, reliable single-building heights and more site-period measurement stations across Bangkok would help produce a more accurate understanding of the city's potential exposure.
