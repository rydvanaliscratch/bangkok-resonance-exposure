"""Gate V1 (kill gate): do the period formulas reproduce MEASURED Bangkok building periods?

Run:  python gates/v1_formula_check.py
In:   data/inputs/measured_buildings.csv   (see INPUTS.md)
Out:  results/gate_v1.csv, results/gate_v1.json

Criterion (pre-registered in PREREGISTRATION.md, values in config.py):
  PASS if at least V1_PASS_FRACTION of buildings have |T_pred - T_meas| / T_meas <= V1_TOLERANCE
  for the primary formula. Other formulas are reported alongside, never substituted after the fact.

Rules added after pre-registration (DECISIONS.md), used when the input has the columns `role` and `v1_set`
(written by scripts/digitise_fig5.py):
  27 Oct  verdict set = buildings >= 150 m (cannot be in the formula's fitting set, max 142 m);
          142-150 m = 'ambiguous' (excluded); all buildings reported as a labelled secondary result.
  30 Oct  one test per BUILDING, using the LONGER of its two first-mode periods (role = 'longer').
          Secondary: every marker.
  ...     unresolved chains (several markers on one vertical line; the figure does not show which belong
          together): handled by CHAIN_RULE below, which must be decided and logged BEFORE this is run.
Without those columns (e.g. the synthetic test data) every ambient row is one test, as pre-registered.
"""
import itertools
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import numpy as np
import pandas as pd
from scipy.stats import beta

from resonance import config, grid, periods

# How unresolved chains enter the verdict. MUST be set (and logged in DECISIONS.md) before running.
#   None        -> the script stops and asks for the decision
#   "exclude"   -> chains left out of the verdict (reported separately)
#   "two_pairs" -> a chain of 4 markers = 2 buildings; every possible pairing is computed
#   "any"       -> every way of splitting the chain into buildings of 1 or 2 markers is computed
# With "two_pairs"/"any" the verdict is stated as PASS/FAIL only if it is the same under every
# interpretation; otherwise it is "DEPENDS ON PAIRING" and all interpretations are reported.
CHAIN_RULE = "two_pairs"   # decided 10 Nov (DECISIONS.md), before the authors saw V1

# R9 (DECISIONS 27 Oct): close calls. A building whose |relative error| is within this margin of the
# +/-25% boundary could flip with reading error. 0.03 = the 20-marker check's worst period difference (1.9%)
# plus the height difference (0.6 m at 150 m = 0.4%), rounded up.
R9_MARGIN = 0.03


def clopper_pearson(k, n, level):
    """Exact binomial interval for a fraction k/n (E11 in EQUATIONS.md)."""
    a = 1 - level
    lo = 0.0 if k == 0 else float(beta.ppf(a / 2, k, n - k + 1))
    hi = 1.0 if k == n else float(beta.ppf(1 - a / 2, k + 1, n - k))
    return [lo, hi]


def add_predictions(df):
    if "height_m" not in df:
        df["height_m"] = np.nan
    if "storeys" not in df:
        df["storeys"] = np.nan
    df["height_estimated"] = df.height_m.isna() & df.storeys.notna()
    df.loc[df.height_estimated, "height_m"] = df.storeys * config.STOREY_HEIGHT_M
    df["T_thai_H"] = periods.thai_H(df.height_m)
    df["T_thai_N"] = np.where(df.storeys.notna(), periods.thai_N(df.storeys), periods.thai_N_from_H(df.height_m))
    df["T_asce_other"] = periods.asce_other(df.height_m)
    df["T_asce_mrf"] = periods.asce_mrf(df.height_m)
    for name in periods.FORMULAS:
        df[f"relerr_{name}"] = (df[f"T_{name}"] - df.T_measured_s) / df.T_measured_s
    return df


