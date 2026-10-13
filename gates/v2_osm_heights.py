"""Gate V2: how does GHSL cell height compare with OpenStreetMap building heights?

Run:  python gates/v2_osm_heights.py            (uses data/inputs/osm_buildings.geojson)
      python gates/v2_osm_heights.py --fetch    (downloads it from Overpass first; needs internet)

Getting the file by hand instead: go to https://overpass-turbo.eu, paste the query printed by
  python gates/v2_osm_heights.py --print-query
press Run, then Export -> GeoJSON, save as data/inputs/osm_buildings.geojson.

OSM data are (c) OpenStreetMap contributors, ODbL. Anything derived from them stays ODbL.

Out: results/gate_v2_cells.csv, results/gate_v2.json
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import numpy as np
import pandas as pd

from resonance import config, grid


def overpass_query():
    w, s, e, n = config.BBOX_LONLAT
    return (f'[out:json][timeout:300];\n'
            f'(way["building"]["height"]({s},{w},{n},{e});\n'
            f' way["building"]["building:levels"]({s},{w},{n},{e}););\n'
            f'out geom;')


def fetch(dest):
    import json
    import requests

    r = requests.post("https://overpass-api.de/api/interpreter", data={"data": overpass_query()}, timeout=600)
    r.raise_for_status()
    feats = []
    for el in r.json()["elements"]:
        if el.get("type") != "way" or "geometry" not in el:
            continue
        coords = [[p["lon"], p["lat"]] for p in el["geometry"]]
        if coords[0] != coords[-1]:
            coords.append(coords[0])
        if len(coords) < 4:
            continue
        feats.append({"type": "Feature", "properties": {"id": el["id"], **el.get("tags", {})},
                      "geometry": {"type": "Polygon", "coordinates": [coords]}})
    dest.write_text(json.dumps({"type": "FeatureCollection", "features": feats}))
    print(f"Saved {len(feats)} buildings to {dest}")


def parse_height(v):
    """'45', '45 m', '45.5m' -> 45.0 ; '150 ft' / "150'" -> metres ; anything else -> NaN."""
    if v is None or (isinstance(v, float) and np.isnan(v)):
        return np.nan
    s = str(v).strip().lower().replace(",", ".")
    m = re.match(r"^([0-9]*\.?[0-9]+)\s*(m|metres|meters|ft|feet|')?$", s)
    if not m:
        return np.nan
    x = float(m.group(1))
    return x * 0.3048 if m.group(2) in ("ft", "feet", "'") else x


def parse_levels(v):
    try:
        x = float(str(v).strip().split(";")[0])
        return x if 0 < x < 200 else np.nan
    except (TypeError, ValueError):
        return np.nan


def bootstrap(cells):
    """Percentile bootstrap over cells for r, rho, mean bias and median ratio (E12 in EQUATIONS.md)."""
    rng = np.random.default_rng(config.BOOTSTRAP_SEED)
    g, o = cells.ghsl_height_m.to_numpy(), cells.osm_mean_height_m.to_numpy()
    n = len(g)
    stats = {"pearson_r": [], "spearman_rho": [], "mean_bias_ghsl_minus_osm_m": [], "median_ratio_ghsl_over_osm": []}
    for _ in range(config.BOOTSTRAP_N):
        i = rng.integers(0, n, n)
        gi, oi = g[i], o[i]
        if np.std(gi) == 0 or np.std(oi) == 0:
            continue
        stats["pearson_r"].append(np.corrcoef(gi, oi)[0, 1])
        stats["spearman_rho"].append(pd.Series(gi).corr(pd.Series(oi), method="spearman"))
        stats["mean_bias_ghsl_minus_osm_m"].append(np.mean(gi - oi))
        stats["median_ratio_ghsl_over_osm"].append(np.median(gi / oi))
    a = (1 - config.CI_LEVEL) / 2 * 100
    out = {k: [float(np.percentile(v, a)), float(np.percentile(v, 100 - a))] for k, v in stats.items() if v}
    out["resamples"] = config.BOOTSTRAP_N
    out["seed"] = config.BOOTSTRAP_SEED
    return out


def main():
    import geopandas as gpd

    config.ensure_dirs()
    path = config.INPUTS / "osm_buildings.geojson"
    if "--print-query" in sys.argv:
        print(overpass_query())
        return
    if "--fetch" in sys.argv:
        fetch(path)
    if not path.exists():
        sys.exit("No data/inputs/osm_buildings.geojson. Use --fetch or export from overpass-turbo (see top of file).")

    transform, width, height, crs = grid.analysis_grid()
    b = gpd.read_file(path).to_crs(crs)
    h_tag = b["height"].map(parse_height) if "height" in b else pd.Series(np.nan, index=b.index)
    lv = b["building:levels"].map(parse_levels) if "building:levels" in b else pd.Series(np.nan, index=b.index)
    b["osm_height_m"] = h_tag.fillna(lv * config.STOREY_HEIGHT_M)
    b["height_from"] = np.where(h_tag.notna(), "height_tag", np.where(lv.notna(), "levels_x_storey", "none"))
    b = b[b.osm_height_m.notna() & (b.osm_height_m > 0)]

    c = b.geometry.centroid
    col = np.floor((c.x - transform.c) / transform.a).astype(int)
    row = np.floor((c.y - transform.f) / transform.e).astype(int)
    inside = (col >= 0) & (col < width) & (row >= 0) & (row < height)
    b = b[inside].assign(row=row[inside], col=col[inside])

    ghsl = grid.read(config.DERIVED / "height_m.tif")
    cells = (b.groupby(["row", "col"])
              .agg(n_buildings=("osm_height_m", "size"), osm_mean_height_m=("osm_height_m", "mean"))
              .reset_index())
    cells["ghsl_height_m"] = ghsl[cells.row, cells.col]
    cells = cells[(cells.n_buildings >= config.V2_MIN_BUILDINGS_PER_CELL) & cells.ghsl_height_m.notna()]
    cells.to_csv(config.RESULTS / "gate_v2_cells.csv", index=False, float_format="%.3f")

    n = len(cells)
    diff = cells.ghsl_height_m - cells.osm_mean_height_m
    summary = {
        "osm_buildings_with_height": int(len(b)),
        "share_from_height_tag": float((b.height_from == "height_tag").mean()) if len(b) else None,
        "cells_compared": n,
        "min_buildings_per_cell": config.V2_MIN_BUILDINGS_PER_CELL,
        "pearson_r": float(np.corrcoef(cells.ghsl_height_m, cells.osm_mean_height_m)[0, 1]) if n > 2 else None,
        "spearman_rho": float(cells.ghsl_height_m.corr(cells.osm_mean_height_m, method="spearman")) if n > 2 else None,
        "mean_bias_ghsl_minus_osm_m": float(diff.mean()) if n else None,
        "median_ratio_ghsl_over_osm": float((cells.ghsl_height_m / cells.osm_mean_height_m).median()) if n else None,
        "enough_cells": n >= config.V2_MIN_CELLS,
        "caveat": ("OSM covers only tagged buildings, which skew tall and central; GHSL ANBH averages all "
                   "built surface in the cell. The bias reported is between these two things, not a pure GHSL error."),
    }
    if n > 2:
        summary[f"ci{int(config.CI_LEVEL*100)}_bootstrap"] = bootstrap(cells)
    grid.save_json(config.RESULTS / "gate_v2.json", summary)
    for k, v in summary.items():
        print(f"{k}: {v}")


if __name__ == "__main__":
    main()
