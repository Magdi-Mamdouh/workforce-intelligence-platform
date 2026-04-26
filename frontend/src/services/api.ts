import type { OverviewResponse, QualityIssue, Scenario, ScenarioResult, WorkforceRow } from "../types";

const API_BASE = import.meta.env.VITE_API_BASE_URL ?? "http://127.0.0.1:8000/api/v1";

async function getJson<T>(path: string): Promise<T> {
  const response = await fetch(`${API_BASE}${path}`);
  if (!response.ok) {
    throw new Error(`Request failed: ${response.status}`);
  }
  return response.json();
}

async function postJson<T>(path: string, body: unknown): Promise<T> {
  const response = await fetch(`${API_BASE}${path}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  if (!response.ok) {
    throw new Error(`Request failed: ${response.status}`);
  }
  return response.json();
}

export const api = {
  overview: () => getJson<OverviewResponse>("/planning/overview"),
  workforcePlanning: () => getJson<WorkforceRow[]>("/planning/workforce-planning"),
  qualityIssues: () => getJson<QualityIssue[]>("/planning/data-quality/issues"),
  scenarios: () => getJson<Scenario[]>("/scenarios"),
  computeScenario: (scenarioId: string) => postJson<ScenarioResult>(`/scenarios/${scenarioId}/compute`, {}),
};
