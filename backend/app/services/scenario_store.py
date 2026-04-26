from datetime import UTC, datetime
from typing import Any
from uuid import uuid4

from app.models.scenario import ScenarioCreateIn, validate_overrides


def _now() -> datetime:
    return datetime.now(UTC)


_SCENARIOS: dict[str, dict[str, Any]] = {}


def _seed() -> None:
    if _SCENARIOS:
        return
    created_at = _now()
    scenario_id = "baseline"
    _SCENARIOS[scenario_id] = {
        "id": scenario_id,
        "name": "Baseline synthetic plan",
        "base_model_type": "ENSEMBLE",
        "status": "ready",
        "overrides": [],
        "created_at": created_at,
        "updated_at": created_at,
    }


def list_scenarios() -> list[dict[str, Any]]:
    _seed()
    return list(_SCENARIOS.values())


def get_scenario(scenario_id: str) -> dict[str, Any] | None:
    _seed()
    return _SCENARIOS.get(scenario_id)


def create_scenario(payload: ScenarioCreateIn) -> dict[str, Any]:
    _seed()
    overrides = validate_overrides([_model_to_dict(item) for item in payload.overrides])
    created_at = _now()
    scenario_id = str(uuid4())
    scenario = {
        "id": scenario_id,
        "name": payload.name,
        "base_model_type": payload.base_model_type,
        "status": "ready",
        "overrides": overrides,
        "created_at": created_at,
        "updated_at": created_at,
    }
    _SCENARIOS[scenario_id] = scenario
    return scenario


def _model_to_dict(model: Any) -> dict[str, Any]:
    if hasattr(model, "model_dump"):
        return model.model_dump()
    return model.dict()
