# Startup Intelligence Copilot

## What This Is
An internal-style reasoning system that evaluates early-stage startups
using deterministic heuristics and observable signals.

It produces structured engineering judgment, not scores or predictions.

## Who This Is For
- Founders sanity-checking technical risk
- Early engineers evaluating startup realities
- Investors or advisors wanting a second opinion

## What Problem It Solves
Early-stage decisions are made with incomplete information.
This system surfaces repeatable engineering risk patterns
before they become expensive failures.

## Assumptions
- Public websites and hiring pages reflect real intent
- Heuristics are conservative by design
- Silence is a valid outcome

## What This Is NOT
- Not an AI judge
- Not a scoring system
- Not a prediction engine
- Not a replacement for due diligence

## System Overview
- Next.js frontend for inspection
- FastAPI backend
- Deterministic heuristics
- No LLM-driven decision making

## Reasoning Model (Rules vs AI)
Rules decide whether a concern exists.
AI (if added later) may explain, never decide.

## Tradeoffs
- Favors explainability over coverage
- Accepts false negatives over false confidence
- Avoids complex inference early

## Failure Modes
- Public hiring pages may be incomplete
- Stealth teams may be invisible
- Some risks surface only at scale

## Example Output
(Describe one of your findings in words.)

## How To Run
1. Start backend
2. Start frontend
3. Visit `/analyze`
