"""Gate V3: does the site-period layer agree with independent HVSR stations?

Run:  python gates/v3_hvsr_check.py
In:   data/inputs/hvsr_stations.csv   (see INPUTS.md), data/derived/site_T.tif
Out:  results/gate_v3.csv, results/gate_v3.json

A station agrees if the layer's site period at its cell lies inside the station's published
range (T0_min_s..T0_max_s) or, if no range is given, within V3_TOLERANCE of T0_s.
If a station was ALSO used to build the site-period layer, it is not independent: mark it
used_in_layer = yes and it is reported but excluded from the verdict.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import numpy as np
import pandas as pd
from pyproj import Transformer

from resonance import config, grid


def main():
    config.ensure_dirs()
    df = pd.read_csv(config.INPUTS / "hvsr_stations.csv", comment="#")
    if df.empty:
        print("hvsr_stations.csv has no rows yet - nothing to check.")
        return
    Ts = grid.read(config.DERIVED / "site_T.tif")
    transform, width, height, crs = grid.analysis_grid()
    x, y = Transformer.from_crs("EPSG:4326", crs, always_xy=True).transform(df.lon.values, df.lat.values)
    col = np.floor((np.asarray(x) - transform.c) / transform.a).astype(int)
    row = np.floor((np.asarray(y) - transform.f) / transform.e).astype(int)
    inside = (col >= 0) & (col < width) & (row >= 0) & (row < height)
    df["layer_T_s"] = np.nan
    df.loc[inside, "layer_T_s"] = Ts[row[inside], col[inside]]

    lo = df["T0_min_s"] if "T0_min_s" in df else pd.Series(np.nan, index=df.index)
    hi = df["T0_max_s"] if "T0_max_s" in df else pd.Series(np.nan, index=df.index)
    has_range = lo.notna() & hi.notna()
    in_range = (df.layer_T_s >= lo) & (df.layer_T_s <= hi)
    in_tol = ((df.layer_T_s - df.T0_s).abs() / df.T0_s) <= config.V3_TOLERANCE
    df["agrees"] = np.where(has_range, in_range, in_tol)
    df.loc[df.layer_T_s.isna(), "agrees"] = False
    used = df.get("used_in_layer", pd.Series("no", index=df.index)).astype(str).str.lower().isin(["yes", "y", "true", "1"])
    df["independent"] = ~used

    ind = df[df.independent & df.layer_T_s.notna()]
    summary = {
        "stations": int(len(df)), "independent_with_layer_value": int(len(ind)),
        "independent_agreeing": int(ind.agrees.sum()),
        "verdict": ("PASS" if len(ind) and ind.agrees.all() else
                    "PARTIAL" if len(ind) and ind.agrees.any() else "FAIL" if len(ind) else "NO INDEPENDENT STATIONS"),
    }
    df.to_csv(config.RESULTS / "gate_v3.csv", index=False, float_format="%.3f")
    grid.save_json(config.RESULTS / "gate_v3.json", summary)
    print(df[["station", "T0_s", "layer_T_s", "agrees", "independent"]].to_string(index=False))
    print(summary)


if __name__ == "__main__":
    main()
