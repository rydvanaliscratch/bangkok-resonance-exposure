"""Step 8 (ADDED AFTER PRE-REGISTRATION, exploratory; DECISIONS.md 10 Nov 2026): building-level resonance check
with OpenStreetMap heights.

Why: GHSL 100 m cells average a tower with everything around it (tallest cell 71 m; V2 shows towers read at about a
third of their OSM height). OSM gives one height per building, so it can 'see' towers. It is incomplete and skewed
to large, central buildings, so the result is exploratory: counts only, never used for H1-H3 or any gate.

Run:  python scripts/08_osm_building_level.py
In:   data/inputs/osm_buildings.geojson         (same file as gate V2)
      data/derived/site_T.tif                   (optional: 1 s layer from script 4, sampled at each building)
      data/inputs/districts.geojson             (optional: counts per district)
Out:  results/osm_building_level.json           counts by scenario, height band and height source
      results/osm_building_level_by_district.csv (if districts exist)

Nothing about any individual building is reported (PREREGISTRATION.md, 'Not claimed'): no names, no lists.

Method, in plain words:
  1. Height of each OSM building = its 'height' tag, else 'building:levels' x 3.2 m (same rule as gate V2).
  2. Its period T_b = 0.019 x height (the primary formula).
  3. It 'matches' a site period T_s if 0.80 <= T_b / T_s <= 1.25 (the pre-registered window).
  4. Site-period scenarios (DECISIONS 10 Nov):
       1 s  layer   : the script-4 layer value at the building (only inside the area the 5 points cover)
       1 s  band    : any value in the published range 0.68-0.86 s (Subedi et al. 2021), and its median 0.79 s
       6 s  band    : any value in the published range 4.0-7.6 s (Pananont et al. 2026; NZ delegation, TSER2025),
                      and the central 6.0 s
     'Any value in a band [a, b]' means T_b lies in [0.80 a, 1.25 b].
  5. During-earthquake scenario (added 10 Nov, DECISIONS.md): every period x 1.30 (Yamanaka et al., TSER2025: tower
     periods during the 28 Mar 2025 earthquake were about 30% longer than the formula). Scenario names end '_during_x1.30'.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "gates"))

import numpy as np
import pandas as pd

from resonance import config, grid, periods
from v2_osm_heights import parse_height, parse_levels

BANDS = {"1s_band_0.68-0.86": (0.68, 0.86), "6s_band_4.0-7.6": (4.0, 7.6)}
POINTS = {"1s_median_0.79": 0.79, "6s_central_6.0": 6.0}
HEIGHT_BANDS_M = [0, 48, 128, 10_000]          # < 15 storeys, 15-40 storeys (the H2 band), > 40 storeys (x 3.2 m)
HEIGHT_BAND_NAMES = ["under_15_storeys", "15_to_40_storeys", "over_40_storeys"]
ELONGATION = 1.30                              # during-earthquake factor (DECISIONS 10 Nov)


def main():
    import geopandas as gpd

    config.ensure_dirs()
    path = config.INPUTS / "osm_buildings.geojson"
    if not path.exists():
        sys.exit("No data/inputs/osm_buildings.geojson (see gates/v2_osm_heights.py).")
    lo, hi = config.RESONANCE_WINDOW if hasattr(config, "RESONANCE_WINDOW") else (0.80, 1.25)

    b = gpd.read_file(path)
    h_tag = b["height"].map(parse_height) if "height" in b else pd.Series(np.nan, index=b.index)
    lv = b["building:levels"].map(parse_levels) if "building:levels" in b else pd.Series(np.nan, index=b.index)
    b["H"] = h_tag.fillna(lv * config.STOREY_HEIGHT_M)
    b["height_from"] = np.where(h_tag.notna(), "height_tag", "levels_x_3.2m")
    b = b[b.H.notna() & (b.H > 0)].copy()
    b["T_b"] = periods.thai_H(b.H)
    b["height_band"] = pd.cut(b.H, HEIGHT_BANDS_M, right=False, labels=HEIGHT_BAND_NAMES)

    # where each building sits on the analysis grid (for the 1 s layer and districts)
    transform, width, height, crs = grid.analysis_grid()
    c = b.to_crs(crs).geometry.centroid
    col = np.floor((c.x - transform.c) / transform.a).astype(int).to_numpy()
    row = np.floor((c.y - transform.f) / transform.e).astype(int).to_numpy()
    inside = (col >= 0) & (col < width) & (row >= 0) & (row < height)
    b = b[inside].copy()
    b["row"], b["col"] = row[inside], col[inside]

    match = {}
    layer = config.DERIVED / "site_T.tif"
    ts_layer = grid.read(layer)[b.row, b.col] if layer.exists() else None
    n_layer_covered = int((~np.isnan(ts_layer)).sum()) if ts_layer is not None else None
    for suffix, factor in (("", 1.0), (f"_during_x{ELONGATION:.2f}", ELONGATION)):
        T = b.T_b * factor
        for name, (a, z) in BANDS.items():
            match[name + suffix] = (T >= lo * a) & (T <= hi * z)
        for name, ts in POINTS.items():
            r = T / ts
            match[name + suffix] = (r >= lo) & (r <= hi)
        if ts_layer is not None:
            r = T / ts_layer
            match["1s_layer_script4" + suffix] = pd.Series((r >= lo) & (r <= hi), index=b.index) & ~np.isnan(ts_layer)

    summary = {
        "label": "ADDED AFTER PRE-REGISTRATION, exploratory. OSM coverage is incomplete and skewed to large, central "
                 "buildings; counts describe OSM-mapped buildings with a height, not Bangkok's building stock.",
        "osm_buildings_with_height": int(len(b)),
        "share_height_from_levels": float((b.height_from == "levels_x_3.2m").mean()),
        "height_m_percentiles_50_90_99_max": [float(np.percentile(b.H, q)) for q in (50, 90, 99)] + [float(b.H.max())],
        "buildings_by_height_band": {k: int(v) for k, v in b.height_band.value_counts().sort_index().items()},
        "window": [lo, hi],
        "during_earthquake_factor": ELONGATION,
        "buildings_inside_1s_layer_area": n_layer_covered,
        "scenarios": {},
    }
    for name, m in match.items():
        summary["scenarios"][name] = {
            "n_matching": int(m.sum()),
            "share_of_osm_buildings_with_height": float(m.mean()),
            "by_height_band": {k: int(v) for k, v in b[m].height_band.value_counts().sort_index().items()},
            "by_height_source": {k: int(v) for k, v in b[m].height_from.value_counts().items()},
            "height_m_range_of_matches": [float(b[m].H.min()), float(b[m].H.max())] if m.any() else None,
        }

    dpath = config.INPUTS / "districts.geojson"
    if dpath.exists():
        d = gpd.read_file(dpath).to_crs(crs)
        pts = gpd.GeoDataFrame(b[[]].copy(), geometry=c[inside].values, crs=crs)
        j = gpd.sjoin(pts, d[["name", "geometry"]], how="left", predicate="within")
        b["district"] = j["name"].reindex(b.index).values
        tab = pd.DataFrame({name: b[m].groupby("district").size() for name, m in match.items()}).fillna(0).astype(int)
        tab.insert(0, "osm_buildings_with_height", b.groupby("district").size())
        tab.to_csv(config.RESULTS / "osm_building_level_by_district.csv")

    grid.save_json(config.RESULTS / "osm_building_level.json", summary)
    print(summary["label"], "\n")
    print(f"OSM buildings with a height: {summary['osm_buildings_with_height']} "
          f"({summary['share_height_from_levels']:.0%} from floor counts x 3.2 m)")
    print("By height band:", summary["buildings_by_height_band"])
    for name, s in summary["scenarios"].items():
        print(f"  {name:32s}: {s['n_matching']:6d} buildings match  ({s['share_of_osm_buildings_with_height']:.1%})  "
              f"by band {s['by_height_band']}")


if __name__ == "__main__":
    main()
