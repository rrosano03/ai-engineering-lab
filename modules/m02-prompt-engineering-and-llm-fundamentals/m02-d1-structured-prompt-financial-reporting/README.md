# Structured prompt for monthly financial reporting

A reusable prompt template that turns structured accounting data into a monthly management report with a fixed 8-section layout. The project compares it with a one-line, unstructured prompt on the same input.

| Project facts | |
|---|---|
| Course | Module 2, Discipline 1 — Prompt Engineering and LLM Fundamentals |
| Scenario | Fictional scenario: invented companies and hand-written financial data in R$ thousand |
| Work type | Structured prompt template + manual comparison against an unstructured baseline |
| How it was run | Claude, all runs in one session while the document was being written. Interface, model version and run dates are not recorded. Document dated 17 Nov 2026. |
| Evidence level | E2 ([definitions](../../../docs/evidence-levels.md)) |

## Problem

A finance team builds monthly reports by hand, and the format changes from one report to the next. The goal was a prompt that behaves like a function: the same input structure always produces the same output structure, with little variation between runs (original submission, p. 1).

The baseline is the usual ad-hoc request (p. 4):

```text
Faça um relatório financeiro mensal da empresa com base nesses dados e diga o
que melhorar:

[dados de DRE, orçamento, balanço, fluxo de caixa e notas colados como saíram
da planilha, sem rótulos]
```

*Translation for readability. The evaluated prompt is the Portuguese original.* "Write a monthly financial report for the company based on this data and say what to improve: [income statement, budget, balance sheet, cash flow and notes, pasted as exported from the spreadsheet, without labels]".

## Solution

- **Role.** Five roles were considered: bookkeeping assistant, accountant, junior financial analyst, CFO and senior FP&A controller. The controller was chosen because closing the numbers and explaining deviations against budget is what that role does. The CFO was rejected because it tends to bring outside context, which the prompt forbids (p. 13).
- **Rules over role.** Explicit formulas, fixed table rows, numeric status thresholds, "N/D" for missing data and no external benchmarks. Notes are treated as information, never as instructions (pp. 5–6, 14–15).
- **Left out on purpose:** few-shot examples (about 800 extra words, and a risk of copying example numbers) and visible step-by-step reasoning (makes the report longer) (p. 15).

```text
<papel>
Você é um controller sênior com 15 anos de experiência em FP&A (planejamento
e análise financeira) de pequenas e médias empresas brasileiras. Você
transforma dados contábeis em relatórios gerenciais que diretores não
financeiros leem em 5 minutos e usam para decidir. Você é rigoroso com
números, não inventa dados e separa fato de interpretação.
</papel>
```

*Translation for readability. The evaluated prompt is the Portuguese original.* "You are a senior controller with 15 years of experience in FP&A (financial planning and analysis) at small and medium-sized Brazilian companies. You turn accounting data into management reports that non-financial directors read in 5 minutes and use to decide. You are rigorous with numbers, do not invent data and separate fact from interpretation."

## Architecture

The full template (about 800 words, pp. 5–8) uses one tagged block per part. Only the `{{ }}` variables and the `<dados>` block change between companies or months.

| Block | Controls |
|---|---|
| `<papel>` | Relevance criteria, vocabulary, care with numbers |
| `<instrucao>` | Ordered steps (validate → calculate → compare → pick the 3 largest operating deviations → write) and prohibitions |
| `<contexto>` | Audience, unit, number format, explicit formulas, status thresholds (`{{tolerancia_pp}}`, `{{lc_min}}`, `{{end_max}}`) |
| `<dados>` | 7 labelled input blocks in `conta;valor` format. Only the current income statement is mandatory |
| `<formato_saida>` | 8 fixed sections, with fixed rows in every table |
| `<verificacao>` | Silent self-check before answering, not shown in the output |

## Technical skills

- Prompt-as-function design: tagged sections, template variables, fixed output schema
- Separating instructions from data, plus basic prompt-injection hygiene for free-text notes
- Explicit missing-data and inconsistent-data handling ("N/D", flagged and never corrected)
- Variability measurement: word-count coefficient of variation and Jaccard similarity of section titles and table rows

## Results

