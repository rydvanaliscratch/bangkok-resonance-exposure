"""Every number the analysis depends on lives here.

Change a value here, never inside a script, and record why in DECISIONS.md.
All units SI: metres, seconds.
"""
import os
from pathlib import Path

# ---------------------------------------------------------------- paths
# BRX_ROOT lets the test suite run the whole pipeline on synthetic data
# in a temporary folder without touching the real data.
ROOT = Path(os.environ.get("BRX_ROOT", Path(__file__).resolve().parents[2]))
INPUTS = ROOT / "data" / "inputs"      # files the team prepares by hand
RAW = ROOT / "data" / "raw"            # downloaded, never edited, not committed
DERIVED = ROOT / "data" / "derived"    # produced by scripts
RESULTS = ROOT / "results"             # tables and gate outcomes
FIGURES = ROOT / "figures"

# ---------------------------------------------------------------- study area
# (west, south, east, north) in degrees. Approximate Bangkok Metropolis.
# CONFIRM against the district boundary file once you have it and record it.
BBOX_LONLAT = (100.30, 13.48, 100.95, 14.00)
ANALYSIS_CRS = "EPSG:32647"   # WGS 84 / UTM zone 47N, metres
CELL_M = 100.0                # GHSL native resolution

# ---------------------------------------------------------------- building heights
GHSL_PRODUCT = "GHS_BUILT_H_ANBH_E2018_GLOBE_R2023A_54009_100"
# ANBH = average NET building height (average over built surfaces in the cell).
# AGBH (gross) averages over the whole cell and would dilute towers further.
MIN_BUILT_HEIGHT_M = 0.5      # below this a cell is treated as having no buildings
STOREY_HEIGHT_M = 3.2         # used only where storeys must be converted to height or back

# Height range the Thai formula was fitted on (Ornthammarath et al. 2025, J. Build. Eng. 100:111691:
# T1 = 0.019H fitted to 74 Bangkok buildings, 7-142 m). PREREGISTRATION.md calls this paper "Yodsudjai et al. 2025";
# the author name was wrong (DECISIONS.md, 2026-10-27).
FORMULA_FIT_RANGE_M = (7.0, 142.0)

# ---------------------------------------------------------------- building period formulas
# Name -> description. The functions themselves are in periods.py.
PRIMARY_FORMULA = "thai_H"

# ---------------------------------------------------------------- resonance
# A cell is "in resonance" when R = T_building / T_site lies inside this window.
RESONANCE_WINDOW = (0.80, 1.25)
# Windows tried in the sensitivity analysis.
SENSITIVITY_WINDOWS = [(0.90, 1.11), (0.85, 1.18), (0.80, 1.25), (0.75, 1.33), (0.70, 1.43)]
SENSITIVITY_STOREY_HEIGHTS_M = [3.0, 3.2, 3.5]

# Period bands amplified in Bangkok in the 2025 event: "all recorded response spectra in Bangkok show long period
# soil amplification within the period range of 1-3 s and 5-7 s" (Ornthammarath et al. 2025b, Bull. Earthq. Eng.,
# doi:10.1007/s10518-025-02295-7, Section 5). Corrected 21 Nov 2026 (was one band 1-6 s, unsourced).
AMPLIFIED_BANDS_S = [(1.0, 3.0), (5.0, 7.0)]

# ---------------------------------------------------------------- site periods
# Used only by the fallback method T = 4H/Vs when no site-period map is available.
DEFAULT_VS_MPS = None   # set from a cited source before using the fallback

# ---------------------------------------------------------------- gates (pre-registered)
# V1: fraction of measured buildings whose predicted period must fall within
# V1_TOLERANCE of the measured one. Fix these in PREREGISTRATION.md BEFORE running V1.
V1_TOLERANCE = 0.25
V1_PASS_FRACTION = 2.0 / 3.0

# V2: minimum number of OSM-tagged buildings in a cell for that cell to be compared.
V2_MIN_BUILDINGS_PER_CELL = 3
V2_MIN_CELLS = 30

# V3: pass if the site period at each HVSR station lies within the station's
# published range (T0_min_s..T0_max_s), or within this relative tolerance of T0_s.
V3_TOLERANCE = 0.25

# ---------------------------------------------------------------- reporting rules (pre-registered 12 Oct 2026)
# If fewer exposed cells than this exist city-wide, H1-H3 are reported as descriptive only, not as tested.
MIN_EXPOSED_CELLS_FOR_TESTS = 100
# Uncertainty intervals. They are reported alongside results; they never change a pass mark.
CI_LEVEL = 0.95
BOOTSTRAP_N = 2000
BOOTSTRAP_SEED = 20261012     # fixed so every run gives the same interval


def ensure_dirs():
    for p in (INPUTS, RAW, DERIVED, RESULTS, FIGURES):
        p.mkdir(parents=True, exist_ok=True)
