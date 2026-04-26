from app.services.risk import classify_risk, enrich_with_risk_scoring, staffing_gap_score


def test_staffing_gap_score_increases_when_required_exceeds_current():
    assert staffing_gap_score(required_hc=20, current_hc=10) > staffing_gap_score(required_hc=20, current_hc=18)


def test_classify_risk_thresholds():
    assert classify_risk(20) == "low"
    assert classify_risk(45) == "medium"
    assert classify_risk(75) == "high"


def test_enrich_with_risk_scoring_adds_recommendation_fields():
    rows = [
        {
            "required_hc": 30,
            "current_hc": 20,
            "human_demand": 24000,
            "current_ai_rate": 0.25,
            "target_ai_rate": 0.40,
            "mapping_confidence": 0.90,
            "over_under_hc": -10,
        }
    ]
    enriched = enrich_with_risk_scoring(rows)
    assert enriched[0]["risk_score"] > 0
    assert enriched[0]["recommendation_driver"] == "staffing"
    assert enriched[0]["recommendation_text"]