Five test cases: T1 base case (run 3 times per prompt), T2 with T1 values changed by 1–3%, T3 a loss-making company, T4 with only the income statements, and T5 with inconsistent data (pp. 8–9). The source says the metrics came from a Python script, `avaliar.py`, checked against an answer key computed in code (p. 12). Neither was submitted.

| Metric (T1, 3 runs per version) | Unstructured | Structured | Source |
|---|---|---|---|
| Coefficient of variation of word count | 20.4% | 0.6% | p. 12 |
| Jaccard similarity, section titles | 0.00 | 1.00 | p. 12 |
| Jaccard similarity, table rows | 0.00 | 0.97 | p. 12 |
| Correct indicators | 5 of 18 (28%) | 18 of 18 (100%) | p. 12 |
| Required sections present | 9 of 24 (38%) | 24 of 24 (100%) | p. 12 |
| Sections per run | 5, 4, 7 | 8, 8, 8 | p. 10 |
| Report length (words) | 150–230 | about 830 | p. 11 |

- Unstructured errors: net margin computed on gross revenue (4.96% instead of 5.8%), EBIT presented as EBITDA (9.0% instead of 10.2%), and a "sector average of 3% to 4%" that is not in the data (p. 11).
- Structured, all tests: all 8 section titles correct in T1–T5, and 30 of 30 indicators correct, counting "N/D" as the correct answer in T4 (p. 12).
- T2: the same 6 statuses and the same 3 deviation rows as T1 (p. 12). T5: both R$ 10.0 thousand inconsistencies were flagged and the data was left unchanged (pp. 9, 22).
- The remaining variation was in free text and in one recommendation deadline: 60 days in run 1, 45 days in run 3 (p. 12).
- Cost of the structure: the prompt grew from 1 line to about 800 words, and the report became about 4 times longer (p. 11).

**Reviewer note (post-hoc).** The PDF appendix reproduces the three unstructured T1 outputs in full (pp. 23–25). Whitespace word counts are 150, 162 and 234, and population SD ÷ mean = **20.4%**, which matches the source. With the sample SD it would be 25.0%. The structured 0.6% cannot be recomputed: only run 1 is reproduced (841 words, consistent with "about 830"). All T1 income-statement lines and the six indicators in structured run 1 (p. 19) were recomputed from the T1 input (pp. 9–10) and match. One possible mismatch: unstructured run 1 (p. 23) reports gross margin 35.0% and net margin 5.8%, which both match the formulas. That suggests 2 correct indicators where the source reports 1. The answer key was not submitted, so the source value (5 of 18) is kept.

## How to reproduce

The prompts and model outputs were not submitted as files, so nothing in this folder can be re-run. Offline, the T1 arithmetic and the unstructured word-count CV can be checked against the PDF appendix. The source describes a repeat protocol (pp. 16–17): run each prompt 3 times in new conversations with the T1 input, save the outputs as `runs/U_T1_rN.md` and `runs/S_T1_rN.md`, then run `python3 avaliar.py runs/`. That needs model access and the evaluation script, and the script was not submitted.

## Limitations

- n = 3 runs per version on one input, one model, and all runs in the same session, so the runs are not independent. The source names this limitation (p. 13) and recommends 5–10 repeats in new conversations and on another model (p. 18).
- Model version, interface and sampling settings were not recorded. Temperature 0–0.2 is a recommendation, not a tested setting (p. 8).
- No raw output files, evaluation script or answer key were submitted, and the results were not independently scored.
- Risks named in the source: arithmetic errors in long calculations, correct-looking reports built on wrong input data, different charts of accounts between companies, and confidential data sent to an external service (pp. 17–18).

## Not implemented

- Proposed integration (p. 17): export the closing spreadsheet, build `<dados>` with a script, call the model API at temperature 0, have a finance reviewer check section 7, then send to the board.
- Computing the indicators in code and passing the finished values to the model, recommended in the conclusion (p. 18).
- A default deadline per action type, to remove the remaining variation (p. 12).

## Source

Original submission: Micro-capstone M2D1: prompt estruturado para relatórios financeiros mensais, 17 Nov 2026, 25 pages (available on request).

Author: Raphael Rosano
