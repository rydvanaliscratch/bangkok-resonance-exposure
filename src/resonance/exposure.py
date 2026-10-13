"""Resonance index and exposure statistics. Equations in EQUATIONS.md (E5-E8)."""
import numpy as np

from . import config


def resonance(Tb, Ts, Ts_min, Ts_max, window=None):
    """Return R and three exposure masks.

    R = Tb / Ts                                 (E5)
    central : lo <= R <= hi                     (E6)
    possible: window overlaps [Tb/Ts_max, Tb/Ts_min]   (site period anywhere in its range)
    robust  : [Tb/Ts_max, Tb/Ts_min] lies wholly inside the window
    Only cells with both a building period and a site period count.
    """
    lo, hi = window or config.RESONANCE_WINDOW
    valid = ~np.isnan(Tb) & ~np.isnan(Ts)
    with np.errstate(divide="ignore", invalid="ignore"):
        R = np.where(valid, Tb / Ts, np.nan)
        r_low = Tb / Ts_max
        r_high = Tb / Ts_min
    central = valid & (R >= lo) & (R <= hi)
    possible = valid & (r_high >= lo) & (r_low <= hi)
    robust = valid & (r_low >= lo) & (r_high <= hi)
    return R, valid, central, possible, robust


def fractions(valid, central, possible, robust):
    n = int(valid.sum())
    f = (lambda m: float(m.sum()) / n) if n else (lambda m: float("nan"))
    return {
        "built_cells_with_site_period": n,
        "exposed_cells_central": int(central.sum()),
        "exposed_fraction_central": f(central),
        "exposed_fraction_robust": f(robust),
        "exposed_fraction_possible": f(possible),
    }


def districts_holding_half(counts):
    """H1 metric: smallest number of districts that together hold >= 50% of exposed cells."""
    c = np.sort(np.asarray(counts, dtype=float))[::-1]
    if c.sum() == 0:
        return None
    return int(np.searchsorted(np.cumsum(c), 0.5 * c.sum()) + 1)
