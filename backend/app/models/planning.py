from pydantic import BaseModel


class DemandRow(BaseModel):
    month: str
    segment: str
    business_unit: str
    brand: str
    region: str
    forecast_total: int
    ai_handled: int
    human_demand: int
    ai_rate: float


class CapacityRow(BaseModel):
    month: str
    team: str
    region: str
    coe: str
    current_hc: float
    required_hc: float
    capacity_contacts: int
    shrinkage_rate: float
    utilization_rate: float


class AllocationRow(BaseModel):
    month: str
    brand: str
    region: str
    coe: str
    forecast_total: int
    allocated_contacts: int
    calls: int
    emails: int
    chats: int
    social: int
    allocation_method: str


class AutomationGapRow(BaseModel):
    month: str
    brand: str
    region: str
    current_ai_rate: float
    target_ai_rate: float
    automation_gap_contacts: int
    priority: str


class WorkforcePlanningRow(BaseModel):
    month: str
    team: str
    region: str
    coe: str
    forecast_total: int
    human_demand: int
    required_hc: float
    current_hc: float
    over_under_hc: float
    current_ai_rate: float
    target_ai_rate: float
    mapping_confidence: float
    risk_score: float
    risk_level: str
    recommendation_text: str
    recommendation_priority: str
    recommendation_driver: str


class DataQualityIssue(BaseModel):
    issue_id: str
    severity: str
    issue_type: str
    entity: str
    month: str | None = None
    description: str
    recommended_action: str


class DataQualitySummary(BaseModel):
    total_issues: int
    high_issues: int
    medium_issues: int
    low_issues: int
    avg_quality_score: float
    avg_completeness_pct: float
