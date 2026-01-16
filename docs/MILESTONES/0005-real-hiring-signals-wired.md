# 0005 — Real Hiring Signals Wired into Reasoning Engine

## What we did
Replaced the stubbed hiring signals in the reasoning engine with
real hiring data extracted from the careers page.

The reasoning engine now operates on:
- Real website signals
- Real hiring signals
- Deterministic heuristic rules

This completes the core end-to-end reasoning loop.

## Why we did it this way
Hiring data is a first-class signal for early engineering risk.

By wiring real hiring signals directly into the reasoning engine:
- Heuristics operate on observable organizational structure
- Findings are grounded in public evidence
- The system avoids speculative inference

This mirrors how internal engineering assessments are typically formed.

## How it works
1. Extract website pages (homepage, about, careers)
2. Build `WebsiteSignals` from public copy
3. Build `HiringSignals` from careers page text
4. Execute all heuristic rules
5. Emit zero or more `Finding` objects

No interpretation or explanation is added at this stage.

## What we intentionally did NOT do
- No threshold tuning
- No confidence aggregation
- No hiring normalization
- No API exposure
- No LLM explanations

This step focuses only on correctness of data flow.

## How to verify
From project root:

```bash
python -m backend.app.reasoning._test_engine
