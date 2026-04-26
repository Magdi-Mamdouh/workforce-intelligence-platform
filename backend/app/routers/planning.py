from fastapi import APIRouter

from app.services import mock_data
from app.services.risk import enrich_with_risk_scoring


router = APIRouter(prefix="/planning", tags=["planning"])


@router.get("/overview")
def overview() -> dict:
    workforce = enrich_with_risk_scoring(mock_data.workforce_planning_rows())
    demand = mock_data.demand_rows()
    issues = mock_data.data_quality_issues()
    return {
        "metrics": {
            "forecast_total": sum(row["forecast_total"] for row in demand),
            "human_demand": sum(row["human_demand"] for row in demand),
            "required_hc": round(sum(row["required_hc"] for row in workforce), 1),
            "current_hc": round(sum(row["current_hc"] for row in workforce), 1),
            "net_over_under_hc": round(sum(row["over_under_hc"] for row in workforce), 1),
            "average_ai_rate": round(sum(row["current_ai_rate"] for row in workforce) / len(workforce), 3),
            "high_risk_rows": sum(1 for row in workforce if row["risk_level"] == "high"),
            "open_quality_issues": len(issues),
        },
        "top_risks": sorted(workforce, key=lambda row: row["risk_score"], reverse=True)[:3],
        "data_mode": "synthetic",
    }


@router.get("/demand")
def demand() -> list[dict]:
    return mock_data.demand_rows()


@router.get("/capacity")
def capacity() -> list[dict]:
    return mock_data.capacity_rows()


@router.get("/allocation")
def allocation() -> list[dict]:
    return mock_data.allocation_rows()


@router.get("/automation-gap")
def automation_gap() -> list[dict]:
    return mock_data.automation_gap_rows()


@router.get("/workforce-planning")
def workforce_planning() -> list[dict]:
    return enrich_with_risk_scoring(mock_data.workforce_planning_rows())


@router.get("/data-quality/issues")
def data_quality_issues() -> list[dict]:
    return mock_data.data_quality_issues()


@router.get("/data-quality/summary")
def data_quality_summary() -> dict:
    issues = mock_data.data_quality_issues()
    counts = {"high": 0, "medium": 0, "low": 0}
    for issue in issues:
        counts[issue["severity"]] += 1
    return {
        "total_issues": len(issues),
        "high_issues": counts["high"],
        "medium_issues": counts["medium"],
        "low_issues": counts["low"],
        "avg_quality_score": 91.5,
        "avg_completeness_pct": 96.2,
    }


@router.get("/reference/hierarchy")
def hierarchy() -> dict:
    return mock_data.hierarchy()


@router.get("/config")
def config() -> dict:
    return mock_data.config()
