import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "model"))
from roi_engine import DeploymentScenario, compute_monthly_economics, run_monte_carlo


def test_error_cost_reduces_net_value():
    base = DeploymentScenario("Native Copilot", 20000, 0.03, 0.10, 0.15, 1.50, 0.01, 25.0, 4.0, 55.0, 4000.0)
    high_err = DeploymentScenario("High Error", 20000, 0.03, 0.10, 0.15, 1.50, 0.08, 25.0, 4.0, 55.0, 4000.0)
    assert compute_monthly_economics(high_err)["net_monthly_value"] < compute_monthly_economics(base)["net_monthly_value"]


def test_monte_carlo_ordering():
    s = DeploymentScenario("Native Copilot", 20000, 0.03, 0.10, 0.15, 1.50, 0.01, 20.0, 4.0, 55.0, 4000.0)
    mc = run_monte_carlo(s)
    assert mc["p10_net_eur"] <= mc["p50_net_eur"] <= mc["p90_net_eur"]


if __name__ == "__main__":
    for fn in [test_error_cost_reduces_net_value, test_monte_carlo_ordering]:
        fn()
        print(f"PASS: {fn.__name__}")
    print("ALL v2 ROI & MONTE CARLO INVARIANTS PASSED.")
