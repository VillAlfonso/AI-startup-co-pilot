# 0010 — LLM Explanation Layer (Stubbed)

## What we did
Introduced an explanation layer that converts deterministic findings
into human-readable text without using an external LLM.

The interface matches a real LLM-backed implementation but is
intentionally stubbed.

## Why this exists
- Preserve system boundaries
- Avoid blocking on credentials
- Keep judgment deterministic
- Make AI usage explicit and optional

## What this layer does
- Explains existing findings
- References evidence directly
- Adds no new conclusions

## What this layer does NOT do
- Does not decide
- Does not infer new risks
- Does not modify confidence
- Does not simulate AI authority

## Future work
A real LLM can replace the stub implementation
without changing callers or API contracts.
