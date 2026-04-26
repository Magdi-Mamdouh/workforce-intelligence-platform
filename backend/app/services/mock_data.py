from copy import deepcopy
from typing import Any


DEMAND_ROWS: list[dict[str, Any]] = [
    {
        "month": "2026-01",
        "segment": "Home Care",
        "business_unit": "Consumer Support",
        "brand": "Northstar Home",
        "region": "North America",
        "forecast_total": 42600,
        "ai_handled": 12780,
        "human_demand": 29820,
        "ai_rate": 0.30,
    },
    {
        "month": "2026-01",
        "segment": "Home Care",
        "business_unit": "Consumer Support",
        "brand": "Bright Kitchen",
        "region": "Europe",
        "forecast_total": 28600,
        "ai_handled": 9724,
        "human_demand": 18876,
        "ai_rate": 0.34,
    },
    {
        "month": "2026-02",
        "segment": "Outdoor",
        "business_unit": "Specialist Support",
        "brand": "Atlas Outdoor",
        "region": "North America",
        "forecast_total": 35900,
        "ai_handled": 8975,
        "human_demand": 26925,
        "ai_rate": 0.25,
    },
    {
        "month": "2026-02",
        "segment": "Everyday Goods",
        "business_unit": "Digital Support",
        "brand": "Urban Bottle",
        "region": "Asia Pacific",
        "forecast_total": 18400,
        "ai_handled": 6808,
        "human_demand": 11592,
        "ai_rate": 0.37,
    },
    {
        "month": "2026-03",
        "segment": "Home Care",
        "business_unit": "Consumer Support",
        "brand": "Northstar Home",
        "region": "Latin America",
        "forecast_total": 22400,
        "ai_handled": 6048,
        "human_demand": 16352,
        "ai_rate": 0.27,
    },
]

CAPACITY_ROWS: list[dict[str, Any]] = [
    {
        "month": "2026-01",
        "team": "Consumer Care",
        "region": "North America",
        "coe": "internal",
        "current_hc": 32.0,
        "required_hc": 35.4,
        "capacity_contacts": 27600,
        "shrinkage_rate": 0.16,
        "utilization_rate": 0.82,
    },
    {
        "month": "2026-01",
        "team": "Digital Support",
        "region": "Europe",
        "coe": "partner",
        "current_hc": 20.0,
        "required_hc": 18.7,
        "capacity_contacts": 20100,
        "shrinkage_rate": 0.14,
        "utilization_rate": 0.84,
    },
    {
        "month": "2026-02",
        "team": "Specialist Support",
        "region": "North America",
        "coe": "specialist",
        "current_hc": 24.0,
        "required_hc": 29.8,
        "capacity_contacts": 21400,
        "shrinkage_rate": 0.18,
        "utilization_rate": 0.80,
    },
    {
        "month": "2026-02",
        "team": "Digital Support",
        "region": "Asia Pacific",
        "coe": "shared",
        "current_hc": 13.0,
        "required_hc": 12.6,
        "capacity_contacts": 12200,
        "shrinkage_rate": 0.15,
        "utilization_rate": 0.83,
    },
    {
        "month": "2026-03",
        "team": "Consumer Care",
        "region": "Latin America",
        "coe": "partner",
        "current_hc": 15.0,
        "required_hc": 17.1,
        "capacity_contacts": 14500,
        "shrinkage_rate": 0.17,
        "utilization_rate": 0.81,
    },
]

ALLOCATION_ROWS: list[dict[str, Any]] = [
    {
        "month": "2026-01",
        "brand": "Northstar Home",
        "region": "North America",
        "coe": "internal",
        "forecast_total": 42600,
        "allocated_contacts": 29900,
        "calls": 11960,
        "emails": 10465,
        "chats": 4485,
        "social": 2990,
        "allocation_method": "demand_share",
    },
    {
        "month": "2026-01",
        "brand": "Bright Kitchen",
        "region": "Europe",
        "coe": "partner",
        "forecast_total": 28600,
        "allocated_contacts": 18800,
        "calls": 7144,
        "emails": 7144,
        "chats": 2820,
        "social": 1692,
        "allocation_method": "demand_share",
    },
    {
        "month": "2026-02",
        "brand": "Atlas Outdoor",
        "region": "North America",
        "coe": "specialist",
        "forecast_total": 35900,
        "allocated_contacts": 27000,
        "calls": 12420,
        "emails": 8910,
        "chats": 4050,
        "social": 1620,
        "allocation_method": "skill_weighted",
    },
    {
        "month": "2026-02",
        "brand": "Urban Bottle",
        "region": "Asia Pacific",
        "coe": "shared",
        "forecast_total": 18400,
        "allocated_contacts": 11600,
        "calls": 4060,
        "emails": 4640,
        "chats": 2030,
        "social": 870,
        "allocation_method": "digital_first",
    },
]

AUTOMATION_GAP_ROWS: list[dict[str, Any]] = [
    {
        "month": "2026-01",
        "brand": "Northstar Home",
        "region": "North America",
        "current_ai_rate": 0.30,
        "target_ai_rate": 0.38,
        "automation_gap_contacts": 3408,
        "priority": "medium",
    },
    {
        "month": "2026-01",
        "brand": "Bright Kitchen",
        "region": "Europe",
        "current_ai_rate": 0.34,
        "target_ai_rate": 0.40,
        "automation_gap_contacts": 1716,
        "priority": "low",
    },
    {
        "month": "2026-02",
        "brand": "Atlas Outdoor",
        "region": "North America",
        "current_ai_rate": 0.25,
        "target_ai_rate": 0.37,
        "automation_gap_contacts": 4308,
        "priority": "high",
    },
    {
        "month": "2026-02",
        "brand": "Urban Bottle",
        "region": "Asia Pacific",
        "current_ai_rate": 0.37,
        "target_ai_rate": 0.42,
        "automation_gap_contacts": 920,
        "priority": "low",
    },
]

