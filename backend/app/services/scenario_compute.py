from time import perf_counter
from typing import Any

from app.models.scenario import (
    CHANNELS,
    DEFAULT_CHANNEL_AHT,
    DEFAULT_CHANNEL_MIX,
    OVERRIDE_ORDER,
    ScenarioComputeIn,
    ScenarioComputeResult,
    service_level_factor,
    validate_overrides,
)
from app.services.mock_data import workforce_planning_rows
from app.services.risk import enrich_with_risk_scoring


DEFAULT_SHRINKAGE_RATE = 0.16
DEFAULT_UTILIZATION_RATE = 0.82
DEFAULT_MONTHLY_HOURS = 160
DEFAULT_SERVICE_LEVEL = 0.80


def compute_scenario(scenario: dict[str, Any], payload: ScenarioComputeIn | None = None) -> ScenarioComputeResult:
    started_at = perf_counter()
    payload = payload or ScenarioComputeIn()
    overrides = validate_overrides(scenario.get("overrides", []))
    rows = _filter_rows(workforce_planning_rows(), payload.context)

    results: list[dict[str, Any]] = []
    channel_breakdown = {
        channel: {"forecast": 0, "ai_handled": 0, "human_demand": 0, "workload_hours": 0.0}
        for channel in CHANNELS
    }

    for base_row in rows:
        scoped_overrides = _scoped_overrides(overrides, base_row)
        forecast_total = _forecast_total(base_row, scoped_overrides)
        channel_mix = _channel_mix(scoped_overrides)
        monthly_hours = _override_value(scoped_overrides, "monthly_hours", DEFAULT_MONTHLY_HOURS)
        shrinkage_rate = _override_value(scoped_overrides, "shrinkage_rate", DEFAULT_SHRINKAGE_RATE)
        utilization_rate = _override_value(scoped_overrides, "utilization_rate", DEFAULT_UTILIZATION_RATE)
        service_target = _override_value(scoped_overrides, "service_level_target", DEFAULT_SERVICE_LEVEL)
        current_hc = _override_value(scoped_overrides, "current_hc", float(base_row["current_hc"]))
        global_ai_rate = _override_value(scoped_overrides, "ai_rate", float(base_row["current_ai_rate"]))
        global_aht = _override_value(scoped_overrides, "aht_minutes", None)

        row_channels: dict[str, dict[str, float]] = {}
        total_ai_handled = 0.0
        total_human_demand = 0.0
        total_workload_hours = 0.0

        for channel in CHANNELS:
            channel_forecast = forecast_total * channel_mix[channel]
            channel_ai_rate = _override_value(scoped_overrides, f"ai_rate_{channel}", global_ai_rate)
            channel_aht = global_aht if global_aht is not None else DEFAULT_CHANNEL_AHT[channel]
            ai_handled = channel_forecast * channel_ai_rate
            human_demand = channel_forecast - ai_handled
            workload_hours = human_demand * channel_aht / 60.0

            row_channels[channel] = {
                "forecast": round(channel_forecast),
                "ai_rate": round(channel_ai_rate, 3),
                "ai_handled": round(ai_handled),
                "human_demand": round(human_demand),
                "aht_minutes": round(channel_aht, 2),
                "workload_hours": round(workload_hours, 1),
            }
            channel_breakdown[channel]["forecast"] += round(channel_forecast)
            channel_breakdown[channel]["ai_handled"] += round(ai_handled)
            channel_breakdown[channel]["human_demand"] += round(human_demand)
            channel_breakdown[channel]["workload_hours"] += workload_hours
            total_ai_handled += ai_handled
            total_human_demand += human_demand
            total_workload_hours += workload_hours

        productive_hours = monthly_hours * utilization_rate * (1.0 - shrinkage_rate)
        required_hc = 0.0
        if productive_hours > 0:
            required_hc = (total_workload_hours / productive_hours) * service_level_factor(service_target)

        result = dict(base_row)
        result.update(
            {
                "forecast_total": round(forecast_total),
                "ai_handled": round(total_ai_handled),
                "human_demand": round(total_human_demand),
                "required_hc": round(required_hc, 1),
                "current_hc": round(current_hc, 1),
                "over_under_hc": round(current_hc - required_hc, 1),
                "current_ai_rate": round(total_ai_handled / forecast_total, 3) if forecast_total else 0.0,
                "scenario_channels": row_channels,
                "applied_overrides": [
                    {
                        "param_name": item["param_name"],
                        "param_value": item["param_value"],
                        "scope_type": item["scope_type"],
                        "scope_value": item["scope_value"],
                    }
                    for item in scoped_overrides
                ],
            }
        )
        results.append(result)

    enriched_results = enrich_with_risk_scoring(results)
    for channel in CHANNELS:
        channel_breakdown[channel]["workload_hours"] = round(channel_breakdown[channel]["workload_hours"], 1)

    duration_ms = int((perf_counter() - started_at) * 1000)
    summary = _summary(enriched_results)
    return ScenarioComputeResult(
        scenario_id=str(scenario["id"]),
        status="ok",
        row_count=len(enriched_results),
        duration_ms=duration_ms,
        results=enriched_results,
        channel_breakdown=channel_breakdown,
        summary=summary,
    )


