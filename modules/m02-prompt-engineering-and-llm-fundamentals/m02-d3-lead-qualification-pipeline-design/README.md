# Lead qualification pipeline: design specification

A design specification for a four-prompt pipeline that turns a raw B2B lead into a purchase-intent temperature, an evidence-backed profile, a 0–10 score and a next action for sales. It also specifies data contracts, validators and fallbacks for every stage. **Nothing was implemented or run in this project.** A simplified version of this design was implemented and evaluated in the module capstone: [llm-lead-qualification-system](https://github.com/rrosano03/llm-lead-qualification-system).

| Project facts | |
|---|---|
| Course | Module 2, Discipline 3 — Prompt Engineering and LLM Fundamentals |
| Scenario | Fictional scenario: invented leads for a seller of AI customer-service automation to small and medium businesses |
| Work type | Design specification |
| How it was run | Not run |
| Evidence level | E0 — design specification only ([definitions](../../../docs/evidence-levels.md)) |

## Problem

Lead qualification depends on each salesperson's judgment. The design goals are to shorten the time to the first qualified contact, keep sellers on leads that can close, standardize the criteria, and make every score traceable to the field that produced it (original submission, p. 1). Out of scope: automatic messages to leads, external data enrichment, CRM updates without review, and model training or fine-tuning (p. 1).

## Solution

The five design principles (p. 2) are:

1. **One responsibility per prompt.** No prompt both classifies and scores.
2. **Deterministic decisions in code, language in the LLM.** Score bands, SLAs and routing are code rules.
3. **No field without evidence.** Every extracted value carries the literal quote that supports it, or it is null.
4. **Every stage has a fallback** that returns the same schema, marked `fallback_regra`.
5. **Fail safe.** When in doubt, the lead goes to human review and is never dropped silently.

Rejected options: letting the LLM set priority, because equal leads would vary and SLAs would be hard to audit (p. 19); sending the temperature to the extractor, because it could bias extraction, for example by crediting a "decision-maker" with no evidence (p. 11); letting the scorer read the raw text, because the score uses extracted fields only (p. 15).

The document also flags a risk in the required stage order: classification runs before extraction, on raw text. Its mitigations are to limit stage 1 to intent and urgency, check divergence against the score, and plan a test of the reverse order (p. 2).

## Architecture

Redrawn from the original submission (sections 2, 8.1 and 9).

```mermaid
flowchart TD
    IN["Raw lead<br/>message + metadata"] --> S0["Stage 0: validate and normalize<br/>code"]
    S0 -->|"invalid or spam"| X["Discarded<br/>reason logged"]
    S0 -->|"insufficient"| T0["No LLM call<br/>cold, P4, template action"]
    S0 -->|"ok"| S1["Stage 1: temperature<br/>LLM"]
    S1 -->|"literal signals"| S2["Stage 2: BANT and fit fields with evidence<br/>LLM"]
    S2 -->|"extracted profile only"| S3["Stage 3: rubric score 0 to 10<br/>LLM + code reconciliation"]
    S3 --> R["Routing<br/>code: REVISAO, P1 to P4, owner, SLA"]
    S1 -.->|"temperature, divergence check"| R
    R --> S4["Stage 4: next action and opening message<br/>LLM"]
    S4 --> CRM["CRM record<br/>final status and flags"]
    T0 --> CRM
    L["Fallback ladder for every LLM stage<br/>retry, repair, reserve model, rule, human review"] -.- S1 & S2 & S3 & S4
    EX["Unhandled exception in any stage"] --> DLQ["Dead-letter queue<br/>with alert"]
```

All stages read from and write to a single state object, `lead_context`. Each stage adds its own key and never edits another stage's key. Every stage output carries a `_meta` block with origin (`llm`, `llm_reparo`, `llm_modelo_reserva` or `fallback_regra`), prompt version, model, attempts, latency and errors (pp. 4–5).

| Stage | Type | Input contract | Output contract | Specified parameters | Validators |
|---|---|---|---|---|---|
| 0 Validation | Code | raw input | `ok` / `insuficiente` / `invalido` | ≥ 15 useful chars or 2 form fields; > 4,000 chars truncated; 24 h dedupe; spam and injection patterns; PII masking (LGPD) | — (pp. 6–7) |
| 1 Classification | Prompt | message, source | temperature, confidence, ≤ 5 literal signals | temp 0, 400 tokens, 15 s | V1.1–V1.5 (p. 9) |
| 2 Extraction | Prompt | input + stage-1 signals (no temperature) | BANT + fit fields, each `{valor, evidencia}` | temp 0, 900 tokens, 20 s | V2.1–V2.6 (pp. 13–14) |
| 3 Score | Prompt + code | extracted profile + ICP config | 6 criteria + penalty, clamped to 0–10 | temp 0, 600 tokens, 15 s | V3.1–V3.6 (p. 18) |
| Routing | Code | temperature, score, flags | route, owner, SLA, channel | — | — (pp. 19–20) |
| 4 Action | Prompt | diagnosis + route (fixed) | action, ≤ 60-word message, ≤ 3 questions | temp 0.3, 700 tokens, 20 s | V4.1–V4.6 (pp. 21–22) |

**Score rubric** (pp. 15–16). C1 need: 2.5. C2 authority: 2.0. C3 budget: 2.0. C4 timeline: 2.0. C5 ICP fit: 1.0. C6 contactability: 0.5. Penalties are −1.5 for a lost-to-competitor or no-budget objection and −0.5 for no priority, capped at −3. The final score is clamped to 0–10. Code recomputes C2, C3, C4, C6 and the penalty, and the code value wins when it disagrees with the LLM. Only C1 and C5 need judgment, so the specification bounds run-to-run variation at 3.5 points.

**Routing** (pp. 19–20). REVISAO takes precedence: a two-band temperature/score divergence, an injection suspicion on a hot lead, or low confidence with a score of 4–7 sends the lead to a coordinator within 4 business hours.

| Route | Score | Owner | First-contact SLA |
|---|---|---|---|
| P1 | 7.0 or more | Closer | 1 business hour |
| P2 | 5.0 to under 7.0 | SDR | 4 business hours (1 h if the lead is hot) |
| P3 | 3.5 to under 5.0 | SDR | 2 business days |
| P4 | under 3.5 | Marketing nurture | No human contact |

**Reliability** (pp. 23–29). Fallback ladder: up to 2 retries (1 s and 3 s waits), one repair prompt, one call to a reserve model, a deterministic rule, then human review (5 fallback strategies in total). Circuit breaker: if more than 30% of calls fail within 5 minutes, all stages switch to the reserve model, and if that also fails the pipeline runs in rule mode for 10 minutes. Also specified: an idempotency key (`lead_id` plus a hash of the message), a 90 s time budget per lead, a dead-letter queue, 12 error codes (E1–E12) and 9 enumerated paths to a final status.

## Technical skills

- Multi-stage prompt pipeline design with single-responsibility prompts and JSON data contracts
- Output validation design: schema, value domains, and anti-hallucination checks that require literal evidence for every field; prompt-injection mitigation (data isolated in tags, pattern detection, downgrade, review)
- Splitting work between the LLM and code: deterministic rubric criteria and routing, LLM only for interpretation and wording
- Reliability patterns: retry with backoff, repair prompts, reserve model, rule-based fallbacks, circuit breaker, idempotency, dead-letter queue
- Evaluation planning: golden set, per-stage metrics and contract, chaos and adversarial tests

## Results

No model was run, so there are no measured results. The specification includes four illustrative walkthroughs with fictional leads (pp. 30–33). They show the intended behaviour of the design and are not model outputs.

| Lead | Temperature | Score | Route | Path illustrated |
|---|---|---|---|---|
| A: business partner with timeline and approved budget | hot | 9.5 | P1 | Main path |
| B: store manager evaluating options | warm | 5.25 | P2 | JSON repair in stage 2 |
| C: student asking for material | cold | 0.25 | P4 | Nurture, no sales message |
| D: text containing a prompt injection | hot, downgraded to warm | 1.25 | REVISAO | Injection flag overrides P4 |

The rubric sums for all four leads were recomputed from the per-criterion points on pp. 31–33, and all four match.

**Reviewer note (post-hoc).** The per-call timeouts (15 + 20 + 15 + 20 s) add up to 70 s for a single attempt per stage. The document says they keep the pipeline "below ~60 s in the worst case with fallback" (p. 25). The 90 s per-lead budget on the same page is the effective limit. For Lead D, routing uses the original "hot" temperature, before the downgrade, to trigger REVISAO (p. 33).

## How to reproduce

There is nothing to run. The specification contains prompts, schemas and pseudocode, but no code, data or model outputs. The worked rubric sums can be checked by hand against the rubric above.

## Limitations

- The document states these limitations (p. 36): qualification relies only on what the lead wrote, so size and role are often unknown. Rule fallbacks are safe but shallow, and quality drops noticeably above a 5% fallback rate. The examples are fictional, and the rubric weights and targets are starting points to validate with real data.
- Risks named in the document (pp. 35–36) include miscalibrated rubric weights, sellers ignoring the score, personal data sent to an LLM provider, and silent changes in model behaviour.
- No latency, cost or accuracy figure in this document is measured. The cost ceiling is left undefined (p. 34).

## Not implemented

Everything in this project is a proposal; none of it was built or run here.

- The four prompts, validators, orchestrator, fallback ladder, circuit breaker, dead-letter queue and observability dashboard (pp. 8–26).
- The evaluation plan (pp. 33–35). It specifies a golden set of at least 100 anonymized historical leads plus 10 adversarial cases, and these targets: temperature accuracy ≥ 85%, hot-lead recall ≥ 90%, field precision ≥ 95%, hallucination rate ≤ 2%, score SD ≤ 0.3 over 5 runs, route agreement ≥ 80%, fallback rate ≤ 5%, p95 latency ≤ 30 s. It also lists contract, chaos, adversarial, prompt-regression and stage-order tests.
- A 4-week pilot, shadow mode first, then assisted mode (pp. 37–38). A simplified version was later built and evaluated in the [module capstone](https://github.com/rrosano03/llm-lead-qualification-system), not here.

## Source

Original submission: Pipeline de Qualificação de Leads com Prompts, 23 Nov 2026, 38 pages (available on request).

Author: Raphael Rosano
