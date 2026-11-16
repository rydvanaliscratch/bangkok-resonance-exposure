# Every equation in the code

Standing rule: Claude writes the code, and **Rydvanali must be able to re-derive every equation below
without looking at this page.** Tick each one only when you can.

| # | Equation | Where in code | Source | Re-derived by Rydvanali |
|---|---|---|---|---|
| E1 | T = 0.019 H | `periods.thai_H` | Ornthammarath et al. (2025), eq. 17, fit to 74 measured Bangkok RC buildings, H = 7–142 m (called "Yodsudjai et al. 2025" in PREREGISTRATION.md; see DECISIONS.md 2026-10-27) | ☑ re-derived 15 Nov 2026 |
| E2 | T = 0.069 N, with N = H / h_storey | `periods.thai_N`, `thai_N_from_H` | same paper, eq. 16, storey form | ☑ re-derived 15 Nov 2026 |
| E3 | T = 0.0488 H^0.75 | `periods.asce_other` | ASCE 7 approximate period, "all other structural systems", SI (C_t = 0.02 in ft units) | ☑ re-derived 15 Nov 2026 |
| E4 | T = 0.0466 H^0.9 | `periods.asce_mrf` | ASCE 7, concrete moment-resisting frame, SI (C_t = 0.016 in ft units) | ☑ re-derived 15 Nov 2026 |
| E5 | R = T_building / T_site | `exposure.resonance` | definition | ☑ re-derived 15 Nov 2026 |
| E6 | in resonance ⇔ 0.80 ≤ R ≤ 1.25 | `exposure.resonance` | window choice, varied in step 6 | ☑ re-derived 15 Nov 2026 |
| E7 | T_site = 4 H_soil / V_s | `periods.site_period_from_depth` | quarter-wavelength resonance of a uniform soil layer on rigid base (fallback only) | ☑ re-derived 15 Nov 2026 |
| E8 | T = 1 / f | done by hand when entering data | definition of period | ☑ re-derived 15 Nov 2026 |
| E9 | relative error = (T_pred − T_meas) / T_meas | `gates/v1_formula_check.py` | definition | ☑ re-derived 16 Nov 2026 |
| E10 | Pearson r, Spearman ρ, mean bias | `gates/v2_osm_heights.py` | standard statistics | ☑ re-derived 16 Nov 2026 |
| E11 | 95% interval for a fraction k/n (Clopper–Pearson): lower = Beta⁻¹(0.025; k, n−k+1), upper = Beta⁻¹(0.975; k+1, n−k) | `gates/v1_formula_check.clopper_pearson` | Clopper & Pearson (1934). Check: 7 of 10 → 0.348–0.933 | ☑ re-derived 16 Nov 2026 |
| E12 | Bootstrap interval: resample the cells with replacement 2,000 times, recompute the statistic, take the 2.5th and 97.5th percentiles | `gates/v2_osm_heights.bootstrap` | Efron (1979), percentile bootstrap | ☑ re-derived 16 Nov 2026 |
| E13 | Baseline: T_site = median of the site-period layer over built cells, the same everywhere; then E5–E6 | `scripts/06_sensitivity.py` | pre-registered comparison, 12 Oct 2026 | ☑ re-derived 15 Nov 2026 |

## Things to be able to explain, not just recite

- **Why E1 is linear in height.** For a uniform cantilever in shear, T ∝ H. For bending, T ∝ H². Real
  RC buildings fall in between. The Thai fit found linear good enough over 7–142 m. Know why the ASCE forms use
  an exponent < 1 instead.
- **Why E7 has a 4.** A soil layer on bedrock resonates when its thickness is a quarter wavelength of the
  shear wave: H = λ/4, and λ = V_s T, so T = 4H/V_s.
- **Why 0.8–1.25 is symmetric.** 0.8 = 1/1.25: the window is symmetric in log R, i.e. "within a factor of 1.25
  either way". Every window in the sensitivity analysis is built the same way.
- **Why "possible" and "robust" exposure bracket the central value.** The site period has a range
  [T_min, T_max], so R has a range [T_b/T_max, T_b/T_min]. Robust = the whole range is inside the window;
  possible = any part of it is.
- **What the grid does to a tower.** GHSL gives the average height of built surface in a 100 m cell. A 200 m tower
  next to low-rise buildings becomes a cell of maybe 40 m. So the map underestimates the tallest buildings. Gate V2
  measures how much, and the paper states it.

- **What a 95% interval means here.** If 7 of 10 towers pass, the true pass rate for towers like these could
  plausibly be anywhere from about 35% to 93%. The interval shows how much the result is worth; it never changes
  the pass mark.
- **Why bootstrapping works.** The cells you have are your best picture of all cells. Re-drawing from them many times
  shows how much a statistic would wobble with a different sample.

## Check C_t conversions yourself

ASCE 7 gives C_t in feet units. To convert to metres: T = C_t,ft · (H/0.3048)^x = (C_t,ft · 0.3048^(−x)) · H^x.
- 0.02 × 0.3048^(−0.75) = 0.0488
- 0.016 × 0.3048^(−0.9) = 0.0466

Confirm both numbers against ASCE 7 Table 12.8-2 before the paper goes out and note the edition in DECISIONS.md.
