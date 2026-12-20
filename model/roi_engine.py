from dataclasses import dataclass
from typing import Dict


@dataclass
class DeploymentScenario:
    name: str
    monthly_tasks: int
    cost_per_task_eur: float
    retry_rate: float
    hitl_escalation_rate: float
    hitl_cost_per_review_eur: float
    minutes_saved_per_task: float
    blended_hourly_rate_eur: float
    fixed_platform_monthly_eur: float


def compute_monthly_economics(s: DeploymentScenario) -> Dict[str, float]:
    effective_ai_cost = s.monthly_tasks * s.cost_per_task_eur * (1.0 + s.retry_rate)
    hitl_cost = s.monthly_tasks * s.hitl_escalation_rate * s.hitl_cost_per_review_eur
    total_cost = effective_ai_cost + hitl_cost + s.fixed_platform_monthly_eur
    gross_value = s.monthly_tasks * (s.minutes_saved_per_task / 60.0) * s.blended_hourly_rate_eur
    net_monthly_value = gross_value - total_cost
    roi_pct = (net_monthly_value / total_cost * 100.0) if total_cost > 0 else 0.0
    return {
        "effective_ai_cost": round(effective_ai_cost, 2),
        "hitl_cost": round(hitl_cost, 2),
        "total_cost": round(total_cost, 2),
        "gross_value": round(gross_value, 2),
        "net_monthly_value": round(net_monthly_value, 2),
        "roi_pct": round(roi_pct, 1),
    }
