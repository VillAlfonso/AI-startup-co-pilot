# 0001 — Rule Engine First (Heuristics before scraping)

## What we did
We implemented the first minimal heuristic pipeline:
- A base rule interface (`HeuristicRule`)
- One real rule (`FrontendHeavyHiringRule`)
- A small runner that executes rules and collects Findings
- A manual test script to prove the rule triggers correctly

Files added:
- `backend/app/rules/base.py`
- `backend/app/rules/frontend_heavy_hiring.py`
- `backend/app/rules/runner.py`
- `backend/app/rules/_test_rules.py` (temporary)

## Why we did it this way
This tool’s value is not scraping or UI — it is *structured engineering judgment*.
Building the heuristic engine first enforces the correct architecture:

- **Signals → Rules → Findings** (deterministic)
- LLM is reserved for explanation, not decision
- Rules are testable and reviewable
- Output shape stays stable even as we add more signals later

This prevents the common failure mode:
“Build scraper + LLM wrapper first, then struggle to justify outputs.”

## How it works (high-level)
- `HeuristicRule` defines one method: `evaluate(website_signals, hiring_signals)`.
- A rule returns either:
  - `Finding` (if triggered), or
  - `None` (if not triggered)
- `runner.py` contains a simple `RULES` list and executes each rule.

This is intentionally boring: no plugin loading, no dynamic imports, no frameworks.
Internal tools should start simple and grow only when needed.

## The heuristic we implemented
**Rule:** Many frontend hires + zero backend hires  
**Interpretation:** Potential backend capacity risk

Trigger logic:
- `frontend_roles >= 3`
- `backend_roles == 0`

Finding output:
- title: `Backend capacity risk`
- evidence: counts of FE/BE roles
- implication: likely bottlenecks and rushed APIs
- confidence: `0.7` (rule-level confidence)

## How to verify
From the repo root (with Python available):

```bash
python backend/app/rules/_test_rules.py
