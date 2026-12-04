# LLM context management engine

This project has its own repository: **[llm-context-management-engine](https://github.com/rrosano03/llm-context-management-engine)**

A TypeScript command-line chatbot that stores conversations in SQLite and keeps the context sent to the model within a token budget using four strategies. It ships with 419 offline tests and a small, cost-guarded real-model evaluation added after submission (n=1 per combination, reduced window, full history not run). No embeddings or cross-session memory, not deployed.

| Project facts | |
|---|---|
| Program | Module 3, Course 2 — Context Engineering for AI |
| Scenario | Synthetic data (fictional persona in every fixture and published transcript) |
| How it was run | API (OpenAI) for the post-submission evaluation; tests and the offline benchmark use a simulated model |
| Evidence level | E3 ([definitions](../../../docs/evidence-levels.md)) |
