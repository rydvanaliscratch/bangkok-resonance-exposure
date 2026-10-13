# Inputs: exactly what goes in `data/inputs/`

The code does the computing. Your job is to put the right numbers in these files.
Copy the matching file from `data/inputs/templates/` into `data/inputs/`, fill it, and commit it.
Every row needs a `source` saying where the number came from (paper + figure/table, or "email from X, date").

A `#` at the start of a line is a comment and is ignored. Units are always SI: metres, seconds, decimal degrees.

---

## 1. `measured_buildings.csv` for gate V1. **Rydvanali.** Needed in week 1.

Buildings in Bangkok whose fundamental period was **measured** (not calculated), e.g. from the
2026 *Journal of Earthquake Engineering* paper on Bangkok tall buildings in the 2025 event (Poovarodom et al. 2026).
The PDF itself goes in `data/private/` only (paywalled; never committed).

| column | meaning | example |
|---|---|---|
| building_id | your short code | JEE-03 |
| name | building name as the paper gives it (or "Building C") | Building C |
| height_m | height in metres, if given | 152 |
| storeys | number of storeys above ground, if given | 45 |
| T_measured_s | measured fundamental period, seconds. If the paper gives frequency f in Hz, T = 1/f | 3.1 |
| direction | NS, EW, or "both" / "torsion". Use the first translational mode | NS |
| condition | `ambient` = measured in normal conditions before the 2025 earthquake (used for the V1 verdict); `during` or `after` = measured in/after the earthquake (reported only) | ambient |
| source | citation + table/figure | JEE 2026, Table 2 |

Give at least one of height_m / storeys. If only storeys, the code estimates height = storeys × 3.2 m and flags it.
If a building has two directions, enter **two rows** (…-NS, …-EW). Do not average them.

## 2. Site periods for step 4. **Rydvanali.** Weeks 1–2. Use ONE of these three files

**A. `site_periods_points.csv`**: best. Point values of site period.
From authors who share data, or digitised from a published map (write down how you digitised it in DECISIONS.md).

| column | meaning |
|---|---|
| point_id | your code |
| lon, lat | decimal degrees (WGS84), e.g. 100.5231, 13.7456 |
| T_site_s | fundamental site period, s |
| T_min_s, T_max_s | uncertainty range if known; leave blank otherwise |
| source | where it came from |

**B. `site_period_zones.geojson`**: if the published map only shows zones (e.g. "1.0–1.5 s").
Draw the zones as polygons at https://geojson.io and give each the properties `T_min_s` and `T_max_s`
(and `T_site_s` if the paper gives a single value). Save → GeoJSON.

**C. `basin_depth_points.csv`**: fallback only: `lon, lat, depth_m, vs_mps, source`.
The code uses T = 4H/Vs. Every Vs value needs a citation.

Nothing is extrapolated: cells outside the area your points/zones cover stay empty and are excluded.

## 3. `hvsr_stations.csv` for gate V3. **Hamza.**

The HVSR stations from the 2023 *Geoenvironmental Disasters* paper (and any others).

| column | meaning |
|---|---|
| station | station code |
| lon, lat | decimal degrees |
| T0_s | peak period = 1 / (peak frequency f0 in Hz) |
| T0_min_s, T0_max_s | range if the paper gives one, else blank |
| used_in_layer | `yes` if this same station was used to build the site-period layer (then it is not an independent check), else `no` |
| source | paper + table |

## 4. `districts.geojson` (optional). **Hamza.**

Bangkok's 50 district (khet) boundaries, each with a property `name`.
Source: Thailand administrative boundaries, level 2 (HDX / OCHA "tha_admbnda_adm2"). Keep only Bangkok,
rename the English-name column to `name`, save as GeoJSON (geojson.io or QGIS can do this). Record the version and date.

## 5. `osm_buildings.geojson` for gate V2. **Hamza.**

Either run `python gates/v2_osm_heights.py --fetch`, or by hand:
`python gates/v2_osm_heights.py --print-query` → paste into https://overpass-turbo.eu → Run → Export → GeoJSON.
OSM data are © OpenStreetMap contributors, ODbL. Record the download date.

## 6. GHSL building height for step 1. **Hamza.**

`python scripts/01_download_ghsl.py` downloads it. If that fails, see the note at the top of that script.
The `.tif` goes in `data/raw/ghsl/` and is **not** committed (too large); its name and download date go in DECISIONS.md.
