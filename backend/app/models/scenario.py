from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field


CHANNELS = ["calls", "emails", "chats", "social"]
COES = ["internal", "partner", "specialist", "shared"]

DEFAULT_CHANNEL_AHT = {
    "calls": 4.2,
    "emails": 12.5,
    "chats": 3.0,
    "social": 5.5,
}

DEFAULT_CHANNEL_MIX = {
    "calls": 0.40,
    "emails": 0.35,
    "chats": 0.15,
    "social": 0.10,
}

DEFAULT_COE_PCT = {
    "internal": 0.45,
    "partner": 0.30,
    "specialist": 0.15,
    "shared": 0.10,
}

OVERRIDE_VALIDATIONS: dict[str, dict[str, Any]] = {
    "forecast_multiplier": {"min": 0.5, "max": 2.0, "type": float, "group": "forecast"},
    "forecast_override": {"min": 0, "max": 5_000_000, "type": float, "group": "forecast"},
    "ai_rate": {"min": 0.0, "max": 1.0, "type": float, "group": "automation"},
    "ai_rate_calls": {"min": 0.0, "max": 1.0, "type": float, "group": "automation"},
    "ai_rate_emails": {"min": 0.0, "max": 1.0, "type": float, "group": "automation"},
    "ai_rate_chats": {"min": 0.0, "max": 1.0, "type": float, "group": "automation"},
    "ai_rate_social": {"min": 0.0, "max": 1.0, "type": float, "group": "automation"},
    "channel_mix_calls": {"min": 0.0, "max": 1.0, "type": float, "group": "channel_mix"},
    "channel_mix_emails": {"min": 0.0, "max": 1.0, "type": float, "group": "channel_mix"},
    "channel_mix_chats": {"min": 0.0, "max": 1.0, "type": float, "group": "channel_mix"},
    "channel_mix_social": {"min": 0.0, "max": 1.0, "type": float, "group": "channel_mix"},
    "aht_minutes": {"min": 0.5, "max": 60.0, "type": float, "group": "workload"},
    "shrinkage_rate": {"min": 0.0, "max": 0.5, "type": float, "group": "capacity"},
    "utilization_rate": {"min": 0.3, "max": 1.0, "type": float, "group": "capacity"},
    "monthly_hours": {"min": 80, "max": 220, "type": int, "group": "capacity"},
    "current_hc": {"min": 0, "max": 500, "type": float, "group": "capacity"},
    "service_level_target": {"min": 0.70, "max": 0.99, "type": float, "group": "service"},
}

VALID_SCOPE_TYPES = {"global", "segment", "business_unit", "brand", "region", "coe", "team"}

OVERRIDE_ORDER = [
    "forecast_multiplier",
    "forecast_override",
    "channel_mix_calls",
    "channel_mix_emails",
    "channel_mix_chats",
    "channel_mix_social",
    "ai_rate",
    "ai_rate_calls",
    "ai_rate_emails",
    "ai_rate_chats",
    "ai_rate_social",
    "aht_minutes",
    "shrinkage_rate",
    "utilization_rate",
    "monthly_hours",
    "service_level_target",
    "current_hc",
]

SUM_TO_ONE_GROUPS = {
    "channel_mix": ["channel_mix_calls", "channel_mix_emails", "channel_mix_chats", "channel_mix_social"],
}


class OverrideValidationError(Exception):
    def __init__(self, param_name: str, message: str):
        self.param_name = param_name
        self.message = message
        super().__init__(f"{param_name}: {message}")


class ScenarioOverrideIn(BaseModel):
    param_name: str
    param_value: str
    scope_type: str = "global"
    scope_value: str = ""


class ScenarioCreateIn(BaseModel):
    name: str
    base_model_type: str = "ENSEMBLE"
    overrides: list[ScenarioOverrideIn] = Field(default_factory=list)


class ScenarioContext(BaseModel):
    segment: str | None = None
    business_unit: str | None = None
    brand: str | None = None
    region: str | None = None
    coe: str | None = None
    team: str | None = None


class ScenarioComputeIn(BaseModel):
    context: ScenarioContext | None = None


class ScenarioOut(BaseModel):
    id: str
    name: str
    base_model_type: str
    status: str = "draft"
    overrides: list[dict[str, Any]] = Field(default_factory=list)
    created_at: datetime
    updated_at: datetime


class ScenarioComputeResult(BaseModel):
    scenario_id: str
    status: str
    row_count: int
    duration_ms: int
    results: list[dict[str, Any]]
    channel_breakdown: dict[str, Any]
    summary: dict[str, Any]


def validate_overrides(overrides: list[dict[str, Any]]) -> list[dict[str, Any]]:
    seen = set()
    validated: list[dict[str, Any]] = []

    for override in overrides:
        param = override.get("param_name", "")
        scope_type = override.get("scope_type") or "global"
        scope_value = override.get("scope_value") or ""

        if param not in OVERRIDE_VALIDATIONS:
            raise OverrideValidationError(param, "Unknown scenario parameter")
        if scope_type not in VALID_SCOPE_TYPES:
            raise OverrideValidationError(param, f"Invalid scope '{scope_type}'")

        spec = OVERRIDE_VALIDATIONS[param]
        try:
            value = spec["type"](override.get("param_value"))
        except (TypeError, ValueError):
            raise OverrideValidationError(param, f"Cannot convert value to {spec['type'].__name__}")

        if value < spec["min"] or value > spec["max"]:
            raise OverrideValidationError(param, f"Value {value} is outside [{spec['min']}, {spec['max']}]")

        key = (param, scope_type, scope_value.strip().lower())
        if key in seen:
            raise OverrideValidationError(param, "Duplicate override for the same scope")
        seen.add(key)

        validated.append({
            "param_name": param,
            "param_value": value,
            "scope_type": scope_type,
            "scope_value": scope_value,
        })

    for group_name, params in SUM_TO_ONE_GROUPS.items():
        grouped: dict[tuple[str, str], dict[str, float]] = {}
        for item in validated:
            if item["param_name"] in params:
                key = (item["scope_type"], item["scope_value"])
                grouped.setdefault(key, {})[item["param_name"]] = item["param_value"]
        for scope, values in grouped.items():
            if len(values) == len(params):
                total = sum(values.values())
                if abs(total - 1.0) > 0.02:
                    raise OverrideValidationError(group_name, f"Values for scope {scope} sum to {total:.3f}")

    return validated


def service_level_factor(target: float) -> float:
    table = [(0.70, 0.90), (0.80, 1.00), (0.85, 1.08), (0.90, 1.18), (0.95, 1.35), (0.99, 1.60)]
    if target <= table[0][0]:
        return table[0][1]
    if target >= table[-1][0]:
        return table[-1][1]
    for index in range(len(table) - 1):
        start_target, start_factor = table[index]
        end_target, end_factor = table[index + 1]
        if start_target <= target <= end_target:
            ratio = (target - start_target) / (end_target - start_target)
            return start_factor + ratio * (end_factor - start_factor)
    return 1.0