def _filter_rows(rows: list[dict[str, Any]], context: Any) -> list[dict[str, Any]]:
    if context is None:
        return rows
    context_dict = _model_to_dict(context)
    filtered = rows
    for key, value in context_dict.items():
        if value is None:
            continue
        filtered = [row for row in filtered if str(row.get(key, "")).lower() == str(value).lower()]
    return filtered


def _scoped_overrides(overrides: list[dict[str, Any]], row: dict[str, Any]) -> list[dict[str, Any]]:
    matched = [item for item in overrides if _matches_scope(item, row)]
    return sorted(matched, key=lambda item: OVERRIDE_ORDER.index(item["param_name"]))


def _matches_scope(override: dict[str, Any], row: dict[str, Any]) -> bool:
    scope_type = override.get("scope_type", "global")
    if scope_type == "global":
        return True
    return str(row.get(scope_type, "")).lower() == str(override.get("scope_value", "")).lower()


def _forecast_total(row: dict[str, Any], overrides: list[dict[str, Any]]) -> float:
    value = float(row["forecast_total"])
    multiplier = _override_value(overrides, "forecast_multiplier", None)
    override = _override_value(overrides, "forecast_override", None)
    if multiplier is not None:
        value *= multiplier
    if override is not None:
        value = override
    return max(0.0, value)


def _channel_mix(overrides: list[dict[str, Any]]) -> dict[str, float]:
    mix = dict(DEFAULT_CHANNEL_MIX)
    for channel in CHANNELS:
        override = _override_value(overrides, f"channel_mix_{channel}", None)
        if override is not None:
            mix[channel] = override
    total = sum(mix.values())
    if total <= 0:
        return dict(DEFAULT_CHANNEL_MIX)
    return {channel: value / total for channel, value in mix.items()}


def _override_value(overrides: list[dict[str, Any]], param_name: str, default: Any) -> Any:
    for override in reversed(overrides):
        if override["param_name"] == param_name:
            return override["param_value"]
    return default


def _summary(rows: list[dict[str, Any]]) -> dict[str, Any]:
    total_forecast = sum(int(row.get("forecast_total", 0)) for row in rows)
    total_human = sum(int(row.get("human_demand", 0)) for row in rows)
    net_gap = round(sum(float(row.get("over_under_hc", 0)) for row in rows), 1)
    high_risk = sum(1 for row in rows if row.get("risk_level") == "high")
    avg_risk = round(sum(float(row.get("risk_score", 0)) for row in rows) / len(rows), 1) if rows else 0.0
    return {
        "total_forecast": total_forecast,
        "total_human_demand": total_human,
        "net_over_under_hc": net_gap,
        "high_risk_rows": high_risk,
        "average_risk_score": avg_risk,
    }


def _model_to_dict(model: Any) -> dict[str, Any]:
    if hasattr(model, "model_dump"):
        return model.model_dump()
    return model.dict()
