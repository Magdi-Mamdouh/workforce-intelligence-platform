# Sanitization Notes

This repository was rebuilt as a public portfolio project rather than exported from an internal application.

Public-safe choices:

- Synthetic names for brands, teams, regions, demand, capacity, and quality checks.
- No production data, consumer records, employee records, credentials, internal IDs, live URLs, or deployment files.
- No generated build assets from the source application.
- No private notebooks or source-system connection logic.
- A test that scans repository text for known private identifiers from the source material.

The goal is to preserve the engineering story while removing any information that could reveal a private operating environment.
