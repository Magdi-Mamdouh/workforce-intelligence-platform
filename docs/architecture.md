# Architecture

The project is a compact workforce planning platform with a FastAPI backend and a React dashboard.

## Backend

- `app.main` wires the API, CORS, and health endpoints.
- `app.routers.planning` exposes synthetic demand, capacity, allocation, automation gap, data quality, and enriched workforce planning views.
- `app.routers.scenarios` supports in-memory scenario creation and compute.
- `app.routers.copilot` provides a small rule-based assistant for demo questions.
- `app.services.scenario_compute` applies demand, channel mix, automation, handling time, service level, shrinkage, utilization, and staffing assumptions.
- `app.services.risk` scores staffing, automation, volume pressure, and mapping confidence risk.

## Frontend

The frontend is a Vite React app using Material UI and Recharts. It keeps the first screen focused on operational planning: metrics, team risk, recommended actions, scenario compute, and data quality items.

## Data

All data is synthetic and intentionally small. The files in `sample_data/` mirror the API demo data so reviewers can inspect inputs and expected outputs without connecting to private systems.
