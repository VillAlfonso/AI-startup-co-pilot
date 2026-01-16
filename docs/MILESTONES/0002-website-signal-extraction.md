# 0002 — Website Signal Extraction (Minimal Surface)

## What we did
Implemented deterministic website signal extraction using a minimal scraping surface:
- Homepage
- About page (if present)
- Careers page (if present)

From these pages, the system derives structured `WebsiteSignals`:
- Product type
- Target user
- Messaging maturity
- Implied technical complexity

## Why we did it this way
The purpose of this system is engineering judgment, not web crawling.

Restricting extraction to a small, intentional surface:
- Reduces noise
- Improves reliability
- Keeps rules explainable
- Avoids premature complexity

We intentionally avoided blogs, pricing pages, documentation, and social media.

## How it works
1. Fetch homepage HTML
2. Discover About / Careers links via anchor scanning
3. Extract visible text only (scripts/styles removed)
4. Apply simple keyword-based inference rules
5. Emit a structured `WebsiteSignals` object

No LLMs are used at this stage.

## What we intentionally did NOT do
- No recursive crawling
- No full-site indexing
- No sentiment analysis
- No marketing copy summarization
- No “smart” AI interpretation

These would reduce clarity and increase false confidence.

## How to verify
Run from project root:

```bash
python -m backend.app.extractors._test_extractors
