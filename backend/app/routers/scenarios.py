from fastapi import APIRouter, HTTPException

from app.models.scenario import (
    OverrideValidationError,
    ScenarioComputeIn,
    ScenarioComputeResult,
    ScenarioCreateIn,
    ScenarioOut,
)
from app.services.scenario_compute import compute_scenario
from app.services.scenario_store import create_scenario, get_scenario, list_scenarios


router = APIRouter(prefix="/scenarios", tags=["scenarios"])


@router.get("", response_model=list[ScenarioOut])
def list_all_scenarios() -> list[dict]:
    return list_scenarios()


@router.post("", response_model=ScenarioOut, status_code=201)
def create_new_scenario(payload: ScenarioCreateIn) -> dict:
    try:
        return create_scenario(payload)
    except OverrideValidationError as exc:
        raise HTTPException(status_code=400, detail={"parameter": exc.param_name, "message": exc.message}) from exc


@router.get("/{scenario_id}", response_model=ScenarioOut)
def get_one_scenario(scenario_id: str) -> dict:
    scenario = get_scenario(scenario_id)
    if scenario is None:
        raise HTTPException(status_code=404, detail="Scenario not found")
    return scenario


@router.post("/{scenario_id}/compute", response_model=ScenarioComputeResult)
def compute_one_scenario(scenario_id: str, payload: ScenarioComputeIn | None = None) -> ScenarioComputeResult:
    scenario = get_scenario(scenario_id)
    if scenario is None:
        raise HTTPException(status_code=404, detail="Scenario not found")
    try:
        return compute_scenario(scenario, payload)
    except OverrideValidationError as exc:
        raise HTTPException(status_code=400, detail={"parameter": exc.param_name, "message": exc.message}) from exc
