"""Build a FAKE data set with known answers, so the pipeline can be tested end to end.

Nothing produced here is real. It only proves the code runs and computes what it should.
    python tests/make_synthetic.py /some/empty/folder
"""
import json
import sys
from pathlib import Path

import numpy as np
import rasterio
from pyproj import Transformer
from rasterio.transform import from_origin

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))


def build(root: Path):
    from resonance import config  # imported after BRX_ROOT is set by the caller

    inputs, raw = root / "data/inputs", root / "data/raw/ghsl"
    inputs.mkdir(parents=True, exist_ok=True)
    raw.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(0)

    # Fake GHSL tile in Mollweide, 100 m: towers near the centre, low-rise elsewhere.
    w, s, e, n = config.BBOX_LONLAT
    t = Transformer.from_crs("EPSG:4326", "ESRI:54009", always_xy=True)
    x0, y1 = t.transform(w - 0.05, n + 0.05)
    x1, y0 = t.transform(e + 0.05, s - 0.05)
    nx, ny = int((x1 - x0) / 100), int((y1 - y0) / 100)
    xx, yy = np.meshgrid(np.linspace(0, 1, nx), np.linspace(0, 1, ny))
    r = np.hypot(xx - 0.5, yy - 0.5)
    H = 6 + 110 * np.exp(-(r / 0.12) ** 2) + rng.normal(0, 2, (ny, nx))
    H[rng.random((ny, nx)) < 0.2] = 0          # some unbuilt cells
    with rasterio.open(raw / "fake_ghsl.tif", "w", driver="GTiff", width=nx, height=ny, count=1,
                       dtype="float32", crs="ESRI:54009", transform=from_origin(x0, y1, 100, 100)) as dst:
        dst.write(H.astype("float32"), 1)

    # Site periods: 1 s in the east rising to 3 s in the west, on a coarse point grid.
    lines = ["point_id,lon,lat,T_site_s,T_min_s,T_max_s,source"]
    k = 0
    for lon in np.linspace(w, e, 8):
        for lat in np.linspace(s, n, 8):
            T = 1.0 + 2.0 * (e - lon) / (e - w)
            lines.append(f"P{k},{lon:.5f},{lat:.5f},{T:.3f},{T*0.9:.3f},{T*1.1:.3f},synthetic")
            k += 1
    (inputs / "site_periods_points.csv").write_text("\n".join(lines) + "\n")

    # Two districts: west half, east half.
    mid = (w + e) / 2
    def box(a, b):
        return {"type": "Polygon", "coordinates": [[[a, s], [b, s], [b, n], [a, n], [a, s]]]}
    fc = {"type": "FeatureCollection", "features": [
        {"type": "Feature", "properties": {"name": "West"}, "geometry": box(w, mid)},
        {"type": "Feature", "properties": {"name": "East"}, "geometry": box(mid, e)}]}
    (inputs / "districts.geojson").write_text(json.dumps(fc))

    # Measured buildings generated FROM the Thai formula +-10% so V1 must pass.
    rows = ["building_id,name,height_m,storeys,T_measured_s,direction,condition,source"]
    for i, h in enumerate(np.linspace(40, 200, 9)):
        rows.append(f"B{i},Fake {i},{h:.1f},{round(h/3.2)},{0.019*h*(1+rng.uniform(-0.1,0.1)):.3f},NS,ambient,synthetic")
    rows.append("B99,Fake during,100.0,31,4.000,NS,during,synthetic")   # 40% off: must be excluded from the verdict
    (inputs / "measured_buildings.csv").write_text("\n".join(rows) + "\n")

    # HVSR stations placed on the synthetic gradient.
    rows = ["station,lon,lat,T0_s,T0_min_s,T0_max_s,used_in_layer,source"]
    for i, lon in enumerate(np.linspace(w + 0.1, e - 0.1, 4)):
        T = 1.0 + 2.0 * (e - lon) / (e - w)
        rows.append(f"S{i},{lon:.4f},{(s+n)/2:.4f},{T:.3f},{T*0.85:.3f},{T*1.15:.3f},no,synthetic")
    (inputs / "hvsr_stations.csv").write_text("\n".join(rows) + "\n")

    # OSM-like buildings: small squares near the centre with height tags.
    feats = []
    cx, cy = (w + e) / 2, (s + n) / 2
    for i in range(600):
        lon, lat = cx + rng.normal(0, 0.004), cy + rng.normal(0, 0.004)
        d = 0.0002
        tags = {"building": "yes"}
        if i % 2:
            tags["height"] = f"{rng.uniform(20, 120):.0f} m"
        else:
            tags["building:levels"] = str(rng.integers(5, 40))
        feats.append({"type": "Feature", "properties": tags, "geometry": {"type": "Polygon", "coordinates": [[
            [lon, lat], [lon + d, lat], [lon + d, lat + d], [lon, lat + d], [lon, lat]]]}})
    (inputs / "osm_buildings.geojson").write_text(json.dumps({"type": "FeatureCollection", "features": feats}))


if __name__ == "__main__":
    import os
    root = Path(sys.argv[1]).resolve()
    os.environ["BRX_ROOT"] = str(root)
    build(root)
    print("Synthetic data written under", root)
