# Prompting technique comparison for sales analytics

A controlled experiment that compares prompting techniques for generating sales insights. The data is a synthetic retail dataset with 7 planted patterns that serve as an answer key, and a blind LLM judge scores every response against that key.

| Project facts | |
|---|---|
| Program | Module 2, Course 2 — Prompt Engineering and LLM Fundamentals |
| Scenario | Synthetic data: a fictional electronics retail chain with 15 stores in 5 regions and 11,158 transactions in 2025 |
| Work type | Prompt technique experiment with blind LLM-judge evaluation |
| How it was run | Agent session: Claude Sonnet 5.5, November 2026 (original submission, p. 1, p. 16) |
| Evidence level | E3 ([definitions](../../../docs/evidence-levels.md)) |

## Problem

A retail chain wants an LLM to turn its sales data into strategic insights, but early tests gave shallow answers ("sales went up") and different conclusions on each run (original submission, p. 3). The questions were whether prompting techniques make the analysis deeper and more reliable, on which dimensions, and at what cost. Without ground truth you cannot tell whether an insight is correct or only sounds plausible.

## Solution

Only the prompting technique changes. The model, data, business question and rubric stay fixed (p. 3).

- **Planted answer key.** A seeded generator (`scripts/gerar_dataset.py`, seed 42) plants 7 patterns: seasonality in 3 categories, one store's local decline, a shift from credit card to Pix, a Black Friday volume/price effect, and a **trap**. In the trap, the Southeast region leads total revenue but is last in revenue per store. The submission also lists what was *not* planted, which helps catch hallucinations. A separate script recomputes each pattern's evidence from the raw CSV (`scripts/verificar_gabarito.py`, `gabarito/`).
- **Code aggregates, the LLM interprets.** The raw CSV has about 1 million characters, so it is not sent to the model. The code reduces it to 8 standard retail tables (4,580 tokens with the cl100k tokenizer), and every prompt gets the same tables (`dados/pacote_dados_llm.md`, `avaliacao/tamanho_prompts.csv`). Sending raw rows was rejected because of cost and because LLMs do not sum thousands of rows reliably (p. 4).
- **Four prompts** (`prompts/`; the exact texts sent, with the data, are in `prompts/finais/`):
  - **P0**: a one-line question, as the baseline.
  - **P1**: chain-of-thought in 5 fixed steps. One step asks a generic "is this comparison fair?" question that does not name the trap.
  - **P2**: few-shot. The 3 examples come from another domain (a building-materials chain), so they teach the Insight / Evidence / Hypothesis / Action / Confidence format without leaking any planted pattern.
  - **P3**: combines the P1 steps, the P2 examples and a same-turn self-critique checklist (p. 7–8).
- **Repetition and blinding.** Each prompt was run 3 times in isolated sessions, and the answer key was removed from the environment during the runs. The responses were anonymized as R01–R08 and shuffled (`avaliacao/mapa_anonimizacao.json`). An LLM judge then scored them with a fixed rubric and the answer key, and checked every cited number against the tables with a ±10% tolerance (`avaliacao/rubrica_avaliacao.md`; p. 3, p. 9).

## Architecture

Drawn for this README from the pipeline table in the original submission (p. 3) and the scripts.

```mermaid
flowchart LR
  G["gerar_dataset.py<br/>seed 42"] --> CSV[("vendas_2025.csv<br/>11,158 rows")]
  CSV --> V["verificar_gabarito.py"] --> K[("gabarito/<br/>answer key")]
  CSV --> A["montar_pacote_llm.py"] --> PK[("pacote_dados_llm.md<br/>8 tables")]
  PK --> F["montar_prompts_finais.py"] --> PF[("prompts/finais/<br/>P0–P3")]
  PF --> S["Agent sessions<br/>Claude Sonnet 5.5<br/>3 runs per prompt"] --> O[("outputs/")]
  O --> AN["Anonymize + shuffle"] --> J["LLM judge<br/>rubric + answer key + tables"]
  K --> J
  J --> JS[("avaliacao_juiz.json")] --> R["analisar_resultados.py"] --> M[("scores, consistency,<br/>cost CSVs + charts 06–08")]
```

## Technical skills

