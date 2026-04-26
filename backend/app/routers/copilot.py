from pydantic import BaseModel
from fastapi import APIRouter

from app.services.mock_data import data_quality_issues, workforce_planning_rows
from app.services.risk import enrich_with_risk_scoring


router = APIRouter(prefix="/copilot", tags=["copilot"])


class CopilotQuestion(BaseModel):
    question: str


@router.post("/ask")
def ask_copilot(payload: CopilotQuestion) -> dict:
    question = payload.question.lower()
    workforce = enrich_with_risk_scoring(workforce_planning_rows())

    if "risk" in question or "gap" in question:
        top = sorted(workforce, key=lambda row: row["risk_score"], reverse=True)[0]
        return {
            "intent": "risk_summary",
            "answer": (
                f"{top['team']} in {top['region']} is the highest-risk row with "
                f"{top['over_under_hc']} net headcount and a {top['risk_score']} risk score."
            ),
            "evidence": [top],
        }

    if "quality" in question or "issue" in question:
        issues = data_quality_issues()
        return {
            "intent": "data_quality",
            "answer": f"There are {len(issues)} synthetic data quality items in the demo data.",
            "evidence": issues,
        }

    if "automation" in question or "ai" in question:
        lowest = min(workforce, key=lambda row: row["current_ai_rate"])
        return {
            "intent": "automation",
            "answer": (
                f"{lowest['brand']} has the lowest automation rate at "
                f"{lowest['current_ai_rate']:.0%}, against a target of {lowest['target_ai_rate']:.0%}."
            ),
            "evidence": [lowest],
        }

    return {
        "intent": "general",
        "answer": "Ask about staffing risk, automation gaps, or data quality to explore the synthetic plan.",
        "evidence": workforce[:3],
    }
