# AI Engineering Lab

Projects from my postgraduate program in Applied AI Engineering (Coders University, 2026). The work covers LLM evaluation, prompt engineering, model selection, AI risk analysis and context engineering.

This repository is the index for all coursework projects. Larger projects have their own repositories, listed under [Featured projects](#featured-projects).

> **Academic work.** These are course projects, not production systems. Company names are fictional unless a project says otherwise. One project describes a real client engagement and is anonymized. Each project README states how its results were produced and what was not done.

## Featured projects

| Project | What it is | Stack |
|---|---|---|
| [llm-lead-qualification-system](https://github.com/rrosano03/llm-lead-qualification-system) | Three-stage prompt pipeline for B2B lead qualification (extract → classify → act). Scoring and routing run in code. Each stage has validation, a repair step and a rule-based fallback, and the pipeline was evaluated with chaos testing and a holdout set. | Python |
| [fintech-ai-support-assistant](https://github.com/rrosano03/fintech-ai-support-assistant) | Command-line customer support assistant for a fictional fintech. It escalates critical cases deterministically before calling the model, masks sensitive data, and runs a structured self-check on every answer. Ships with mocked tests and an LLM-as-judge evaluation. | TypeScript |
| [enterprise-ai-capability-assessment](https://github.com/rrosano03/enterprise-ai-capability-assessment) | AI capability assessment for a fictional e-commerce support team. It decides where AI fits and where it doesn't, compares four models on a small benchmark, maps risks to the NIST AI RMF and lays out a pilot plan. | Analysis |

## Modules

| Module | Focus | Projects |
|---|---|---|
| [M1](modules/m01-ai-solution-assessment/) | AI use-case assessment, model selection, failure-mode analysis | 3 + capstone |
| [M2](modules/m02-prompt-engineering-and-llm-fundamentals/) | Prompt engineering and LLM fundamentals: structured prompts, prompting techniques, pipelines, evaluation | 4 + capstone |
| [M3](modules/m03-context-engineering/) | Context engineering for AI applications | 1 |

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

*Portfolio preparation: this repository was organized, translated into English, documented and audited with AI assistance (Claude), under the author's direction and review. The original submissions and their results were not changed in that process, apart from the redactions each project lists.*

## Author

Raphael Rosano · [github.com/rrosano03](https://github.com/rrosano03)
