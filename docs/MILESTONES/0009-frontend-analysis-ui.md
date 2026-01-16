# 0009 — Frontend Analysis UI (Next.js → FastAPI)

## What we did
Added a minimal frontend analysis interface that connects directly
to the FastAPI reasoning service.

The UI allows a user to:
- Input a startup URL
- Trigger analysis via `/analyze`
- Inspect website signals, hiring signals, and findings

The frontend is intentionally simple and inspection-focused.

## Why we did it this way
The goal of the frontend is **legibility**, not persuasion.

By keeping the UI minimal:
- The reasoning remains transparent
- Uncertainty is visible
- Empty results are respected
- The system avoids “AI theater”

This mirrors internal engineering tools rather than customer-facing dashboards.

## How it works
1. User enters a startup URL
2. Frontend sends a POST request to the FastAPI `/analyze` endpoint
3. Results are rendered directly without interpretation or summarization

The frontend does not modify or embellish backend output.

## What we intentionally did NOT do
- No charts or visualizations
- No AI-generated summaries
- No authentication or user accounts
- No caching or persistence
- No frontend-side reasoning

All judgment lives in the backend.

## How to verify
1. Start backend:

uvicorn backend.app.api.main:app --reload

2. Start frontend:

npm run dev

3. Open:

http://localhost:3000/analyze

4. Submit a URL such as:

https://stripe.com