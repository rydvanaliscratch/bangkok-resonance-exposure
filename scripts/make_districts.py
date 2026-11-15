"""Make data/inputs/districts.geojson: Bangkok's 50 districts (khet), for scripts 5-7 and the H1 test.

Source: Thailand - Subnational Administrative Boundaries (COD-AB), Royal Thai Survey Department, on HDX:
        https://data.humdata.org/dataset/cod-ab-tha   file: tha_adm_rtsd_itos_20210121_SHP.zip (~358 MB)
Put the downloaded zip (do not unzip it) in data/raw/districts/ , then run:
        python scripts/make_districts.py
The zip stays in data/raw/ (git-ignored, too big). Out: data/inputs/districts.geojson with properties
name (English district name), name_th, pcode. The script stops with a clear message if anything looks wrong.
"""
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "districts"
OUT = ROOT / "data" / "inputs" / "districts.geojson"


def main():
    import geopandas as gpd

    zips = sorted(RAW.glob("*.zip"))
    if not zips:
        sys.exit(f"No .zip found in {RAW}. Download tha_adm_rtsd_itos_20210121_SHP.zip from HDX and put it there "
                 "(do not unzip it).")
    z = zips[0]
    members = [m for m in zipfile.ZipFile(z).namelist() if m.lower().endswith(".shp") and "adm2" in m.lower()]
    if not members:
        sys.exit(f"{z.name} has no district (adm2) shapefile inside. Is it the right download?")
    print(f"Reading {members[0]} from {z.name}")
    d = gpd.read_file(f"zip://{z}!{members[0]}")
    cols = {c.upper(): c for c in d.columns}
    if "ADM2_EN" not in cols:
        sys.exit(f"Expected a column ADM2_EN; found {list(d.columns)}")
    if "ADM1_PCODE" in cols:
        bkk = d[d[cols["ADM1_PCODE"]].astype(str).str.upper() == "TH10"]          # TH10 = Bangkok
    else:
        bkk = d[d[cols["ADM1_EN"]].astype(str).str.contains("Bangkok", case=False)]
    if len(bkk) != 50:
        sys.exit(f"Found {len(bkk)} Bangkok districts, expected 50. Nothing was written. Send this message to Captain.")
    out = gpd.GeoDataFrame({
        "name": bkk[cols["ADM2_EN"]].values,
        "name_th": bkk[cols["ADM2_TH"]].values if "ADM2_TH" in cols else "",
        "pcode": bkk[cols["ADM2_PCODE"]].values if "ADM2_PCODE" in cols else "",
    }, geometry=bkk.geometry.values, crs=bkk.crs).to_crs("EPSG:4326")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    out.to_file(OUT, driver="GeoJSON")
    print(f"Wrote {OUT.relative_to(ROOT)}: {len(out)} districts")
    print("First five:", ", ".join(sorted(out.name)[:5]))


if __name__ == "__main__":
    main()
