import pytest

from app.models.scenario import OverrideValidationError, validate_overrides
from app.services.scenario_compute import compute_scenario
from app.services.scenario_store import get_scenario, list_scenarios


def test_baseline_scenario_compute_returns_expected_summary_shape():
    list_scenarios()
    scenario = get_scenario("baseline")
    result = compute_scenario(scenario)
    assert result.row_count == 5
    assert result.summary["total_forecast"] == 147900
    assert result.summary["total_human_demand"] == 103565
    assert "calls" in result.channel_breakdown


def test_forecast_multiplier_override_changes_total_forecast():
    scenario = {
        "id": "test",
        "overrides": [{"param_name": "forecast_multiplier", "param_value": 1.10, "scope_type": "global", "scope_value": ""}],
    }
    result = compute_scenario(scenario)
    assert result.summary["total_forecast"] == 162690


def test_invalid_override_value_is_rejected():
    with pytest.raises(OverrideValidationError):
        validate_overrides([{"param_name": "ai_rate", "param_value": 1.5, "scope_type": "global", "scope_value": ""}])
