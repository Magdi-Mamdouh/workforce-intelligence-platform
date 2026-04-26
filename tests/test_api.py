from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health_endpoint_reports_synthetic_mode():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["data_mode"] == "synthetic"


def test_overview_endpoint_returns_metrics():
    response = client.get("/api/v1/planning/overview")
    assert response.status_code == 200
    body = response.json()
    assert body["metrics"]["forecast_total"] == 147900
    assert body["data_mode"] == "synthetic"


def test_scenario_compute_endpoint_runs_baseline():
    response = client.post("/api/v1/scenarios/baseline/compute", json={})
    assert response.status_code == 200
    assert response.json()["row_count"] == 5
