# Pre-registration

**Commit this file, then tag the commit `v0.1-prereg`, BEFORE opening any real data file.**
The tag's timestamp is the evidence that these were fixed before the results existed.
After the tag, this file is never edited. Changes go in DECISIONS.md with the reason.

Status: ☑ FROZEN by Rydvanali Yessimkhan (lead author), confirmed by Syed Muhammad Hamza Sohaib (co-author).
The freeze date is the date of the git tag `v0.1-prereg`; the decisions behind it are dated in DECISIONS.md.
No real data file had been opened when this was frozen (`data/raw/`, `data/derived/` and `results/` empty).

## Question

What fraction of Bangkok's built stock has an estimated fundamental period within a factor of 1.25 of
its local site period, and how is that fraction distributed across the city's districts?

## Hypotheses

- **H1 (concentration).** Exposed cells are concentrated: half of all exposed cells lie in fewer than
  **10 of Bangkok's 50 districts**. Metric: `H1_districts_holding_half_of_exposed_cells` in
  `results/exposure_summary.json`. Supported if the value is < 10.
- **H2 (height band).** At least **60%** of exposed cells have an equivalent storey count between 15 and 40,
  where the equivalent storey count is **the cell's average net building height (GHSL ANBH) divided by 3.2 m**.
  It describes the cell, not any single building. Metric: `H2_share_of_exposed_cells_15_to_40_storeys`.
  Supported if the value is ≥ 0.60.
- **H3 (formula matters).** Replacing the Thai formula with ASCE 7 "all other structural systems"
  (T = 0.0488 H^0.75) flips the exposed/not-exposed status of at least **10%** of the cells that are exposed under
  either formula. Metric: `asce_other.share_flipped` in `results/sensitivity_H3.json`. Supported if ≥ 0.10.
  The concrete moment-frame form is reported alongside but is not the test.

Each hypothesis is reported as **Supported** or **Not supported** against its threshold. Thresholds are not moved.

**Minimum-count rule.** If fewer than **100** cells are exposed city-wide (central estimate, primary formula,
default window), H1–H3 are reported as **descriptive only, not tested**, because a test on so few cells is not
meaningful. Recorded as `hypothesis_status` in `results/exposure_summary.json`.

## Fixed analysis choices (values mirrored in `src/resonance/config.py`)

| Choice | Value |
|---|---|
| Height data | GHSL GHS-BUILT-H R2023A, ANBH, epoch 2018, 100 m |
| Primary period formula | T = 0.019 H (Yodsudjai et al. 2025) |
| Comparison formulas | T = 0.069 N; ASCE 7 other systems; ASCE 7 concrete MRF |
| Storey height | 3.2 m (varied 3.0 / 3.2 / 3.5) |
| Resonance window | 0.80 ≤ R ≤ 1.25 (varied from 0.90–1.11 to 0.70–1.43) |
| Unbuilt cell | GHSL height < 0.5 m |
| Study area | Bangkok Metropolis, 50 districts |

## Gates

| Gate | Pass criterion | If it fails |
|---|---|---|
| **V1 (kill)** | ≥ 2/3 of measured buildings predicted within ±25% by T = 0.019H | Paper becomes "how well standard period formulas reproduce measured Bangkok building periods". The map is still drawn but labelled unreliable. |
| V2 | ≥ 30 cells with ≥ 3 OSM-tagged buildings; r, ρ and bias reported | If too few cells, restrict claims to districts with coverage and say so |
| V3 | Every independent HVSR station inside its published range (or ±25% of T0) | Report which stations disagree; do not adjust the layer to fit them |

V1 is never tested against the Yodsudjai et al. (2025) buildings, because the formula was fitted to them.

**V1 data and measurement condition (added 13 Oct 2026, before any measured period was seen).**
- Source: the measured Bangkok buildings in Poovarodom et al. (2026), *J. Earthquake Eng.*, doi:10.1080/13632469.2026.2676969.
- **Pass/fail uses periods measured under ambient conditions before the 28 March 2025 earthquake** (column
  `condition = ambient`). The formula describes a building's normal, small-amplitude period.
- Periods measured during or after the earthquake (`condition = during` / `after`) are reported alongside,
  never in the verdict. The paper reports elongation of up to 40% in strong shaking; that is discussed, not tested.
- Fallback, only if the 2026 paper cannot be obtained by Fri 16 Oct 2026: the 50 Bangkok buildings of Poovarodom
  et al. (2004, 13th WCEE, Paper 1264), digitised from their figures, used **only if** they were not part of the
  Yodsudjai et al. (2025) fitting set. If that cannot be confirmed, V1 is reported as "not possible with the
  available data" and the map is labelled untested.

## Additional reporting (decided 12 Oct 2026; none of it changes a pass mark)

1. **Baseline comparison.** Exposure is also computed with one city-wide site period (the median of the
   site-period layer over built cells) instead of the spatial layer. Reported: exposed cells under each, and the
   share of cells exposed under either that differ. File: `results/baseline_uniform_site.json`.
2. **V1 uncertainty.** The pass fraction is reported with its exact 95% (Clopper–Pearson) interval.
3. **V2 uncertainty.** r, ρ, mean bias and median ratio are reported with 95% percentile-bootstrap intervals
   (2,000 resamples of cells, fixed seed 20261012).

## Not claimed, whatever the result

Not a risk assessment (no fragility, no ground-motion levels, no casualties). Nothing about any individual building.
The 2025 damage comparison is qualitative. The site-period layer is published work, credited, not ours.
Novelty is claimed only after the literature check (Scholar EN/TH, NCCE archive, Chula/KMUTT/AIT repositories).