def score(df):
    """Per-formula summary for a set of rows, each row = one test."""
    tol = config.V1_TOLERANCE
    out = {}
    for name in periods.FORMULAS:
        err = df[f"relerr_{name}"]
        ok = err.abs() <= tol
        out[name] = {
            "fraction_within_tolerance": float(ok.mean()) if len(ok) else float("nan"),
            "median_relative_error": float(err.median()) if len(err) else float("nan"),
            "mean_abs_relative_error": float(err.abs().mean()) if len(err) else float("nan"),
            "n_within": int(ok.sum()),
            "n_compared": int(ok.size),
            f"ci{int(config.CI_LEVEL*100)}_fraction_within": clopper_pearson(int(ok.sum()), int(ok.size), config.CI_LEVEL)
            if len(ok) else [float("nan"), float("nan")],
        }
    return out


def verdict_of(s):
    f = s[config.PRIMARY_FORMULA]["fraction_within_tolerance"]
    return "PASS" if f >= config.V1_PASS_FRACTION else "FAIL"


def chain_interpretations(chain, rule):
    """All ways the markers of one chain can be buildings. Returns a list of (label, rows used as tests).
    Each building is tested on its longer (upper) marker, as for ordinary pairs."""
    idx = list(chain.sort_values("T_measured_s", ascending=False).index)
    parts = []
    def split(items):                      # partitions into groups of size 1 or 2
        if not items:
            yield []
            return
        first, rest = items[0], items[1:]
        yield from ([[first]] + p for p in split(rest))
        for j in range(len(rest)):
            yield from ([[first, rest[j]]] + p for p in split(rest[:j] + rest[j + 1:]))
    for p in split(idx):
        if rule == "two_pairs" and not all(len(g) == 2 for g in p):
            continue
        tests = [max(g, key=lambda i: chain.at[i, "T_measured_s"]) for g in p]
        label = " + ".join("(" + ", ".join(f"{chain.at[i, 'T_measured_s']:.3f}" for i in g) + ")" for g in p)
        parts.append((label, tests))
    return parts


