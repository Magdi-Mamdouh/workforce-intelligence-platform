from typing import Any


def clamp(value: float, low: float = 0.0, high: float = 100.0) -> float:
    return max(low, min(high, value))


def classify_risk(score: float) -> str:
    if score >= 65:
        return "high"
    if score >= 35:
        return "medium"
    return "low"


def priority_for_risk(score: float) -> str:
    if score >= 75:
        return "urgent"
    if score >= 50:
        return "high"
    if score >= 25:
        return "medium"
    return "low"


def staffing_gap_score(required_hc: float, current_hc: float) -> float:
    if required_hc <= 0:
        return 0.0
    gap_ratio = max(0.0, (required_hc - current_hc) / required_hc)
    return clamp(gap_ratio * 145.0)


def automation_gap_score(current_ai_rate: float, target_ai_rate: float) -> float:
    if target_ai_rate <= 0:
        return 0.0
    gap_ratio = max(0.0, (target_ai_rate - current_ai_rate) / target_ai_rate)
    return clamp(gap_ratio * 100.0)


def volume_pressure_score(human_demand: float, required_hc: float) -> float:
    if required_hc <= 0:
        return 0.0
    contacts_per_fte = human_demand / required_hc
    return clamp((contacts_per_fte - 850.0) / 7.5)


def mapping_risk_score(mapping_confidence: float) -> float:
    return clamp((1.0 - mapping_confidence) * 100.0)


def combined_risk_score(row: dict[str, Any]) -> float:
    staff = staffing_gap_score(float(row.get("required_hc", 0)), float(row.get("current_hc", 0)))
    automation = automation_gap_score(float(row.get("current_ai_rate", 0)), float(row.get("target_ai_rate", 0)))
    volume = volume_pressure_score(float(row.get("human_demand", 0)), float(row.get("required_hc", 0)))
    mapping = mapping_risk_score(float(row.get("mapping_confidence", 1)))
    return round(clamp((staff * 0.45) + (automation * 0.25) + (volume * 0.20) + (mapping * 0.10)), 1)


def recommendation_for(row: dict[str, Any], risk_score: float) -> tuple[str, str]:
    over_under = float(row.get("over_under_hc", 0))
    current_ai = float(row.get("current_ai_rate", 0))
    target_ai = float(row.get("target_ai_rate", 0))
    mapping_confidence = float(row.get("mapping_confidence", 1))

    if over_under < -3:
        return (
            "staffing",
            "Add capacity, rebalance work, or reduce demand through automation before the plan is locked.",
        )
    if target_ai - current_ai >= 0.08:
        return (
            "automation",
            "Validate automation delivery assumptions and model a fallback staffing plan.",
        )
    if mapping_confidence < 0.85:
        return (
            "mapping",
            "Review ownership mapping for this team before sharing the planning output.",
        )
    if risk_score >= 35:
        return (
            "watchlist",
            "Monitor the month during planning reviews and refresh assumptions when volume changes.",
        )
    return (
        "balanced",
        "No immediate action needed beyond normal planning review.",
    )


def enrich_with_risk_scoring(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    enriched: list[dict[str, Any]] = []
    for row in rows:
        item = dict(row)
        score = combined_risk_score(item)
        driver, recommendation = recommendation_for(item, score)
        item["risk_score"] = score
        item["risk_level"] = classify_risk(score)
        item["recommendation_text"] = recommendation
        item["recommendation_priority"] = priority_for_risk(score)
        item["recommendation_driver"] = driver
        enriched.append(item)
    return enriched
