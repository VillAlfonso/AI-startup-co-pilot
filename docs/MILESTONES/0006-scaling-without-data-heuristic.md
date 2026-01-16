# 0006 — Scaling Claims Without Data Capacity (Second Heuristic)

## What we did
Added a second heuristic rule that detects a mismatch between
implied technical complexity and the absence of data-related hiring.

This rule surfaces cases where a startup appears to be building or
operating non-trivial systems without explicit data capacity.

## Why we did it this way
Scaling-related failures often occur not because systems are complex,
but because teams lack visibility into how those systems behave.

Public-facing signals frequently imply:
- Scale
- Optimization
- Infrastructure maturity

Without corresponding data roles, these claims represent a real risk.

This heuristic intentionally combines:
- Website-derived technical complexity
- Hiring-derived organizational capacity

to avoid relying on either signal alone.

## How it works
1. Check website signals for medium or high implied technical complexity
2. Check hiring signals for absence of data-related roles
3. Emit a finding only when both conditions are met

This prevents triggering on early or low-complexity products.

## What we intentionally did NOT do
- No keyword-based “AI/scale” buzzword matching
- No inference of intent or competence
- No assumptions about hidden contractors
- No confidence escalation

The rule remains conservative by design.

## How to verify
From project root:

```bash
python -m backend.app.reasoning._test_engine
