"""Tests. Run:  python -m pytest -q

1. The formulas give the numbers you can check by hand.
2. The whole pipeline runs on synthetic data and produces sensible outputs.
"""
import json
import os
import subprocess
import sys
from pathlib import Path

import numpy as np
import pytest

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "src"))


def test_formulas_by_hand():
    from resonance import periods
    assert periods.thai_H(100) == pytest.approx(1.9)            # 0.019 * 100
    assert periods.thai_N(35) == pytest.approx(2.415)           # 0.069 * 35
    assert periods.thai_N_from_H(32, 3.2) == pytest.approx(0.69)  # N = 10
    assert periods.asce_other(100) == pytest.approx(0.0488 * 100 ** 0.75)
    assert periods.asce_mrf(100) == pytest.approx(0.0466 * 100 ** 0.9)
    assert periods.site_period_from_depth(50, 200) == pytest.approx(1.0)  # 4*50/200
    assert np.isnan(periods.thai_H(np.nan))


def test_resonance_masks():
    from resonance import exposure
    Tb = np.array([1.0, 1.0, 1.0, np.nan])
    Ts = np.array([1.0, 2.0, 1.1, 1.0])
    R, valid, central, possible, robust = exposure.resonance(Tb, Ts, Ts * 0.9, Ts * 1.1, (0.8, 1.25))
    assert R[0] == 1.0 and R[1] == 0.5
    assert list(valid) == [True, True, True, False]
    assert list(central) == [True, False, True, False]
    assert robust[0] and not robust[1]
    assert exposure.districts_holding_half([10, 1, 1, 1]) == 1


def test_interval_by_hand():
    sys.path.insert(0, str(REPO / "gates"))
    from v1_formula_check import clopper_pearson
    lo, hi = clopper_pearson(7, 10, 0.95)          # textbook value: 0.348 - 0.933
    assert lo == pytest.approx(0.348, abs=0.001) and hi == pytest.approx(0.933, abs=0.001)


def test_pipeline_end_to_end(tmp_path):
    env = {**os.environ, "BRX_ROOT": str(tmp_path)}
    subprocess.run([sys.executable, str(REPO / "tests/make_synthetic.py"), str(tmp_path)], check=True, env=env)
    subprocess.run([sys.executable, str(REPO / "run_all.py"), "--no-download"], check=True, env=env)

    res = tmp_path / "results"
    v1 = json.loads((res / "gate_v1.json").read_text())
    assert v1["verdict"] == "PASS"                 # data were generated from the formula +-10%
    assert v1["n_buildings"] == 9                  # the 'during' row is excluded from the verdict
    assert v1["not_in_verdict_during_or_after_earthquake"]["n"] == 1
    v3 = json.loads((res / "gate_v3.json").read_text())
    assert v3["verdict"] == "PASS"                 # stations sit on the same synthetic gradient
    ex = json.loads((res / "exposure_summary.json").read_text())
    assert 0 <= ex["exposed_fraction_robust"] <= ex["exposed_fraction_central"] <= ex["exposed_fraction_possible"] <= 1
    assert ex["exposed_cells_central"] > 0
    assert (res / "exposure_by_district.csv").exists()
    assert (res / "sensitivity.csv").exists()
    h3 = json.loads((res / "sensitivity_H3.json").read_text())
    for name, d in h3.items():                      # H3 denominator = cells exposed under either formula
        assert d["cells_flipped"] <= d["cells_exposed_under_either"] <= d["cells_compared"]
        if d["cells_exposed_under_either"]:
            assert d["share_flipped"] == pytest.approx(d["cells_flipped"] / d["cells_exposed_under_either"])
    v2 = json.loads((res / "gate_v2.json").read_text())
    assert v2["cells_compared"] > 0
    lo, hi = v2["ci95_bootstrap"]["mean_bias_ghsl_minus_osm_m"]   # interval contains the point estimate
    assert lo <= v2["mean_bias_ghsl_minus_osm_m"] <= hi
    ci = v1["formulas"]["thai_H"]["ci95_fraction_within"]
    assert 0 <= ci[0] <= v1["formulas"]["thai_H"]["fraction_within_tolerance"] <= ci[1] <= 1
    assert ex["hypothesis_status"] == "tested"                     # synthetic data have > 100 exposed cells
    base = json.loads((res / "baseline_uniform_site.json").read_text())
    assert base["uniform_site_period_s"] > 0 and base["cells_differing"] >= 0
    for f in ["fig1_period_axis", "fig2_building_period", "fig3_site_period", "fig4_resonance_index",
              "fig5_validation", "fig6_sensitivity"]:
        assert (tmp_path / "figures" / f"{f}.png").exists(), f