- Controlled prompt-experiment design: a single changed variable, planted ground truth that includes an adversarial trap, and negative controls (patterns that were not planted).
- Synthetic data generation: Poisson demand with multiplicative seasonal, regional and store effects (numpy), seeded so the data can be regenerated.
- Deterministic pre-aggregation that keeps arithmetic out of the LLM, with the input context held at about 4.6k tokens.
- Few-shot examples taken from another domain, so they teach format and rigor without leaking the answer.
- LLM-as-judge with an anonymization map, a fixed rubric, numeric tolerance checks and a typed list of errors.
- Run-to-run consistency metric, and token and cost estimation with a proxy tokenizer.

## Results

4 prompts × 3 runs gave 12 planned runs, of which **8 produced responses**: P0 3, P2 3 and P3 2. The provider's filter (`reasoning_extraction`) blocked all 3 P1 runs and P3's third run before any response was produced (p. 9; `outputs/P1_STATUS_BLOQUEADO.md`). All runs used one model. The quality index is the mean of three 1–5 scores: depth, actionability, and fact-vs-hypothesis separation (p. 9).

| Metric | P0 no technique | P2 few-shot | P3 combined | Source |
|---|---|---|---|---|
| Runs scored | 3 | 3 | 2 | `avaliacao/resumo_por_tecnica.csv` |
| Answer-key detection (max 7) | 6.83 | 7.00 | 7.00 | same; p. 10 |
| Depth / actionability / fact vs hypothesis | 4.0 / 3.0 / 3.67 | 4.0 / 4.33 / 4.67 | 5.0 / 5.0 / 5.0 | same; p. 10 |
| **Quality index (1–5)** | **3.56** | **4.33 (+22%)** | **5.00 (+40%)** | same; p. 10 |
| Factual errors per response (mean) | 1.0 | 1.33 | 1.0 | same; `avaliacao/avaliacao_juiz.md` |
| Run-to-run agreement (7 patterns) | 85.7% | 100% | 100% (2 runs) | `avaliacao/consistencia.csv` |
| Mean output tokens (cl100k proxy) | 2,114 | 2,795 | 7,164 | `avaliacao/resumo_por_tecnica.csv` |
| **Estimated** cost per response (US$) | 0.030 | 0.038 | 0.083 | same; p. 10, p. 12 |

The costs are **estimates**. `scripts/analisar_resultados.py` counts tokens with tiktoken `cl100k_base`, which is not the model's own tokenizer, and multiplies them by list prices of US$ 2 per million input tokens and US$ 10 per million output tokens, as stated in the submission (p. 10). The runs were agent sessions, so these are not billed costs.

**Findings**
1. **Ceiling effect on detection.** Even P0 found 6.83 of the 7 patterns, and all 8 responses normalized revenue per store, so none fell for the trap (p. 13–14; `avaliacao/avaliacao_juiz.md`). The techniques changed how findings were delivered, not what was found.
2. **Few-shot gave the most gain per dollar:** +22% quality for +26% estimated cost. The combined prompt reached +40% at 2.7× the cost (p. 15; `avaliacao/resumo_por_tecnica.csv`).
3. **Same-turn self-critique looked staged.** P3 run 1 had already normalized per store in Part A. Even so, its Part B draft called the Southeast "the best region" and blamed competitors for Curitiba's decline, and Part C then corrected both. The blind judge noted that the draft contained "erros graves de propósito" ("serious errors on purpose") (`avaliacao/avaliacao_juiz.json`, R03; p. 13). The submission recommends running the critique as a separate call.
4. **Asking the model to show its reasoning was blocked** in 4 of 6 attempts, so chain-of-thought was measured only inside P3 (p. 9, p. 13–14).
5. **No technique removed small numeric errors** (about 1 per response). The most common was a range that ignored November, such as the Notebook price (p. 11; `avaliacao/avaliacao_juiz.md`).

**Author's note (post-hoc).** While preparing this portfolio, the numbers were checked twice. First, an independent recount with the Python standard library, starting from `avaliacao_juiz.json` and `mapa_anonimizacao.json`, matched the stored CSVs and the report. Second, the six submitted scripts were run unchanged on a copy (see [How to reproduce](#how-to-reproduce)), and every data file they regenerate, output-token counts included, is byte-identical to the submission. The report rounds the air-conditioner summer average to 239 units/month (p. 5), while the stored answer key has 238.3. This is a rounding difference and does not affect any score.

