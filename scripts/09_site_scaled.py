"""Step 9 (ADDED AFTER PRE-REGISTRATION; DECISIONS 2026-11-25): main map repeated with the site layer raised.

V3 found the site-period layer lower than the independent station at all four stations. Here every site period
is multiplied by k = mean(station / layer) over those four stations (fixed before running), and the main-map
counts are repeated with Eq. (1) and the pre-registered window. Not used for the H1-H3 verdicts.

Run:  python scripts/09_site_scaled.py
In:   results/gate_v3.csv, data/derived/period_<PRIMARY_FORMULA>.tif, site_T*.tif, height_m.tif,
      data/inputs/districts.geojson
Out:  results/site_scaled_sensitivity.json
"""
import importlib.util
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import numpy as np
import pandas as pd

from resonance import config, exposure, grid

_spec = importlib.util.spec_from_file_location("step5", Path(__file__).with_name("05_resonance_index.py"))
step5 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(step5)


def main():
    v3 = pd.read_csv(config.RESULTS / "gate_v3.csv")
    v3 = v3[v3.layer_T_s.notna()]
    ratios = (v3.T0_s / v3.layer_T_s)
    k = float(ratios.mean())

    f = config.PRIMARY_FORMULA
    Tb = grid.read(config.DERIVED / f"period_{f}.tif")
    Ts = grid.read(config.DERIVED / "site_T.tif")
    H = grid.read(config.DERIVED / "height_m.tif")

    _, valid, base, _, _ = exposure.resonance(Tb, Ts, Ts, Ts)
    _, _, scaled, _, _ = exposure.resonance(Tb, Ts * k, Ts * k, Ts * k)

    N = H / config.STOREY_HEIGHT_M
    out = {
        "label": "ADDED AFTER PRE-REGISTRATION (DECISIONS 2026-11-25); not used for H1-H3",
        "stations": dict(zip(v3.station, [round(float(r), 4) for r in ratios])),
        "k_mean_station_over_layer": k,
        "built_cells": int(valid.sum()),
        "exposed_main": int(base.sum()),
        "exposed_scaled": int(scaled.sum()),
        "exposed_fraction_scaled": float(scaled.sum() / valid.sum()),
        "height_m_percentiles_5_50_95_scaled": np.percentile(H[scaled], [5, 50, 95]).tolist() if scaled.any() else None,
        "H2_share_15_to_40_storeys_scaled": float(((N >= 15) & (N <= 40) & scaled).sum() / scaled.sum()) if scaled.any() else None,
        "exposed_in_both": int((base & scaled).sum()),
        "exposed_in_either": int((base | scaled).sum()),
    }
    ids, names = step5.district_raster()
    if ids is not None:
        counts = pd.Series({n: int((scaled & (ids == i)).sum()) for i, n in enumerate(names, start=1)}).sort_values(ascending=False)
        out["exposed_inside_bangkok_scaled"] = int(counts.sum())
        out["districts_holding_half_scaled"] = exposure.districts_holding_half(counts.values)
        out["districts_with_none_scaled"] = int((counts == 0).sum())
        out["top_districts_scaled"] = {k_: int(v) for k_, v in counts.head(6).items()}
    grid.save_json(config.RESULTS / "site_scaled_sensitivity.json", out)
    for key, v in out.items():
        print(f"{key}: {v}")


if __name__ == "__main__":
    main()
