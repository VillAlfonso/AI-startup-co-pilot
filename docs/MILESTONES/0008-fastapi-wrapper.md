# 0008 — FastAPI Wrapper (Thin API over Reasoning Engine)

## What we did
Wrapped the existing reasoning engine with a minimal FastAPI service.

The API exposes two endpoints:
- `GET /health` for sanity checks
- `POST /analyze` to run the full reasoning pipeline given a startup URL

The API acts purely as a transport layer over deterministic logic.

## Why we did it this way
The system’s value lives in the reasoning engine, not the API.

By keeping the FastAPI layer thin:
- Business logic remains centralized and testable
- The API stays easy to reason about and deploy
- Future interfaces (UI, CLI, batch jobs) can reuse the same engine

This mirrors internal service design at mature engineering organizations.

## How it works
1. Accepts a request containing a startup URL
2. Calls the reasoning engine directly
3. Returns structured output using a strict response schema

The API does not:
- Interpret findings
- Generate advice
- Modify confidence levels

It simply exposes results.

## What we intentionally did NOT do
- No authentication or authorization
- No persistence or databases
- No async refactors
- No background jobs
- No LLM calls

These concerns are explicitly deferred.

## How to verify
From project root:

```bash
uvicorn backend.app.api.main:app --reload
