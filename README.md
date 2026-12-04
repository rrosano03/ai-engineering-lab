# AI Engineering Lab
[![CI](https://github.com/rrosano03/ai-engineering-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/rrosano03/ai-engineering-lab/actions/workflows/ci.yml)

Projects from my postgraduate program in Applied AI Engineering (Coders University, 2026), covering LLM evaluation, prompt engineering, model selection, AI risk analysis and context engineering. This repository is the index for all coursework projects. Larger projects have their own repositories, listed under [Featured projects](#featured-projects).

> **Academic context.** Course projects, not production systems. Company names are fictional unless stated, and one project is an anonymized real-client case. Each project README states how its results were produced and what was not done.

## Featured projects

| Project | What it is | Key result | Stack |
|---|---|---|---|
| [llm-lead-qualification-system](https://github.com/rrosano03/llm-lead-qualification-system) | Three-stage prompt pipeline for B2B lead qualification (extract, classify, act), with scoring and routing in code and a rule-based fallback for each stage. | Correct leads 80.6% → 100% (12 cases × 3 runs); a 6-case holdout (4/6) revealed generalization limitations | Python |
| [fintech-ai-support-assistant](https://github.com/rrosano03/fintech-ai-support-assistant) | Command-line support assistant for a fictional fintech that escalates critical cases in code before any model call and audits every answer with a second model call. | 16/16 offline tests; 39/42 runs passed an LLM-judge evaluation (14 cases × 3 runs) | TypeScript |
| [llm-context-management-engine](https://github.com/rrosano03/llm-context-management-engine) | Command-line chatbot with SQLite session persistence that compares four context strategies: full history, sliding window, token budget and incremental summarization. | 419 offline tests; in a small real-model evaluation (n=1, reduced window, full history not run) summarization kept 7–8/10 user facts vs 2/10 for a sliding window, largely by design, at 14–36% higher calculated cost | TypeScript |
| [enterprise-ai-capability-assessment](https://github.com/rrosano03/enterprise-ai-capability-assessment) | AI capability assessment for a fictional e-commerce support team: where AI fits and where it does not, a four-model test, a NIST AI RMF risk register and a pilot plan. | Hybrid design scored 4.20/5; estimated payback ≈ 6 months on stated assumptions | Analysis |

## Modules

| Module | Focus | Projects |
|---|---|---|
| [M1](modules/m01-ai-solution-assessment/) | AI use-case assessment, model selection, failure-mode analysis | 3 + capstone |
| [M2](modules/m02-prompt-engineering-and-llm-fundamentals/) | Prompt engineering and LLM fundamentals: structured prompts, prompting techniques, pipelines, evaluation | 4 + capstone |
| [M3](modules/m03-context-engineering/) | Context engineering for AI applications | 2 |

More modules will be added as the program goes on.

## How projects are documented

Each project README follows the same order:

1. Problem
2. Solution
3. Architecture
4. Technical skills
5. Results
6. How to reproduce
7. Limitations

A short **Project facts** block at the top of each README says how the work was produced: API calls, agent sessions, web interfaces, or no model runs at all.

- [Evidence levels](docs/evidence-levels.md): how results are classified, from design-only to deployed.
- [Conventions](docs/conventions.md): naming, structure, sources and redaction rules.
- [Templates](docs/templates/): starting points for new projects and modules.

Original submissions (PDF reports) are not published here and are available on request.

**Continuous integration (added after submission, Dec 2026).** GitHub Actions re-runs the M2D4 and M2D2 reproductions and a documentation link check on every push and pull request, offline, with no API key and no model calls. It only verifies: it never regenerates, edits or commits files. Chart images are excluded from the byte comparison because their rendering depends on installed fonts.

*Portfolio preparation: this repository was organized, translated into English, documented and audited with AI assistance (Claude), under the author's direction and review. The original submissions and their results were not changed in that process, apart from the redactions each project lists. The portfolio version of [llm-context-management-engine](https://github.com/rrosano03/llm-context-management-engine) includes substantial post-submission engineering improvements, corrections to the original evaluation methodology, and additional real-model experiments conducted with AI-assisted development. See the project README for the distinction between the original submission and the portfolio version.*

## What I learned across projects

- **Reported numbers should be recomputed from stored data before publishing.** Post-hoc checks found small mismatches in several projects, for example degraded-mode temperature accuracy reported as 8/12 but regenerated as 9/12 in the lead-qualification capstone, and 12 runs stated but 11 documented in the enterprise assessment.

## Not implemented

Each project README lists its own gaps. At portfolio level:

- **No deployment.** None of the coursework systems was deployed or used with real customers. The one real-client case (M1D1) is an after-the-fact assessment of an assistant that, according to the client, runs in its operation. It includes no logs, metrics or code.
- **Fintech assistant scope.** No RAG, no fine-tuning, no tool use or agent loop, and no persistence.
- **Context-management engine scope.** No embeddings or cross-session long-term memory, no exact tokenizer and no authentication. Its real-model evaluation is a single run per combination with no human reviewer.
- **Lead-qualification model runs.** The outputs came from isolated Claude Haiku instances in agent sessions, not from API calls, and sampling temperature was not controlled.
- **Enterprise model test.** The four-model behavior test was run manually in consumer web interfaces with no API calls, and the model answers were not saved.
- **Design-only projects.** The enterprise assessment, the M1D4 legal-assistant analysis and the M2D3 pipeline design are proposals. The systems, controls and pilots they describe were not built.
- **Original submissions.** The PDF reports are not published.

## Author

Raphael Rosano · [github.com/rrosano03](https://github.com/rrosano03)
