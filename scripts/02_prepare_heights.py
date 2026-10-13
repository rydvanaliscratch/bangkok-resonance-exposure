"""Step 2: put GHSL building height onto the 100 m UTM analysis grid.

Run:  python scripts/02_prepare_heights.py
In:   data/raw/ghsl/*.tif
Out:  data/derived/height_m.tif     (NaN where no buildings)
      results/heights_summary.json
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import numpy as np
import rasterio
from rasterio.warp import Resampling, reproject

from resonance import config, grid


def main():
    config.ensure_dirs()
    tifs = sorted((config.RAW / "ghsl").glob("*.tif"))
    if not tifs:
        sys.exit("No GHSL GeoTIFF in data/raw/ghsl/. Run step 1 first.")

    transform, width, height, crs = grid.analysis_grid()
    out = np.full((height, width), np.nan, dtype="float64")
    for tif in tifs:
        with rasterio.open(tif) as src:
            part = np.full((height, width), np.nan, dtype="float64")
            reproject(
                source=rasterio.band(src, 1), destination=part,
                src_transform=src.transform, src_crs=src.crs, src_nodata=src.nodata,
                dst_transform=transform, dst_crs=crs, dst_nodata=np.nan,
                resampling=Resampling.average,
            )
        fill = np.isnan(out) & ~np.isnan(part)
        out[fill] = part[fill]

    out[out < config.MIN_BUILT_HEIGHT_M] = np.nan
    grid.write(config.DERIVED / "height_m.tif", out, "GHSL ANBH building height on analysis grid, m")

    built = ~np.isnan(out)
    lo, hi = config.FORMULA_FIT_RANGE_M
    summary = {
        "source_files": [t.name for t in tifs],
        "grid_cells": int(out.size),
        "built_cells": int(built.sum()),
        "height_m_percentiles_5_50_95_99": np.nanpercentile(out, [5, 50, 95, 99]).tolist() if built.any() else None,
        "max_height_m": float(np.nanmax(out)) if built.any() else None,
        "built_cells_below_fit_range": int((out < lo).sum()),
        "built_cells_in_fit_range": int(((out >= lo) & (out <= hi)).sum()),
        "built_cells_above_fit_range": int((out > hi).sum()),
    }
    grid.save_json(config.RESULTS / "heights_summary.json", summary)
    print(summary)


if __name__ == "__main__":
    main()
