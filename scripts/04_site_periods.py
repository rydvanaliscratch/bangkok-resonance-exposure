"""Step 4: build the site-period layer on the analysis grid.

Run:  python scripts/04_site_periods.py

Uses the FIRST of these input files that exists in data/inputs/ (see INPUTS.md):
  A. site_periods_points.csv   point values of site period (digitised or supplied by authors)
  B. site_period_zones.geojson  zones with a period range each
  C. basin_depth_points.csv    fallback: T = 4H/Vs from basin depth

Out:  data/derived/site_T.tif, site_T_min.tif, site_T_max.tif
      results/site_periods_summary.json
Cells outside the area the input covers are left empty (NaN). Nothing is extrapolated.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import numpy as np
import pandas as pd
from scipy.interpolate import griddata

from resonance import config, grid, periods


def _interp(lon, lat, values, glon, glat):
    """Linear interpolation inside the convex hull of the points; NaN outside."""
    return griddata(np.column_stack([lon, lat]), values, (glon, glat), method="linear")


def from_points(path, glon, glat):
    df = pd.read_csv(path, comment="#")
    need = {"lon", "lat", "T_site_s"}
    if not need.issubset(df.columns):
        sys.exit(f"{path.name} must have columns {sorted(need)} (see INPUTS.md)")
    df = df.dropna(subset=["lon", "lat", "T_site_s"])
    tmin = df["T_min_s"].fillna(df["T_site_s"]) if "T_min_s" in df else df["T_site_s"]
    tmax = df["T_max_s"].fillna(df["T_site_s"]) if "T_max_s" in df else df["T_site_s"]
    T = _interp(df.lon, df.lat, df.T_site_s, glon, glat)
    return T, _interp(df.lon, df.lat, tmin, glon, glat), _interp(df.lon, df.lat, tmax, glon, glat), len(df)


def from_zones(path):
    import geopandas as gpd
    from rasterio.features import rasterize

    transform, width, height, crs = grid.analysis_grid()
    z = gpd.read_file(path).to_crs(crs)
    if not {"T_min_s", "T_max_s"}.issubset(z.columns):
        sys.exit(f"{path.name} must have properties T_min_s and T_max_s (see INPUTS.md)")
    if "T_site_s" not in z.columns:
        z["T_site_s"] = (z.T_min_s + z.T_max_s) / 2.0   # midpoint; the range is carried separately

    def burn(col):
        return rasterize(((g, v) for g, v in zip(z.geometry, z[col])),
                         out_shape=(height, width), transform=transform,
                         fill=np.nan, dtype="float64")

    return burn("T_site_s"), burn("T_min_s"), burn("T_max_s"), len(z)


def from_depth(path, glon, glat):
    df = pd.read_csv(path, comment="#")
    if "vs_mps" not in df.columns or df.vs_mps.isna().any():
        if config.DEFAULT_VS_MPS is None:
            sys.exit("Depth fallback needs vs_mps per point or config.DEFAULT_VS_MPS set from a cited source.")
        df["vs_mps"] = df.get("vs_mps", pd.Series(np.nan, index=df.index)).fillna(config.DEFAULT_VS_MPS)
    df["T_site_s"] = periods.site_period_from_depth(df.depth_m, df.vs_mps)
    T = _interp(df.lon, df.lat, df.T_site_s, glon, glat)
    return T, T.copy(), T.copy(), len(df)


def main():
    config.ensure_dirs()
    glon, glat = grid.cell_centres_lonlat()
    a = config.INPUTS / "site_periods_points.csv"
    b = config.INPUTS / "site_period_zones.geojson"
    c = config.INPUTS / "basin_depth_points.csv"
    if a.exists():
        method, (T, Tmin, Tmax, n) = "points", from_points(a, glon, glat)
    elif b.exists():
        method, (T, Tmin, Tmax, n) = "zones", from_zones(b)
    elif c.exists():
        method, (T, Tmin, Tmax, n) = "depth_4H_over_Vs", from_depth(c, glon, glat)
    else:
        sys.exit("No site-period input in data/inputs/. See INPUTS.md.")

    grid.write(config.DERIVED / "site_T.tif", T, "Site period, central, s")
    grid.write(config.DERIVED / "site_T_min.tif", Tmin, "Site period, lower bound, s")
    grid.write(config.DERIVED / "site_T_max.tif", Tmax, "Site period, upper bound, s")
    covered = ~np.isnan(T)
    summary = {
        "method": method, "input_features": n,
        "cells_covered": int(covered.sum()), "cells_total": int(T.size),
        "site_T_min_median_max_s": [float(np.nanmin(T)), float(np.nanmedian(T)), float(np.nanmax(T))] if covered.any() else None,
    }
    grid.save_json(config.RESULTS / "site_periods_summary.json", summary)
    print(summary)


if __name__ == "__main__":
    main()
