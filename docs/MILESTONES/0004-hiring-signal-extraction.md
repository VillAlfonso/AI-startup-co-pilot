# 0004 — Hiring Signal Extraction (Careers → Org Signals)

## What we did
Implemented deterministic hiring signal extraction from the careers page.

The system parses visible job-related text and derives a structured
`HiringSignals` object, including:
- Frontend, backend, data, infra, and product role counts
- Notable hiring patterns expressed as plain strings

## Why we did it this way
Hiring pages often reveal organizational stress earlier than product metrics.

We intentionally chose:
- Regex-based role matching
- Overcounting over undercounting
- Explicit, reviewable patterns

This favors transparency and debuggability over precision.

## How it works
1. Read careers page text (if present)
2. Match role-related keywords using predefined regex patterns
3. Count occurrences per role category
4. Emit notable patterns based on simple thresholds

No inference is performed beyond observable text.

## What we intentionally did NOT do
- No LinkedIn or external data sources
- No seniority normalization
- No title standardization
- No ML or LLM-based parsing

These would introduce false confidence and complexity too early.

## How to verify
From project root:

```bash
python -m backend.app.extractors._test_hiring
