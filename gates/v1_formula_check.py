"""Gate V1 (kill gate): do the period formulas reproduce MEASURED Bangkok building periods?

Run:  python gates/v1_formula_check.py
In:   data/inputs/measured_buildings.csv   (see INPUTS.md)
Out:  results/gate_v1.csv, results/gate_v1.json

Criterion (pre-registered in PREREGISTRATION.md, values in config.py):
  PASS if at least V1_PASS_FRACTION of buildings have |T_pred - T_meas| / T_meas <= V1_TOLERANCE
  for the primary formula. Other formulas are reported alongside, never substituted after the fact.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import numpy as np
import pandas as pd
from scipy.stats import beta

from resonance import config, grid, periods


def clopper_pearson(k, n, level):
    """Exact binomial interval for a fraction k/n (E11 in EQUATIONS.md)."""
    a = 1 - level
    lo = 0.0 if k == 0 else float(beta.ppf(a / 2, k, n - k + 1))
    hi = 1.0 if k == n else float(beta.ppf(1 - a / 2, k + 1, n - k))
    return [lo, hi]


def main():
    config.ensure_dirs()
    path = config.INPUTS / "measured_buildings.csv"
    df = pd.read_csv(path, comment="#")
    if df.empty:
        print("measured_buildings.csv has no rows yet - nothing to check.")
        return
    # Pre-registered (13 Oct 2026): pass/fail uses ambient (before-earthquake) periods only.
    # Rows measured during/after the 2025 earthquake are reported separately, never in the verdict.
    if "condition" not in df:
        df["condition"] = "ambient"
    df["condition"] = df["condition"].fillna("ambient").str.strip().str.lower()
    other = df[df.condition != "ambient"].copy()
    df = df[df.condition == "ambient"].copy()
    if df.empty:
        print("No rows with condition = ambient - V1 cannot be decided.")
        return
    if "height_m" not in df:
        df["height_m"] = np.nan
    if "storeys" not in df:
        df["storeys"] = np.nan
    # A building with storeys but no height gets H = N * storey height (flagged).
    df["height_estimated"] = df.height_m.isna() & df.storeys.notna()
    df.loc[df.height_estimated, "height_m"] = df.storeys * config.STOREY_HEIGHT_M

    df["T_thai_H"] = periods.thai_H(df.height_m)
    df["T_thai_N"] = np.where(df.storeys.notna(), periods.thai_N(df.storeys), periods.thai_N_from_H(df.height_m))
    df["T_asce_other"] = periods.asce_other(df.height_m)
    df["T_asce_mrf"] = periods.asce_mrf(df.height_m)

    tol = config.V1_TOLERANCE
    summary = {"n_buildings": int(len(df)), "tolerance": tol, "required_fraction": config.V1_PASS_FRACTION,
               "primary_formula": config.PRIMARY_FORMULA, "formulas": {}}
    for name in periods.FORMULAS:
        err = (df[f"T_{name}"] - df.T_measured_s) / df.T_measured_s
        df[f"relerr_{name}"] = err
        ok = err.abs() <= tol
        summary["formulas"][name] = {
            "fraction_within_tolerance": float(ok.mean()),
            "median_relative_error": float(err.median()),
            "mean_abs_relative_error": float(err.abs().mean()),
            "n_within": int(ok.sum()),
            "n_compared": int(ok.size),
            f"ci{int(config.CI_LEVEL*100)}_fraction_within": clopper_pearson(int(ok.sum()), int(ok.size), config.CI_LEVEL),
        }
    frac = summary["formulas"][config.PRIMARY_FORMULA]["fraction_within_tolerance"]
    summary["verdict"] = "PASS" if frac >= config.V1_PASS_FRACTION else "FAIL"
    summary["note"] = ("FAIL means the formula does not transfer to these buildings; the paper reports that "
                       "finding. Do not change the tolerance or the formula after seeing this result.")

    if len(other):   # descriptive only
        oh = other.height_m.fillna(other.get("storeys", np.nan) * config.STOREY_HEIGHT_M)
        oerr = (periods.thai_H(oh) - other.T_measured_s) / other.T_measured_s
        summary["not_in_verdict_during_or_after_earthquake"] = {
            "n": int(len(other)), "median_relative_error_thai_H": float(oerr.median()),
            "fraction_within_tolerance_thai_H": float((oerr.abs() <= tol).mean())}
    df.to_csv(config.RESULTS / "gate_v1.csv", index=False, float_format="%.4f")
    grid.save_json(config.RESULTS / "gate_v1.json", summary)
    print(pd.DataFrame(summary["formulas"]).T.to_string())
    ci = summary["formulas"][config.PRIMARY_FORMULA][f"ci{int(config.CI_LEVEL*100)}_fraction_within"]
    print(f"\nV1 ({config.PRIMARY_FORMULA}): {frac:.0%} within {tol:.0%} "
          f"(95% interval {ci[0]:.0%}-{ci[1]:.0%})  ->  {summary['verdict']}")


if __name__ == "__main__":
    main()
