# 0007 — Infrastructure Claims Without Infrastructure Capacity (Third Heuristic)

## What we did
Added a third heuristic that detects cases where a startup implies
high operational or infrastructure complexity without visible
infrastructure or DevOps capacity.

This rule surfaces potential reliability and operational risk
before it manifests as outages or firefighting.

## Why we did it this way
Infrastructure risk is often invisible early because systems appear
to work “well enough” until scale or failure conditions are reached.

Public signals frequently imply:
- Reliability
- Platform maturity
- Production readiness

Without corresponding infrastructure capacity, these claims represent
a realistic operational risk.

This heuristic combines:
- High implied technical complexity from website signals
- Absence of infra / DevOps hiring signals

to avoid triggering on simpler products.

## How it works
1. Check for high implied technical complexity
2. Check for zero infrastructure-related roles
3. Emit a finding only when both conditions are met

The rule stays silent for low- or medium-complexity systems.

## What we intentionally did NOT do
- No buzzword matching for “scale” or “uptime”
- No assumption that infra is always required
- No inference about hidden contractors
- No confidence escalation

The rule remains conservative by design.

## How to verify
From project root:

```bash
python -m backend.app.reasoning._test_engine
