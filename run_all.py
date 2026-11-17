"""Run the whole analysis in order, after the inputs are in place.

    python run_all.py              # everything, skipping steps whose input is missing
    python run_all.py --no-download

Each step can also be run on its own; see HOW-TO-RUN.md.
"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

STEPS = [
    ("scripts/01_download_ghsl.py", None),
    ("scripts/02_prepare_heights.py", None),
    ("scripts/03_building_periods.py", None),
    ("scripts/04_site_periods.py", None),
    ("gates/v1_formula_check.py", "data/inputs/measured_buildings.csv"),
    ("gates/v2_osm_heights.py", "data/inputs/osm_buildings.geojson"),
    ("gates/v3_hvsr_check.py", "data/inputs/hvsr_stations.csv"),
    ("scripts/05_resonance_index.py", None),
    ("scripts/06_sensitivity.py", None),
    ("scripts/07_figures.py", None),
    ("scripts/08_osm_building_level.py", "data/inputs/osm_buildings.geojson"),   # exploratory, added after pre-registration
]


def main():
    import os
    root = Path(os.environ.get("BRX_ROOT", HERE))
    for script, needs in STEPS:
        if script.startswith("scripts/01") and ("--no-download" in sys.argv or list((root / "data/raw/ghsl").glob("*.tif"))):
            print(f"-- skip {script} (GeoTIFF already present or --no-download)")
            continue
        if needs and not (root / needs).exists():
            print(f"-- skip {script} ({needs} not there yet)")
            continue
        print(f"\n== {script}")
        r = subprocess.run([sys.executable, str(HERE / script)])
        if r.returncode != 0:
            sys.exit(f"Stopped: {script} failed. Fix that step, then run again.")
    print("\nDone. Results in results/, figures in figures/.")


if __name__ == "__main__":
    main()
