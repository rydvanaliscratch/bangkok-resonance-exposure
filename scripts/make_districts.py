"""Make data/inputs/districts.geojson: Bangkok's 50 districts (khet), for scripts 5-7 and the H1 test.

Source: Thailand - Subnational Administrative Boundaries (COD-AB), Royal Thai Survey Department, on HDX:
        https://data.humdata.org/dataset/cod-ab-tha
        Older file: tha_adm_rtsd_itos_20210121_SHP.zip (~358 MB). Newer HDX file (seen 17 Nov 2026): tha_admin_boundaries.shp.zip.
        Either works: the script accepts both naming styles (adm2/admin2 file names; ADM2_EN or ADM2_NAME columns).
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
        sys.exit(f"No .zip found in {RAW}. Download the shapefile zip (tha_admin_boundaries.shp.zip or tha_adm_rtsd_itos_20210121_SHP.zip) from HDX and put it there "
                 "(do not unzip it).")
    z = zips[0]
    names = zipfile.ZipFile(z).namelist()
    shps = [m for m in names if m.lower().endswith(".shp")]
    lvl2 = [m for m in shps
            if any(k in Path(m).name.lower() for k in ("adm2", "admin2"))
            and not any(k in Path(m).name.lower() for k in ("line", "point", "label"))]
    if not lvl2:
        sys.exit(f"{z.name} has no district (adm2/admin2) shapefile inside. Shapefiles found: {shps}. Send this to Captain.")
    member = sorted(lvl2, key=len)[0]
    print(f"Reading {member} from {z.name}")
    d = gpd.read_file(f"zip://{z}!{member}")
    cols = {c.upper(): c for c in d.columns}

    def pick(*options):
        for o in options:
            if o in cols:
                return cols[o]
        return None

    en = pick("ADM2_EN", "ADM2_NAME")
    th = pick("ADM2_TH", "ADM2_NAME1")
    pc2 = pick("ADM2_PCODE")
    pc1 = pick("ADM1_PCODE")
    en1 = pick("ADM1_EN", "ADM1_NAME")
    if en is None:
        sys.exit(f"No English district-name column (ADM2_EN or ADM2_NAME). Columns: {list(d.columns)}. Send this to Captain.")
    if pc1 is not None:
        bkk = d[d[pc1].astype(str).str.upper() == "TH10"]          # TH10 = Bangkok
    elif en1 is not None:
        bkk = d[d[en1].astype(str).str.contains("Bangkok", case=False)]
    else:
        sys.exit(f"No province column (ADM1_PCODE / ADM1_EN / ADM1_NAME). Columns: {list(d.columns)}. Send this to Captain.")
    if len(bkk) != 50:
        sys.exit(f"Found {len(bkk)} Bangkok districts, expected 50. Nothing was written. Send this message to Captain.")
    out = gpd.GeoDataFrame({
        "name": bkk[en].values,
        "name_th": bkk[th].values if th else "",
        "pcode": bkk[pc2].values if pc2 else "",
    }, geometry=bkk.geometry.values, crs=bkk.crs).to_crs("EPSG:4326")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    out.to_file(OUT, driver="GeoJSON")
    print(f"Source zip: {z.name}  (record this exact name and today's date in DECISIONS.md)")
    print(f"Wrote {OUT.relative_to(ROOT)}: {len(out)} districts")
    print("First five:", ", ".join(sorted(out.name)[:5]))


if __name__ == "__main__":
    main()
