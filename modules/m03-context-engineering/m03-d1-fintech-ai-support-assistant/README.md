# Fintech AI support assistant

This project has its own repository: **[fintech-ai-support-assistant](https://github.com/rrosano03/fintech-ai-support-assistant)**

A TypeScript command-line support assistant for a fictional fintech. Code escalates critical cases before any model call and masks sensitive data, and a structured self-critique call audits every answer. It ships with 16 automated tests (9 integration tests against a local API mock, 7 unit tests) and a stored LLM-judge evaluation (14 cases × 3 runs). No RAG, no fine-tuning, not deployed.

| Project facts | |
|---|---|
| Program | Module 3, Course 1 — Context Engineering for AI |
| Scenario | Fictional scenario (fictional fintech and customer record) |
| How it was run | API (OpenAI) for the evaluation; tests use a local mock with no model |
| Evidence level | E3 ([definitions](../../../docs/evidence-levels.md)) |
