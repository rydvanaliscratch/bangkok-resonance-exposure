"""Step 3: convert building height to fundamental period with every formula.

Run:  python scripts/03_building_periods.py
In:   data/derived/height_m.tif
Out:  data/derived/period_<formula>.tif   (one per formula in periods.FORMULAS)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import numpy as np

from resonance import config, grid, periods


def main():
    H = grid.read(config.DERIVED / "height_m.tif")
    for name, f in periods.FORMULAS.items():
        T = f(H)
        grid.write(config.DERIVED / f"period_{name}.tif", T, f"Building period, formula {name}, s")
        print(f"{name:11s} median T = {np.nanmedian(T):.3f} s   99th pct = {np.nanpercentile(T, 99):.3f} s")


if __name__ == "__main__":
    main()
