# Workforce Intelligence Platform

A public-safe portfolio app for workforce planning, scenario simulation, automation gap analysis, and operational risk scoring.

This repository is intentionally rebuilt with synthetic data. It does not include private source systems, production records, credentials, live deployment files, internal URLs, or internal identifiers.

## What It Shows

- Demand, capacity, allocation, and automation planning views.
- Workforce risk scoring across staffing gaps, automation gaps, volume pressure, and mapping confidence.
- Scenario simulation for forecast, channel mix, handling time, service level, shrinkage, utilization, automation, and staffing assumptions.
- A lightweight React dashboard with metrics, risk actions, scenario compute, and data quality review.
- Sample inputs and expected outputs for reviewers.

## Project Layout

```text
backend/app/          FastAPI application
frontend/src/         React dashboard source
sample_data/          Sanitized sample inputs and expected outputs
tests/                Focused pytest coverage
docs/                 Architecture and sanitization notes
```

## Run The Backend

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
uvicorn app.main:app --reload --app-dir backend
```

Health check:

```bash
curl http://127.0.0.1:8000/health
```

## Run The Frontend

```bash
cd frontend
npm install
npm run dev
```

Open `http://127.0.0.1:5173`.

## Run Tests

```bash
pytest
```

The tests cover risk scoring, scenario validation, scenario compute, API behavior, and a public-safety scan for private identifiers.

## Portfolio Notes

This project is useful as a GitHub portfolio artifact because it demonstrates a complete analytics product pattern: backend services, domain logic, frontend decision support, sample data, documentation, and tests. Everything is synthetic by design.
