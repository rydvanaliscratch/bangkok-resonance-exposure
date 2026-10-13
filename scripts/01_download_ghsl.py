"""Step 1: download the GHSL building-height tile(s) that cover Bangkok.

Run:  python scripts/01_download_ghsl.py

If the download fails (no internet, URL moved), get the tile by hand:
  https://human-settlement.emergency.copernicus.eu/download.php
  Product: GHS-BUILT-H, epoch 2018, 100 m, Mollweide, ANBH.
  Click the tile over Bangkok, download the zip, unzip, and put the .tif in data/raw/ghsl/.
Then continue with step 2. Record the tile name and download date in DECISIONS.md.
"""
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import numpy as np
from pyproj import Transformer

from resonance import config

BASE = (
    "https://jeodpp.jrc.ec.europa.eu/ftp/jrc-opendata/GHSL/GHS_BUILT_H_GLOBE_R2023A/"
    f"{config.GHSL_PRODUCT}/V1-0/tiles/"
)
# GHSL Mollweide tiling: 1000 km tiles, origin at x = -18 041 000 m, y = 9 000 000 m.
TILE_M = 1_000_000
X_ORIGIN = -18_041_000
Y_ORIGIN = 9_000_000


def tiles_for_bbox():
    w, s, e, n = config.BBOX_LONLAT
    t = Transformer.from_crs("EPSG:4326", "ESRI:54009", always_xy=True)
    tiles = set()
    for lon in np.linspace(w, e, 5):
        for lat in np.linspace(s, n, 5):
            x, y = t.transform(lon, lat)
            r = int((Y_ORIGIN - y) // TILE_M) + 1
            c = int((x - X_ORIGIN) // TILE_M) + 1
            tiles.add((r, c))
    return sorted(tiles)


def main():
    import requests

    out = config.RAW / "ghsl"
    out.mkdir(parents=True, exist_ok=True)
    for r, c in tiles_for_bbox():
        name = f"{config.GHSL_PRODUCT}_V1_0_R{r}_C{c}.zip"
        dest = out / name
        if not dest.exists():
            print(f"Downloading {name} ...")
            resp = requests.get(BASE + name, stream=True, timeout=120)
            if resp.status_code != 200:
                print(f"  FAILED (HTTP {resp.status_code}). Download by hand; see the note at the top of this file.")
                continue
            with open(dest, "wb") as f:
                for chunk in resp.iter_content(1 << 20):
                    f.write(chunk)
        with zipfile.ZipFile(dest) as z:
            z.extractall(out)
        print(f"  OK: {name}")
    tifs = sorted(out.glob("*.tif"))
    print(f"{len(tifs)} GeoTIFF(s) in {out}")
    if not tifs:
        sys.exit("No GHSL GeoTIFF found. Download by hand (see top of this file).")


if __name__ == "__main__":
    main()
