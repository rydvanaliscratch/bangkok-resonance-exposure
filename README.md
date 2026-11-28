# Bangkok resonance exposure

<!-- After the first Zenodo release, paste the DOI badge here. -->

**Which parts of Bangkok have buildings whose natural sway period matches the period their own ground amplifies?**

On 28 March 2025 the Mw 7.7 Mandalay earthquake shook Bangkok from about 1,000 km away. The city's soft-clay
basin amplified long-period motion, with site periods from about 1 s to more than 6 s (Ornthammarath et al. 2025, Bull. Earthq. Eng.),
the range in which tall buildings sway. This repository estimates, cell by cell (100 m), where building period and
site period coincide.

Companion to a separate measurement study of short-period Bangkok footbridges, which sit outside the amplified band.

## Status (28 Nov 2026)

Results are in the preprint (link to be added). Check V1 FAILED: T = 0.019H put 4 or 5 of 8 measured towers of 150 m or more
within ±25% (pass mark 6), so by the pre-registered rule the map is drawn but **labelled unreliable**: read it as a
pattern, not a count. V2 (heights) and V3 (site layer) also showed clear weaknesses. Details: `PREREG-CHANGES.md`, `DECISIONS.md`.

## Method in one paragraph

GHSL building height → building period with an empirical formula fitted to measured Thai buildings (T = 0.019H)
and, for comparison, ASCE 7 → site period from published microzonation → resonance index R = T_building / T_site
→ share of built cells with 0.8 ≤ R ≤ 1.25, by district, with sensitivity to every assumption. Three validation
gates: formula vs measured building periods (V1, kill gate), GHSL vs OpenStreetMap heights (V2), site-period layer
vs independent HVSR stations (V3). Hypotheses and gate criteria were fixed in advance: see `PREREGISTRATION.md`
and the tag `v0.1-prereg`.

## Not claimed

Not a risk or damage assessment. Nothing about any individual building. Exposure ≠ probability of damage.

## Reproduce

See **HOW-TO-RUN.md**. In short: `conda create -n brx -c conda-forge python=3.11 --file requirements.txt`,
put inputs in `data/inputs/` (formats in **INPUTS.md**), run `python run_all.py`.

## Repository map

| Path | Contents |
|---|---|
| `src/resonance/` | config (every parameter), period formulas, grid, exposure maths |
| `scripts/01…07` | pipeline steps, in order |
| `scripts/08_osm_building_level.py` | building-level check with OpenStreetMap heights (exploratory, added after pre-registration) |
| `scripts/digitise_fig5.py`, `scripts/extract_rdg2013_sites.py`, `scripts/make_districts.py` | read the V1 data from Fig 5 (private source), extract the 2013 site table, cut out Bangkok's 50 districts |
| `gates/` | validation gates V1–V3 |
| `data/inputs/` | hand-prepared inputs, each row cited (`templates/` has blank copies) |
| `data/derived/` | GeoTIFFs produced by the scripts |
| `results/`, `figures/` | numbers and figures in the paper, all script-generated |
| `EQUATIONS.md` | every equation, its source, and where it is in the code |
| `PREREGISTRATION.md`, `DECISIONS.md`, `AI-USE-LOG.md` | what was fixed in advance, every judgement call, AI use |
| `PREREG-CHANGES.md` | every change made after the pre-registration, in one table |
| `paper/` | outlines and drafts of the paper |
| `CORRESPONDENCE.md` | every request for data or advice: who, when, what came back, what may be shared |
| `tests/` | hand-checkable formula tests and an end-to-end run on synthetic data |

## Data sources and licences

| Data | Licence | Note |
|---|---|---|
| GHSL GHS-BUILT-H R2023A (European Commission, JRC) | CC BY 4.0 | not redistributed here; downloaded by `scripts/01` |
| OpenStreetMap | ODbL | © OpenStreetMap contributors; `data/inputs/osm_buildings.geojson` and files derived from it (`gate_v2_cells.csv`) are ODbL |
| Site periods | per source | Poovarodom, Chanpheng & Warnitchai (2013, TSRI report RDG5330026), 126 sites, extracted by script; Subedi et al. (2021, CC BY), 5 sites for gate V3; credited row by row |
| District boundaries | CC BY-IGO | Royal Thai Survey Department, via HDX (COD-AB Thailand), https://data.humdata.org/dataset/cod-ab-tha |
| Our derived data (`data/derived/`, `results/`) | CC BY 4.0 | except OSM-derived files above |
| Code | MIT | see LICENSE |

## Authors

Rydvanali Yessimkhan (Chindamanee School, Bangkok) · Syed Muhammad Hamza Sohaib (Future World Roots Schools and Colleges, Karachi)

## Cite

See `CITATION.cff`, or use the "Cite this repository" button on GitHub.
