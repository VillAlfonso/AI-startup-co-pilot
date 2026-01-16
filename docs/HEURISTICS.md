# Heuristics

This document explains how and why heuristic rules are used in
Startup Intelligence Copilot.

The goal of heuristics in this system is **early engineering judgment**,
not prediction, scoring, or evaluation.

---

## Why heuristics exist

Early-stage startups operate with incomplete information.
However, certain **patterns repeat** across companies:

- Hiring imbalances
- Overstated technical claims
- Mismatches between product ambition and team composition

Heuristics encode these patterns in a deterministic, reviewable way.

Rules are intentionally:
- Conservative
- Explainable
- Based only on observable signals

False negatives are preferred over false confidence.

---

## Rules vs AI

This system follows a strict separation:

**Rules decide. AI explains.**

- Heuristics determine *whether* a concern exists
- LLMs may help explain *why* it matters or *how* to communicate it

LLMs never:
- Trigger findings
- Assign confidence
- Override rules

This prevents hallucinated authority.

---

## Rule structure

Each heuristic rule:
- Observes website and hiring signals
- Applies explicit conditions
- Emits a `Finding` or remains silent

Rules do not:
- Guess intent
- Infer competence
- Judge team quality

They only surface **risk patterns**.

---

## Example heuristic

### Frontend-heavy hiring

**Observation**
- Multiple frontend roles
- No backend roles

**Interpretation**
- Delivery capacity may become unbalanced
- Backend systems may become bottlenecks
- APIs may be rushed or under-designed

**Why this matters**
Frontend velocity without backend support often leads to:
- Feature blockage
- Increased tech debt
- Rewrites under pressure

**Confidence**
Set to `0.7` to reflect:
- Strong historical pattern
- But incomplete hiring visibility

---

## When heuristics should stay silent

A rule must not trigger if:
- Required signals are missing
- Thresholds are not met
- Evidence is ambiguous

Silence is a valid and expected outcome.

---

## Adding new heuristics

New rules should:
- Be narrow in scope
- Have explicit thresholds
- Be justified in writing
- Include a conservative confidence value

If a rule cannot be explained in this document,
it does not belong in the system.

---

## Limitations

Heuristics cannot account for:
- Stealth hiring
- Contractors not listed publicly
- Misleading job titles

These limitations are surfaced as caveats in output.

---

## Design philosophy

This system is designed to feel like:
- An internal engineering memo
- A pre-mortem
- A structured second opinion

Not a dashboard.
Not a score.
Not a verdict.
