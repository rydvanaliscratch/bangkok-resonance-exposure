"""Step 6: how much does the answer depend on choices we made?

Varies: period formula x storey height (thai_N only) x resonance window.
Also H3: share of cells whose exposed/not-exposed status flips between the
Thai formula and each ASCE 7 formula.

Run:  python scripts/06_sensitivity.py
Out:  results/sensitivity.csv, results/sensitivity_H3.json, results/baseline_uniform_site.json
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import pandas as pd

from resonance import config, exposure, grid, periods


def main():
    H = grid.read(config.DERIVED / "height_m.tif")
    Ts = grid.read(config.DERIVED / "site_T.tif")
    Ts_min = grid.read(config.DERIVED / "site_T_min.tif")
    Ts_max = grid.read(config.DERIVED / "site_T_max.tif")

    rows = []
    for name, f in periods.FORMULAS.items():
        heights = config.SENSITIVITY_STOREY_HEIGHTS_M if name == "thai_N" else [None]
        for h in heights:
            Tb = f(H, h) if name == "thai_N" else f(H)
            for w in config.SENSITIVITY_WINDOWS:
                _, valid, c, p, r = exposure.resonance(Tb, Ts, Ts_min, Ts_max, w)
                rows.append({"formula": name, "storey_height_m": h, "window_lo": w[0], "window_hi": w[1],
                             **exposure.fractions(valid, c, p, r)})
    df = pd.DataFrame(rows)
    df.to_csv(config.RESULTS / "sensitivity.csv", index=False, float_format="%.4f")
    print(df[["formula", "storey_height_m", "window_lo", "window_hi", "exposed_fraction_central"]].to_string(index=False))

    # H3: status flips between the primary Thai formula and each ASCE formula, default window.
    _, valid, base, _, _ = exposure.resonance(periods.thai_H(H), Ts, Ts_min, Ts_max)
    h3 = {}
    for name in ("asce_other", "asce_mrf"):
        _, v2, alt, _, _ = exposure.resonance(periods.FORMULAS[name](H), Ts, Ts_min, Ts_max)
        both = valid & v2
        flips = both & (base != alt)
        # Pre-registered H3 denominator: cells exposed under EITHER formula (PREREGISTRATION.md).
        either = both & (base | alt)
        h3[name] = {"cells_compared": int(both.sum()),
                    "cells_exposed_under_either": int(either.sum()),
                    "cells_flipped": int(flips.sum()),
                    "share_flipped": float(flips.sum() / either.sum()) if either.any() else None,
                    "share_flipped_of_all_compared_cells": float(flips.sum() / both.sum()) if both.any() else None}
    grid.save_json(config.RESULTS / "sensitivity_H3.json", h3)
    print("H3:", h3)

    # Baseline (pre-registered 12 Oct 2026): one city-wide site period instead of the spatial layer.
    # Uniform value = median site period over built cells that have one. Default window, Thai formula.
    import numpy as np
    Tb = periods.thai_H(H)
    _, valid, spatial, _, _ = exposure.resonance(Tb, Ts, Ts_min, Ts_max)
    T_uni = float(np.nanmedian(Ts[valid]))
    Tu = np.where(np.isnan(Ts), np.nan, T_uni)
    _, valid_u, uniform, _, _ = exposure.resonance(Tb, Tu, Tu, Tu)
    either = valid & (spatial | uniform)
    base = {"uniform_site_period_s": T_uni,
            "spatial_layer": exposure.fractions(valid, spatial, spatial, spatial),
            "uniform_site_period": exposure.fractions(valid_u, uniform, uniform, uniform),
            "cells_exposed_under_either": int(either.sum()),
            "cells_differing": int((valid & (spatial != uniform)).sum()),
            "share_differing_of_exposed_either": float((valid & (spatial != uniform)).sum() / either.sum()) if either.any() else None}
    for k in ("spatial_layer", "uniform_site_period"):   # only the central count is meaningful here
        base[k] = {kk: vv for kk, vv in base[k].items() if kk in ("built_cells_with_site_period", "exposed_cells_central", "exposed_fraction_central")}
    grid.save_json(config.RESULTS / "baseline_uniform_site.json", base)
    print("Baseline (uniform site period):", base)


if __name__ == "__main__":
    main()
