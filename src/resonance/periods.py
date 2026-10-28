"""Building-period formulas. Every one is listed, with its source, in EQUATIONS.md.

All take arrays of height H in metres (or storeys N) and return period T in seconds.
NaN in -> NaN out.
"""
import numpy as np

from . import config


def thai_H(H):
    """Ornthammarath et al. (2025), eq. 17, Bangkok RC buildings on soft soil: T = 0.019 H.
    (Called "Yodsudjai et al. 2025" in PREREGISTRATION.md; see DECISIONS.md 2026-10-27.)"""
    return 0.019 * np.asarray(H, dtype=float)


def thai_N(N):
    """Ornthammarath et al. (2025), eq. 16, same data set, storey form: T = 0.069 N."""
    return 0.069 * np.asarray(N, dtype=float)


def thai_N_from_H(H, storey_height=None):
    """Storey form applied to a height by assuming a storey height: N = H / h."""
    h = config.STOREY_HEIGHT_M if storey_height is None else storey_height
    return thai_N(np.asarray(H, dtype=float) / h)


def asce_other(H):
    """ASCE 7 approximate period, 'all other structural systems' (SI): T = 0.0488 H^0.75."""
    return 0.0488 * np.power(np.asarray(H, dtype=float), 0.75)


def asce_mrf(H):
    """ASCE 7 approximate period, concrete moment-resisting frame (SI): T = 0.0466 H^0.9."""
    return 0.0466 * np.power(np.asarray(H, dtype=float), 0.9)


# Formulas that take a height in metres. Used by the map and the sensitivity analysis.
FORMULAS = {
    "thai_H": thai_H,
    "thai_N": thai_N_from_H,
    "asce_other": asce_other,
    "asce_mrf": asce_mrf,
}


def site_period_from_depth(depth_m, vs_mps):
    """Quarter-wavelength resonance of a uniform soil layer: T = 4 H / Vs."""
    return 4.0 * np.asarray(depth_m, dtype=float) / np.asarray(vs_mps, dtype=float)
