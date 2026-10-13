# How to run it: no coding needed

You type commands into a terminal (Mac: **Terminal** app; Windows: **Anaconda Prompt**). That's all.

## Once: install

1. Install **Miniforge** (free Python distribution that handles map libraries cleanly):
   https://github.com/conda-forge/miniforge (download the installer for your computer, run it).
2. Install **Git**: Mac: type `git --version` in Terminal and accept the install prompt. Windows: https://git-scm.com.
3. Get the project and set it up:

```bash
git clone https://github.com/rydvanaliscratch/bangkok-resonance-exposure.git
cd bangkok-resonance-exposure
conda create -n brx -c conda-forge python=3.11 --file requirements.txt -y
conda activate brx
python -m pytest -q
```

The last line runs the tests on fake data. It must end with `4 passed`. If it does, your setup is correct.

## Every session

```bash
cd bangkok-resonance-exposure
conda activate brx
git pull                 # get your partner's latest work first
```

## Running the analysis

Put the input files in `data/inputs/` (exact formats in INPUTS.md), then either run everything:

```bash
python run_all.py
```

…or one step at a time:

| Command | What it does | Needs |
|---|---|---|
| `python scripts/01_download_ghsl.py` | downloads building heights | internet |
| `python scripts/02_prepare_heights.py` | puts heights on the 100 m grid | step 1 |
| `python scripts/03_building_periods.py` | height → building period, 4 formulas | step 2 |
| `python scripts/04_site_periods.py` | builds the site-period layer | a site-period input file |
| `python gates/v1_formula_check.py` | **kill gate**: formula vs measured buildings | measured_buildings.csv |
| `python gates/v2_osm_heights.py --fetch` | GHSL vs OpenStreetMap heights | step 2, internet |
| `python gates/v3_hvsr_check.py` | site layer vs HVSR stations | step 4, hvsr_stations.csv |
| `python scripts/05_resonance_index.py` | R index, exposure fractions, district table | steps 3–4 |
| `python scripts/06_sensitivity.py` | how results change with each assumption | steps 3–4 |
| `python scripts/07_figures.py` | all paper figures | the above |

Results appear in `results/` (numbers) and `figures/` (PNGs).

## When something goes wrong

The script prints what it needs ("No site-period input…", "must have columns…"). Most errors are an input
file with a wrong column name or a comma inside a text field. Fix the file and rerun that step. If you're stuck,
copy the full error message into a chat with Claude.

## Saving your work to GitHub

```bash
git add -A
git commit -m "Add HVSR stations from 2023 paper, Table 1"
git push
```

Write commit messages that say what and where from. They are part of the record.