def main():
    config.ensure_dirs()
    path = config.INPUTS / "measured_buildings.csv"
    df = pd.read_csv(path, comment="#")
    if df.empty:
        print("measured_buildings.csv has no rows yet - nothing to check.")
        return
    # Pre-registered (13 Oct 2026): pass/fail uses ambient (before-earthquake) periods only.
    if "condition" not in df:
        df["condition"] = "ambient"
    df["condition"] = df["condition"].fillna("ambient").str.strip().str.lower()
    other = df[df.condition != "ambient"].copy()
    df = add_predictions(df[df.condition == "ambient"].copy())
    if df.empty:
        print("No rows with condition = ambient - V1 cannot be decided.")
        return

    tol = config.V1_TOLERANCE
    summary = {"tolerance": tol, "required_fraction": config.V1_PASS_FRACTION,
               "primary_formula": config.PRIMARY_FORMULA}
    rule_based = "v1_set" in df and "role" in df

    if not rule_based:                                    # as pre-registered: every ambient row is one test
        tests = df
        summary["n_buildings"] = int(len(tests))
        summary["formulas"] = score(tests)
        summary["verdict"] = verdict_of(summary["formulas"])
        df["in_verdict"] = True
    else:
        if CHAIN_RULE not in ("exclude", "two_pairs", "any"):
            sys.exit("CHAIN_RULE is not set. Decide how unresolved chains are handled, log it in DECISIONS.md, "
                     "set CHAIN_RULE at the top of this file, then run again.")
        summary["chain_rule"] = CHAIN_RULE
        summary["verdict_set_rule"] = "longer first-mode marker of each building, height >= 150 m (DECISIONS 27 + 30 Oct)"
        base = df[(df.v1_set == "verdict") & (df.role == "longer")]
        # chains enter the verdict only at >= 150 m (the 27 Oct height rule applies to them too)
        chains = df[(df.v1_set == "unresolved_chain") & (df.height_m >= 150)]
        df["in_verdict"] = df.index.isin(base.index)

        # every combination of interpretations of every chain (there is one chain at >= 150 m)
        chain_sets = [chain_interpretations(g, CHAIN_RULE) for _, g in chains.groupby("name")] \
            if CHAIN_RULE != "exclude" else []
        combos = list(itertools.product(*chain_sets)) if chain_sets else [()]
        interp = []
        for combo in combos:
            rows = list(base.index) + [i for _, t in combo for i in t]
            s = score(df.loc[rows])
            interp.append({"chains_read_as": [lab for lab, _ in combo] or ["excluded"],
                           "n_buildings": len(rows), "verdict": verdict_of(s), "formulas": s})
        summary["interpretations"] = interp
        verdicts = {i["verdict"] for i in interp}
        summary["verdict"] = verdicts.pop() if len(verdicts) == 1 else "DEPENDS ON PAIRING"
        first = interp[0]
        summary["n_buildings"] = first["n_buildings"] if len(interp) == 1 else [i["n_buildings"] for i in interp]
        summary["formulas"] = first["formulas"]
        summary["verdict_set_without_chains"] = {"n_buildings": int(len(base)), "verdict": verdict_of(score(base)),
                                                 "formulas": score(base)}
        # secondary results (never the verdict)
        bld = df[df.role == "longer"]
        summary["secondary_all_buildings_longer_marker"] = {
            "label": ("secondary result; may include buildings used to fit the formula (rule of 27 Oct); "
                      "added after pre-registration; never the verdict (DECISIONS 27 Oct, 27 Nov)"),
            "n": int(len(bld)), "formulas": score(bld)}
        summary["secondary_every_marker"] = {"label": "every Mode-1 marker; two markers of one building are not independent",
                                             "n": int(len(df)), "formulas": score(df)}
        summary["ambiguous_142_150m_excluded"] = int((df.v1_set == "ambiguous").sum())
        summary["flags_in_secondary"] = {f: int(df.get("flags", pd.Series(dtype=str)).fillna("").str.contains(f).sum())
                                         for f in ("dense_region", "weak_match", "solid_mass")}
        # R9 close calls among the verdict-set tests (including chain markers)
        vs = df.loc[list(base.index) + list(chains.index)]
        close = (vs[f"relerr_{config.PRIMARY_FORMULA}"].abs() - tol).abs() <= R9_MARGIN
        summary["R9_close_calls"] = {"margin": R9_MARGIN, "n": int(close.sum()),
                                     "buildings": vs.loc[close, "building_id"].tolist()}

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

    key = f"ci{int(config.CI_LEVEL*100)}_fraction_within"
    if not rule_based:
        print(pd.DataFrame(summary["formulas"]).T.to_string())
        s = summary["formulas"][config.PRIMARY_FORMULA]
        print(f"\nV1 ({config.PRIMARY_FORMULA}): {s['fraction_within_tolerance']:.0%} within {tol:.0%} "
              f"(95% interval {s[key][0]:.0%}-{s[key][1]:.0%})  ->  {summary['verdict']}")
        return
    print(f"V1, primary formula T = 0.019 H, pass if >= 2/3 within +/-{tol:.0%}. Chain rule: {CHAIN_RULE}\n")
    for i in summary["interpretations"]:
        s = i["formulas"][config.PRIMARY_FORMULA]
        print(f"  chain read as {'; '.join(i['chains_read_as'])}:  {s['n_within']}/{s['n_compared']} within "
              f"({s['fraction_within_tolerance']:.0%}; 95% interval {s[key][0]:.0%}-{s[key][1]:.0%})  ->  {i['verdict']}")
    print(f"\nV1 VERDICT: {summary['verdict']}")
    print(f"R9 close calls (within {R9_MARGIN:.0%} of the boundary): {summary['R9_close_calls']['n']}")
    print("\nVerdict-set buildings (0.019 H vs measured):")
    for _, r in df.loc[list(base.index) + list(chains.index)].iterrows():
        print(f"  {r.building_id:12s} {r.height_m:6.1f} m  measured {r.T_measured_s:.3f} s  "
              f"formula {r.T_thai_H:.3f} s  error {r.relerr_thai_H:+.0%}  [{r.role}]")
    s2 = summary["secondary_all_buildings_longer_marker"]["formulas"][config.PRIMARY_FORMULA]
    print(f"\nSecondary (all {summary['secondary_all_buildings_longer_marker']['n']} buildings, longer marker; "
          f"never the verdict): {s2['fraction_within_tolerance']:.0%} within; median error {s2['median_relative_error']:+.0%}")


if __name__ == "__main__":
    main()
