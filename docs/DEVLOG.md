# Dev Log — Startup Intelligence Copilot

This is an append-only log of what changed, why it changed, and what was verified.

## Log format
- Date:
- Step:
- What changed:
- Why:
- How to verify:
- Notes / gotchas:

## 2026-01-15
- Step: Heuristic Engine Proven
- What changed: First heuristic rule executed successfully with clean package imports.
- Why: Establish deterministic reasoning before scraping or LLM usage.
- How to verify: `python -m backend.app.rules._test_rules`
- Notes: Import path discipline enforced (`backend.*`).

## 2026-01-15
- Step: 0002 — Website Signal Extraction
- What changed: Added minimal website scraping and signal inference.
- Why: Provide deterministic inputs for heuristic reasoning.
- How to verify: `python -m backend.app.extractors._test_extractors`
- Notes: Intentionally avoided crawling and LLM usage.

## 2026-01-15
- Step: 0003 — Reasoning Engine Wiring
- What changed: Connected website signal extraction to heuristic rule execution via a dedicated reasoning engine.
- Why: Prove end-to-end deterministic reasoning before adding APIs or LLMs.
- How to verify: `python -m backend.app.reasoning._test_engine`
- Notes: Hiring signals stubbed intentionally; silence is valid output.


## 2026-01-15
- Step: 0004 — Hiring Signal Extraction
- What changed: Added deterministic parsing of careers pages into HiringSignals.
- Why: Surface organizational imbalances as first-class inputs to heuristics.
- How to verify: `python -m backend.app.extractors._test_hiring`
- Notes: Regex-based, conservative counts; external data intentionally excluded.


## 2026-01-15
- Step: 0005 — Real Hiring Signals Wired
- What changed: Replaced stubbed hiring data with real careers-page extraction in the reasoning engine.
- Why: Ensure heuristics operate on real organizational signals.
- How to verify: `python -m backend.app.reasoning._test_engine`
- Notes: Silence (no findings) is a valid and expected outcome.


## 2026-01-15
- Step: 0006 — Second Heuristic Added
- What changed: Added a rule detecting scaling claims without corresponding data capacity.
- Why: Surface observability and decision-making risks in non-trivial systems.
- How to verify: `python -m backend.app.reasoning._test_engine`
- Notes: Rule combines website complexity signals with hiring data; conservative by design.

## 2026-01-15
- Step: 0007 — Infrastructure Capacity Heuristic
- What changed: Added a rule detecting high infrastructure complexity without infra hiring.
- Why: Surface operational and reliability risk in complex systems.
- How to verify: `python -m backend.app.reasoning._test_engine`
- Notes: Rule triggers only for high-complexity systems; conservative confidence.

## 2026-01-15
- Step: 0008 — FastAPI Wrapper
- What changed: Exposed the reasoning engine via a minimal FastAPI service.
- Why: Provide a stable, deployable interface without polluting core logic.
- How to verify: `uvicorn backend.app.api.main:app --reload` and test `/analyze` via Swagger.
- Notes: API layer is intentionally thin; engine remains the source of truth.

## 2026-01-15
- Step: 0009 — Frontend Analysis UI
- What changed: Added a Next.js analysis page that calls the FastAPI `/analyze` endpoint.
- Why: Make deterministic reasoning inspectable via a simple UI.
- How to verify: Run backend and frontend, then test via `/analyze` page.
- Notes: UI is intentionally minimal; frontend performs no interpretation.

## 2026-01-15
- Step: 0010 — LLM Explanation Layer (Stubbed)
- What changed: Added an explanation boundary with a deterministic stub implementation.
- Why: Preserve AI system architecture without introducing external dependencies.
- How to verify: Run `_test_explain` or call `/analyze` and inspect `explanations`.
- Notes: LLM usage is explicit, optional, and downstream of deterministic reasoning.

## 2026-01-15
- Step: 0011 — End-to-End Analysis UI
- What changed: Completed full URL → signal → rule → finding → explanation → UI pipeline.
- Why: Make deterministic engineering judgment inspectable by humans.
- How to verify: Run backend and frontend, submit a startup URL via /analyze.
- Notes: Explanation layer is stubbed; AI remains explicitly non-authoritative.
