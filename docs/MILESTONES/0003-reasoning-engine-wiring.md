# 0003 — Reasoning Engine Wiring (Signals → Rules → Findings)

## What we did
Implemented an explicit reasoning engine that wires together:
- Website signal extraction
- Heuristic rule execution
- Structured findings output

This establishes a complete end-to-end reasoning pipeline driven by deterministic inputs.

## Why we did it this way
The core value of this system is not scraping or UI, but **structured engineering judgment**.

By introducing a dedicated reasoning engine:
- Signal extraction remains isolated
- Heuristics remain deterministic and reviewable
- API and frontend layers stay thin
- LLMs (later) can only explain, not decide

This mirrors how internal decision systems are typically structured.

## How it works
1. Accepts a startup URL
2. Extracts minimal website signals (homepage/about/careers)
3. Builds a `WebsiteSignals` object
4. Constructs a temporary `HiringSignals` stub
5. Executes all heuristic rules via the rule runner
6. Collects any emitted `Finding` objects

The engine returns raw signals and findings without interpretation.

## What we intentionally did NOT do
- No FastAPI wiring yet
- No hiring signal parsing
- No confidence aggregation
- No LLM involvement
- No scoring or ranking

This step focuses purely on **data flow correctness**.

## How to verify
From project root:

```bash
python -m backend.app.reasoning._test_engine