WORKFORCE_PLANNING_ROWS: list[dict[str, Any]] = [
    {
        "month": "2026-01",
        "team": "Consumer Care",
        "segment": "Home Care",
        "business_unit": "Consumer Support",
        "brand": "Northstar Home",
        "region": "North America",
        "coe": "internal",
        "forecast_total": 42600,
        "human_demand": 29820,
        "required_hc": 35.4,
        "current_hc": 32.0,
        "over_under_hc": -3.4,
        "current_ai_rate": 0.30,
        "target_ai_rate": 0.38,
        "mapping_confidence": 0.92,
    },
    {
        "month": "2026-01",
        "team": "Digital Support",
        "segment": "Home Care",
        "business_unit": "Consumer Support",
        "brand": "Bright Kitchen",
        "region": "Europe",
        "coe": "partner",
        "forecast_total": 28600,
        "human_demand": 18876,
        "required_hc": 18.7,
        "current_hc": 20.0,
        "over_under_hc": 1.3,
        "current_ai_rate": 0.34,
        "target_ai_rate": 0.40,
        "mapping_confidence": 0.88,
    },
    {
        "month": "2026-02",
        "team": "Specialist Support",
        "segment": "Outdoor",
        "business_unit": "Specialist Support",
        "brand": "Atlas Outdoor",
        "region": "North America",
        "coe": "specialist",
        "forecast_total": 35900,
        "human_demand": 26925,
        "required_hc": 29.8,
        "current_hc": 24.0,
        "over_under_hc": -5.8,
        "current_ai_rate": 0.25,
        "target_ai_rate": 0.37,
        "mapping_confidence": 0.79,
    },
    {
        "month": "2026-02",
        "team": "Digital Support",
        "segment": "Everyday Goods",
        "business_unit": "Digital Support",
        "brand": "Urban Bottle",
        "region": "Asia Pacific",
        "coe": "shared",
        "forecast_total": 18400,
        "human_demand": 11592,
        "required_hc": 12.6,
        "current_hc": 13.0,
        "over_under_hc": 0.4,
        "current_ai_rate": 0.37,
        "target_ai_rate": 0.42,
        "mapping_confidence": 0.94,
    },
    {
        "month": "2026-03",
        "team": "Consumer Care",
        "segment": "Home Care",
        "business_unit": "Consumer Support",
        "brand": "Northstar Home",
        "region": "Latin America",
        "coe": "partner",
        "forecast_total": 22400,
        "human_demand": 16352,
        "required_hc": 17.1,
        "current_hc": 15.0,
        "over_under_hc": -2.1,
        "current_ai_rate": 0.27,
        "target_ai_rate": 0.36,
        "mapping_confidence": 0.84,
    },
]

DATA_QUALITY_ISSUES: list[dict[str, Any]] = [
    {
        "issue_id": "DQ-001",
        "severity": "high",
        "issue_type": "capacity_gap",
        "entity": "Specialist Support",
        "month": "2026-02",
        "description": "Required headcount is materially above current staffing for the planned volume.",
        "recommended_action": "Review hiring, overtime, routing, or automation options before publishing the plan.",
    },
    {
        "issue_id": "DQ-002",
        "severity": "medium",
        "issue_type": "automation_gap",
        "entity": "Northstar Home",
        "month": "2026-01",
        "description": "Automation rate is below the target used for planning assumptions.",
        "recommended_action": "Validate containment assumptions and update the scenario if automation delivery moves.",
    },
    {
        "issue_id": "DQ-003",
        "severity": "low",
        "issue_type": "mapping_confidence",
        "entity": "Digital Support",
        "month": "2026-01",
        "description": "Mapping confidence is below the preferred threshold for one allocation route.",
        "recommended_action": "Confirm the route owner before finalizing the allocation.",
    },
]

HIERARCHY = {
    "segments": ["Home Care", "Outdoor", "Everyday Goods"],
    "business_units": ["Consumer Support", "Digital Support", "Specialist Support"],
    "brands": ["Northstar Home", "Bright Kitchen", "Atlas Outdoor", "Urban Bottle"],
    "regions": ["North America", "Europe", "Asia Pacific", "Latin America"],
    "coes": ["internal", "partner", "specialist", "shared"],
    "teams": ["Consumer Care", "Digital Support", "Specialist Support"],
}

CONFIG = {
    "forecast_months": ["2026-01", "2026-02", "2026-03"],
    "default_monthly_hours": 160,
    "default_service_level_target": 0.80,
    "risk_thresholds": {"low": 35, "medium": 65},
    "data_mode": "synthetic",
}


def _copy(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return deepcopy(rows)


def demand_rows() -> list[dict[str, Any]]:
    return _copy(DEMAND_ROWS)


def capacity_rows() -> list[dict[str, Any]]:
    return _copy(CAPACITY_ROWS)


def allocation_rows() -> list[dict[str, Any]]:
    return _copy(ALLOCATION_ROWS)


def automation_gap_rows() -> list[dict[str, Any]]:
    return _copy(AUTOMATION_GAP_ROWS)


def workforce_planning_rows() -> list[dict[str, Any]]:
    return _copy(WORKFORCE_PLANNING_ROWS)


def data_quality_issues() -> list[dict[str, Any]]:
    return _copy(DATA_QUALITY_ISSUES)


def hierarchy() -> dict[str, list[str]]:
    return deepcopy(HIERARCHY)


def config() -> dict[str, Any]:
    return deepcopy(CONFIG)
