# LLM lead qualification system

This project has its own repository: **[llm-lead-qualification-system](https://github.com/rrosano03/llm-lead-qualification-system)**

A three-stage prompt pipeline (extract → classify → act) for B2B leads. Scoring and routing run in code, and every LLM stage has validation, a repair attempt and a rule-based fallback. Two prompt versions were evaluated against an answer key, with fault-injection testing and a holdout set that revealed generalization limitations in v2. It implements a simplified version of the [D3 design](../m02-d3-lead-qualification-pipeline-design/) and extends the [D4 evaluation approach](../m02-d4-prompt-evaluation-framework/).

| Project facts | |
|---|---|
| Program | Module 2, Capstone — Prompt Engineering and LLM Fundamentals |
| Scenario | Fictional company; test messages written for the exercise |
| How it was run | Agent session (isolated Claude Haiku instances; metrics recomputable offline) |
| Evidence level | E3 ([definitions](../../../docs/evidence-levels.md)) |
