import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "model"))
from roi_engine import DeploymentScenario, compute_monthly_economics


def test_positive_roi_native_copilot():
    res = compute_monthly_economics(
        DeploymentScenario("Native ERP Copilot", 20000, 0.03, 0.10, 0.15, 1.50, 4.0, 55.0, 4000.0)
    )
    assert res["net_monthly_value"] > 0
    assert res["roi_pct"] > 100.0


def test_high_hitl_degrades_roi():
    low_hitl = compute_monthly_economics(
        DeploymentScenario("Low HITL", 10000, 0.04, 0.10, 0.10, 2.0, 3.0, 50.0, 3000.0)
    )
    high_hitl = compute_monthly_economics(
        DeploymentScenario("High HITL", 10000, 0.04, 0.10, 0.60, 2.0, 3.0, 50.0, 3000.0)
    )
    assert high_hitl["net_monthly_value"] < low_hitl["net_monthly_value"]


if __name__ == "__main__":
    for fn in [test_positive_roi_native_copilot, test_high_hitl_degrades_roi]:
        fn()
        print(f"PASS: {fn.__name__}")
    print("ALL UNIT ECONOMICS INVARIANTS PASSED.")