## How to reproduce

**Reproducing the dataset and metrics from stored outputs (offline after setup).** The submission specifies Python 3.11+ (p. 17). `artifacts/requirements.txt` pins the versions tested for this portfolio. Run from `artifacts/`:

```bash
python scripts/gerar_dataset.py          # numpy, pandas      -> dados/vendas_2025.csv
python scripts/montar_pacote_llm.py      # pandas, tabulate   -> dados/pacote_dados_llm.md
python scripts/verificar_gabarito.py     # pandas             -> gabarito/
python scripts/montar_prompts_finais.py  # tiktoken           -> prompts/finais/, avaliacao/tamanho_prompts.csv
python scripts/graficos_dataset.py       # pandas, matplotlib -> graficos/01–05
cd scripts && python analisar_resultados.py   # pandas, tiktoken, matplotlib -> avaliacao/*.csv, graficos/06–08
```

The scripts overwrite the stored files in place, so run them on a copy and diff the results. To recompute only the scores, consistency and cost from the stored judge output, run just `analisar_resultados.py`. Note that tiktoken downloads the `cl100k_base` file on first use.

Since Dec 2026 (added after submission), [GitHub Actions](../../../.github/workflows/ci.yml) re-runs these commands on every push and compares the regenerated data files with the committed ones; the chart images are not compared, because their rendering depends on installed fonts.

**Verified on 2 Dec 2026** in an isolated virtual environment (Python 3.12.13, macOS arm64, the versions in `requirements.txt`), on a copy of `artifacts/`. All six scripts ran without errors.
- **Byte-identical to the submission:** the 11,158-row dataset (seed 42), the answer key, the LLM data pack, the four final prompts and every CSV in `avaliacao/`. That includes the scores, consistency, token counts and estimated costs.
- **Charts:** the eight PNGs show the same data, but they are not byte-identical. The style script uses the Inter font when it is installed and falls back to DejaVu Sans otherwise, so the text renders differently.

**Reproducing the model inferences: not possible offline.** The 8 responses and the judge scores came from agent sessions with Claude Sonnet 5.5. The environment added its own system context, and the sampling parameters were not controlled. The exact inputs are in `prompts/finais/`, but rerunning them would produce new, post-submission outputs rather than these. The judge also ran in the agent environment, which is why the rubric writes to sandbox paths (`/home/claude/juiz/`).

## Limitations

- Chain-of-thought alone was not measured, because all 3 P1 runs were blocked (p. 16).
- The sample is small: 2–3 runs per technique, so the differences are indicative, not statistically significant. P3's 100% agreement rests on only 2 runs (p. 10, p. 16).
- A single strong model was used, which produced the ceiling effect, and the results may not transfer to smaller models. The data is clean and synthetic (p. 16).
- The judge is also an LLM, and the submission does not name its model. Blinding was partial, since P3 is recognizable by its length and its self-critique section. The judge found an error in the answer key (November revenue +73.6% instead of +66%), which was corrected without changing any score (p. 16).
- Wall-clock times (≈2.3 / 2.8 / 6.5 min, p. 12) include agent-environment overhead and are not API latency. Costs are proxy-tokenizer estimates.

## Not implemented

- The proposed pipeline from the submission (p. 15): code aggregation, a few-shot prompt with JSON output, automatic checks of cited numbers (flagging >5% divergence), a second-call "skeptical reviewer" for board reports, and human approval of high-impact actions.
- Running P1 on another model (`outputs/P1_STATUS_BLOQUEADO.md`), 10 or more runs per technique, and tests on raw or messy data or with a smaller model (p. 13, p. 16).

## Source

Original submission: *Sistema de Análise de Dados de Vendas com IA*, Micro-Capstone M2D2 report (17 pages, Portuguese) and ZIP package, November 2026 (available on request). The files in [`artifacts/`](artifacts/) are the submitted files, in Portuguese and unchanged. See [`artifacts/REDACTIONS.md`](artifacts/REDACTIONS.md).

Author: Raphael Rosano
