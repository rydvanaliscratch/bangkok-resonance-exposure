"""Read the C-series microtremor sites (Bangkok and vicinity) out of Poovarodom, Chanpheng & Warnitchai (2013),
'Seismic Microzonation by Investigation of Local Site Characteristics', TSRI project RDG5330026
(free PDF: https://elibrary.tsri.or.th/fullP/RDG5330026/RDG5330026_full.pdf). Decision: DECISIONS.md 15 Nov 2026.

The PDF stays in data/private/literature/ (not committed). Step 1 turns it into text (needs poppler's pdftotext):
    pdftotext -layout data/private/literature/RDG5330026_full.pdf data/private/literature/rdg/rdg.txt
Step 2:
    python scripts/extract_rdg2013_sites.py

Reads:  Table 4.12 (site ID, latitude, longitude in degrees-minutes-seconds; PDF pages 108-113)
        Table 4.15 (site ID, predominant period TP in s, Vs30, site class; PDF pages 121-125)
Writes: data/inputs/site_periods_points.csv   sites WITH a peak (the 1 s primary layer for script 4)
        data/inputs/rdg2013_all_sites.csv     all 149 sites, including 'No peak' (for the record)
        data/inputs/check/rdg_check20.csv     20 random sites (seed 20261115) for Hamza's blind check (task 4b)
Only numbers and site IDs are read; the Thai site names are garbled by the PDF's old font encoding and are not used.
"""
import csv
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TXT = ROOT / "data" / "private" / "literature" / "rdg" / "rdg.txt"
SOURCE = "Poovarodom, Chanpheng & Warnitchai 2013, TSRI RDG5330026, Tables 4.12 (coordinates) + 4.15 (TP)"
SEED = 20261115
DMS = re.compile(r"(\d+)°\s*(\d+)'\s*([\d.]+)\"")
ID = re.compile(r"^\s*\f?\s*(C\d{2,3})\b")


def dms_to_deg(d, m, s):
    return int(d) + int(m) / 60 + float(s) / 3600


def main():
    if not TXT.exists():
        sys.exit(f"Missing {TXT}. Run the pdftotext command at the top of this file first.")
    lines = TXT.read_text(encoding="utf-8", errors="replace").split("\n")
    page, p = [], 1
    for ln in lines:                       # pdftotext separates pages with a form feed
        page.append(p)
        p += ln.count("\f")
    # Table 4.12 starts at the first C01 line that has two DMS coordinates; Table 4.15 at the first C01 with a TP
    coords, tps = {}, {}
    for i, ln in enumerate(lines):
        m = ID.match(ln)
        if not m:
            continue
        d = DMS.findall(ln)
        if len(d) == 2 and m.group(1) not in coords:
            coords[m.group(1)] = (dms_to_deg(*d[0]), dms_to_deg(*d[1]), d[0], d[1], page[i])
            continue
        t = re.search(r"\s((?:\d+\.\d+)|(?:No\s*peak))\s+(\d+|n/a)\s+([A-F]|n/a)\s*$", ln)
        if t and m.group(1) not in tps:
            tps[m.group(1)] = (t.group(1), t.group(2), t.group(3), page[i])
    ids = [f"C{n:02d}" for n in range(1, 150)]
    missing = [i for i in ids if i not in coords or i not in tps]
    if missing:
        sys.exit(f"Could not read these sites: {missing}")

    rows = []
    for i in ids:
        lat, lon, dlat, dlon, pc = coords[i]
        tp, vs, cls, pt = tps[i]
        rows.append(dict(point_id=i, lat=round(lat, 6), lon=round(lon, 6),
                         lat_printed=f"{dlat[0]}°{dlat[1]}'{dlat[2]}\"", lon_printed=f"{dlon[0]}°{dlon[1]}'{dlon[2]}\"",
                         TP_printed=re.sub(r"\s+", " ", tp), Vs30=vs, site_class=cls, pdf_page_coords=pc, pdf_page_TP=pt))

    out = ROOT / "data" / "inputs"
    with open(out / "rdg2013_all_sites.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)
    with_peak = [r for r in rows if re.match(r"\d", r["TP_printed"])]
    with open(out / "site_periods_points.csv", "w", newline="", encoding="utf-8") as f:
        f.write("# Point values of site period (INPUTS.md 2A). ~1 s shallow-clay peak, microtremor HVSR (DECISIONS 15 Nov 2026).\n")
        f.write(f"# {len(with_peak)} of 149 C-series sites; {149 - len(with_peak)} 'No peak' sites left out (see rdg2013_all_sites.csv).\n")
        f.write("# Extracted by scripts/extract_rdg2013_sites.py; 20 random rows checked by hand (data/inputs/check/rdg_check20.csv).\n")
        w = csv.writer(f)
        w.writerow(["point_id", "lon", "lat", "T_site_s", "T_min_s", "T_max_s", "source"])
        for r in with_peak:
            w.writerow([r["point_id"], r["lon"], r["lat"], r["TP_printed"], "", "", SOURCE])

    # blind check sheet: Hamza sees only the site ID and the pages, never the script's values
    (out / "check").mkdir(exist_ok=True)
    pick = sorted(random.Random(SEED).sample(ids, 20), key=lambda s: int(s[1:]))
    with open(out / "check" / "rdg_check20.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["check_no", "site_id", "look_for_coordinates_on_pdf_page", "look_for_TP_on_pdf_page",
                    "your_latitude", "your_longitude", "your_TP"])
        for k, i in enumerate(pick, start=1):
            w.writerow([k, i, coords[i][4], tps[i][3], "", "", ""])

    vals = sorted(float(r["TP_printed"]) for r in with_peak)
    print(f"Sites read: {len(rows)}; with a peak: {len(with_peak)}; 'No peak': {149 - len(with_peak)}")
    print(f"TP min / median / max: {vals[0]} / {vals[len(vals)//2]} / {vals[-1]} s")
    print(f"Wrote site_periods_points.csv, rdg2013_all_sites.csv, check/rdg_check20.csv (sites: {', '.join(pick)})")


if __name__ == "__main__":
    main()
