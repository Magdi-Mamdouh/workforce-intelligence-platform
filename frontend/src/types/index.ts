export type RiskLevel = "low" | "medium" | "high";

export interface OverviewMetrics {
  forecast_total: number;
  human_demand: number;
  required_hc: number;
  current_hc: number;
  net_over_under_hc: number;
  average_ai_rate: number;
  high_risk_rows: number;
  open_quality_issues: number;
}

export interface WorkforceRow {
  month: string;
  team: string;
  segment: string;
  business_unit: string;
  brand: string;
  region: string;
  coe: string;
  forecast_total: number;
  human_demand: number;
  required_hc: number;
  current_hc: number;
  over_under_hc: number;
  current_ai_rate: number;
  target_ai_rate: number;
  mapping_confidence: number;
  risk_score: number;
  risk_level: RiskLevel;
  recommendation_text: string;
  recommendation_priority: string;
  recommendation_driver: string;
}

export interface OverviewResponse {
  metrics: OverviewMetrics;
  top_risks: WorkforceRow[];
  data_mode: string;
}

export interface QualityIssue {
  issue_id: string;
  severity: RiskLevel;
  issue_type: string;
  entity: string;
  month?: string;
  description: string;
  recommended_action: string;
}

export interface Scenario {
  id: string;
  name: string;
  base_model_type: string;
  status: string;
  overrides: ScenarioOverride[];
  created_at: string;
  updated_at: string;
}

export interface ScenarioOverride {
  param_name: string;
  param_value: number | string;
  scope_type: string;
  scope_value: string;
}

export interface ScenarioResult {
  scenario_id: string;
  status: string;
  row_count: number;
  duration_ms: number;
  results: WorkforceRow[];
  channel_breakdown: Record<string, Record<string, number>>;
  summary: {
    total_forecast: number;
    total_human_demand: number;
    net_over_under_hc: number;
    high_risk_rows: number;
    average_risk_score: number;
  };
}
