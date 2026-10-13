"""Step 5: resonance index R = T_building / T_site, exposure fractions, district table.

Run:  python scripts/05_resonance_index.py
In:   data/derived/period_<PRIMARY_FORMULA>.tif, site_T*.tif, height_m.tif
      data/inputs/districts.geojson   (optional; property 'name' per district)
Out:  data/derived/R_index.tif, exposed_central.tif
      results/exposure_summary.json, results/exposure_by_district.csv
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import numpy as np
import pandas as pd

from resonance import config, exposure, grid

DISTRICT_NAME_FIELD = "name"


def district_raster():
    path = config.INPUTS / "districts.geojson"
    if not path.exists():
        return None, None
    import geopandas as gpd
    from rasterio.features import rasterize

    transform, width, height, crs = grid.analysis_grid()
    d = gpd.read_file(path).to_crs(crs).reset_index(drop=True)
    if DISTRICT_NAME_FIELD not in d.columns:
        sys.exit(f"districts.geojson needs a '{DISTRICT_NAME_FIELD}' property (see INPUTS.md)")
    ids = rasterize(((g, i + 1) for i, g in enumerate(d.geometry)), out_shape=(height, width),
                    transform=transform, fill=0, dtype="int32")
    return ids, list(d[DISTRICT_NAME_FIELD])


def main():
    f = config.PRIMARY_FORMULA
    Tb = grid.read(config.DERIVED / f"period_{f}.tif")
    Ts = grid.read(config.DERIVED / "site_T.tif")
    Ts_min = grid.read(config.DERIVED / "site_T_min.tif")
    Ts_max = grid.read(config.DERIVED / "site_T_max.tif")
    H = grid.read(config.DERIVED / "height_m.tif")

    R, valid, central, possible, robust = exposure.resonance(Tb, Ts, Ts_min, Ts_max)
    grid.write(config.DERIVED / "R_index.tif", R, f"R = T_building/T_site, formula {f}")
    grid.write(config.DERIVED / "exposed_central.tif", np.where(valid, central.astype(float), np.nan),
               "1 = in resonance window, 0 = not")

    summary = {"formula": f, "window": config.RESONANCE_WINDOW, **exposure.fractions(valid, central, possible, robust)}

    # Same fractions using only cells inside the height range the Thai formula was fitted on.
    # Low-rise cells (T ~ 0.1 s) can never resonate with a 1-6 s site and dilute the headline number.
    lo_h, hi_h = config.FORMULA_FIT_RANGE_M
    fit = (H >= lo_h) & (H <= hi_h)
    summary["within_fit_range"] = exposure.fractions(valid & fit, central & fit, possible & fit, robust & fit)

    # H2: share of exposed cells whose equivalent storey count is 15-40.
    N = H / config.STOREY_HEIGHT_M
    if central.any():
        summary["H2_share_of_exposed_cells_15_to_40_storeys"] = float(((N >= 15) & (N <= 40) & central).sum() / central.sum())
        summary["exposed_cells_height_m_percentiles_5_50_95"] = np.percentile(H[central], [5, 50, 95]).tolist()

    ids, names = district_raster()
    if ids is not None:
        rows = []
        for i, name in enumerate(names, start=1):
            m = ids == i
            nv = int((valid & m).sum())
            rows.append({
                "district": name,
                "built_cells_with_site_period": nv,
                "exposed_cells_central": int((central & m).sum()),
                "exposed_fraction_central": (central & m).sum() / nv if nv else np.nan,
                "exposed_fraction_robust": (robust & m).sum() / nv if nv else np.nan,
                "exposed_fraction_possible": (possible & m).sum() / nv if nv else np.nan,
            })
        table = pd.DataFrame(rows).sort_values("exposed_cells_central", ascending=False)
        table.to_csv(config.RESULTS / "exposure_by_district.csv", index=False, float_format="%.4f")
        summary["H1_districts"] = len(names)
        summary["H1_districts_holding_half_of_exposed_cells"] = exposure.districts_holding_half(table.exposed_cells_central)

    n_exp = int(central.sum())
    summary["hypothesis_status"] = ("tested" if n_exp >= config.MIN_EXPOSED_CELLS_FOR_TESTS else
                                    f"descriptive only: {n_exp} exposed cells < {config.MIN_EXPOSED_CELLS_FOR_TESTS} (pre-registered rule)")
    grid.save_json(config.RESULTS / "exposure_summary.json", summary)
    for k, v in summary.items():
        print(f"{k}: {v}")


if __name__ == "__main__":
    main()
