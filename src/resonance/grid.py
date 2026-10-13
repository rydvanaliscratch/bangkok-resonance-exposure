"""The single analysis grid every layer is placed on, and raster read/write helpers."""
import json

import numpy as np
import rasterio
from pyproj import Transformer
from rasterio.transform import from_origin

from . import config


def analysis_grid():
    """Return (transform, width, height, crs) of the 100 m UTM grid covering the study box."""
    w, s, e, n = config.BBOX_LONLAT
    t = Transformer.from_crs("EPSG:4326", config.ANALYSIS_CRS, always_xy=True)
    xs, ys = [], []
    for lon in np.linspace(w, e, 21):
        for lat in np.linspace(s, n, 21):
            x, y = t.transform(lon, lat)
            xs.append(x)
            ys.append(y)
    c = config.CELL_M
    x0 = np.floor(min(xs) / c) * c
    y1 = np.ceil(max(ys) / c) * c
    x1 = np.ceil(max(xs) / c) * c
    y0 = np.floor(min(ys) / c) * c
    width = int(round((x1 - x0) / c))
    height = int(round((y1 - y0) / c))
    return from_origin(x0, y1, c, c), width, height, config.ANALYSIS_CRS


def cell_centres_lonlat():
    """Longitude and latitude of every cell centre, as two 2-D arrays."""
    transform, width, height, crs = analysis_grid()
    cols, rows = np.meshgrid(np.arange(width), np.arange(height))
    x = transform.c + (cols + 0.5) * transform.a
    y = transform.f + (rows + 0.5) * transform.e
    t = Transformer.from_crs(crs, "EPSG:4326", always_xy=True)
    lon, lat = t.transform(x, y)
    return np.asarray(lon), np.asarray(lat)


def write(path, array, description=""):
    transform, width, height, crs = analysis_grid()
    path.parent.mkdir(parents=True, exist_ok=True)
    with rasterio.open(
        path, "w", driver="GTiff", width=width, height=height, count=1,
        dtype="float32", crs=crs, transform=transform, nodata=np.nan, compress="deflate",
    ) as dst:
        dst.write(np.asarray(array, dtype="float32"), 1)
        if description:
            dst.update_tags(description=description)


def read(path):
    with rasterio.open(path) as src:
        a = src.read(1).astype(float)
        if src.nodata is not None and not np.isnan(src.nodata):
            a[a == src.nodata] = np.nan
    return a


def save_json(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, default=float))
