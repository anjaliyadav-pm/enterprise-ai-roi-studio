from dataclasses import dataclass
import random
from typing import Dict, List


@dataclass
class DeploymentScenario:
    name: str
    monthly_tasks: int
    cost_per_task_eur: float
    retry_rate: float
    hitl_escalation_rate: float
    hitl_cost_per_review_eur: float
    error_rate: float
    cost_per_error_eur: float
    minutes_saved_per_task: float
    blended_hourly_rate_eur: float
    fixed_platform_monthly_eur: float


def compute_monthly_economics(s: DeploymentScenario) -> Dict[str, float]:
    effective_ai_cost = s.monthly_tasks * s.cost_per_task_eur * (1.0 + s.retry_rate)
    hitl_cost = s.monthly_tasks * s.hitl_escalation_rate * s.hitl_cost_per_review_eur
    error_cost = s.monthly_tasks * s.error_rate * s.cost_per_error_eur
    total_cost = effective_ai_cost + hitl_cost + error_cost + s.fixed_platform_monthly_eur
    gross_value = s.monthly_tasks * (s.minutes_saved_per_task / 60.0) * s.blended_hourly_rate_eur
    net_monthly_value = gross_value - total_cost
    roi_pct = (net_monthly_value / total_cost * 100.0) if total_cost > 0 else 0.0
    return {
        "effective_ai_cost": round(effective_ai_cost, 2),
        "hitl_cost": round(hitl_cost, 2),
        "error_cost": round(error_cost, 2),
        "total_cost": round(total_cost, 2),
        "gross_value": round(gross_value, 2),
        "net_monthly_value": round(net_monthly_value, 2),
        "roi_pct": round(roi_pct, 1),
    }


def run_monte_carlo(s: DeploymentScenario, trials: int = 300, seed: int = 42) -> Dict[str, float]:
    rng = random.Random(seed)
    nets: List[float] = []
    for _ in range(trials):
        sim = DeploymentScenario(
            name=s.name,
            monthly_tasks=int(s.monthly_tasks * rng.uniform(0.8, 1.2)),
            cost_per_task_eur=s.cost_per_task_eur * rng.uniform(0.85, 1.35),
            retry_rate=max(0.0, s.retry_rate * rng.uniform(0.7, 1.5)),
            hitl_escalation_rate=min(0.9, max(0.02, s.hitl_escalation_rate * rng.uniform(0.75, 1.4))),
            hitl_cost_per_review_eur=s.hitl_cost_per_review_eur,
            error_rate=max(0.001, s.error_rate * rng.uniform(0.6, 1.6)),
            cost_per_error_eur=s.cost_per_error_eur,
            minutes_saved_per_task=s.minutes_saved_per_task * rng.uniform(0.8, 1.15),
            blended_hourly_rate_eur=s.blended_hourly_rate_eur,
            fixed_platform_monthly_eur=s.fixed_platform_monthly_eur,
        )
        nets.append(compute_monthly_economics(sim)["net_monthly_value"])
    nets.sort()
    return {
        "p10_net_eur": round(nets[int(0.10 * trials)], 2),
        "p50_net_eur": round(nets[int(0.50 * trials)], 2),
        "p90_net_eur": round(nets[int(0.90 * trials)], 2),
    }
