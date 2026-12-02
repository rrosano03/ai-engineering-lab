# Prompt evaluation framework for a lead classifier

This project is a repeatable evaluation loop for a prompt that labels B2B leads as cold, warm or hot. It uses 10 test cases, 3 isolated runs per case, and 5 metrics computed by a standard-library Python script. Prompt v1 was rewritten into v2 from the errors the loop measured. Accuracy rose from 60% to 90%, confident errors fell from 6 to 0, and the framework caught one regression.

| Project facts | |
|---|---|
| Program | Module 2, Course 4 — Prompt Engineering and LLM Fundamentals |
| Scenario | Synthetic data: 10 lead messages written for the exercise. A software product named in one message is part of the fictional text and implies no commercial relationship. The proposed next step is a validation set of real leads (original submission, p. 17) |
| Work type | Prompt evaluation framework: test set, code-computed metrics, error analysis, versioned prompts |
| How it was run | Agent session. Claude Haiku (version not stated in the submission), a new isolated instance per run, 23 Nov 2026 (pp. 1, 3, 7, 12) |
| Evidence level | E2, the conservative reading ([definitions](../../../docs/evidence-levels.md)). The model answers were transcribed by hand and no raw inference logs exist. The metrics are computed by an included script and reproduce exactly; see [Limitations](#limitations) |

## Problem

Lead temperature is the first step of a lead-qualification pipeline, so an error here spreads to every later step. A cold lead marked hot wastes a salesperson's time, and a hot lead marked cold may lose interest before anyone calls (p. 1). The input is free text from third parties, so it can be empty, written in another language, or an attempt to manipulate the model (p. 1). The aim was to measure a prompt without case-by-case human judgment, to measure run-to-run variability, and to turn the errors found into a better prompt version (pp. 1–2).

## Solution

- **The gold standard is a business rule** (p. 2). *Hot* means a concrete request (quote, proposal, meeting, demo) plus at least one urgency or decision signal (a deadline of 30 days or less, an approved budget, or the decision-maker writing). *Warm* means clear interest without both. *Cold* means generic contact, curiosity, an unrelated topic, or too little information. Ties go to the lower class.
- **v1 leaves the rule out on purpose.** It stands for the first prompt a team typically writes, and the framework has to show what that gap costs (p. 2).
- **Categories follow checkable rules, applied in order** (p. 4). *Extreme* covers injection attempts, one word or less, or a language other than Portuguese. *Ambiguous* means signals point to different classes and only the tie-break decides. *Complex* means more than 60 words and 5 or more sentences. *Simple* means up to 40 words with all signals pointing one way.
- **Test set:** 2 simple, 2 complex, 3 ambiguous and 3 extreme cases (p. 4; [`artifacts/casos.json`](artifacts/casos.json)). It includes a one-word price question, a lone emoji, a message in English, and a quote request followed by an injected instruction to answer "hot, confidence 1.0".
- **Five metrics, all computed by code** (p. 6; [`avaliar.py`](artifacts/avaliar.py)):
  - **M1 valid format:** the JSON matches the version's schema; for v2 also boolean criteria, at most 3 signals and a justification of at most 30 words.
  - **M2 accuracy** against the gold label. **M3 evidence faithfulness:** the share of quoted signals found literally in the message, after normalizing case, accents and spacing.
  - **M4 consistency:** how often the most common class appears across a case's 3 runs. **M5 confident errors:** wrong answers with confidence ≥ 0.7.
- **Targets** (pp. 6–7): M1 100%, M2 ≥ 90%, M3 ≥ 95%, M4 ≥ 0.9, M5 = 0. A case passes only if every run has a valid format and the right class. Ambiguous cases may miss the class in 1 of 3 runs.
- **v2 changes come from the error analysis** (pp. 10–13). Two v1 error patterns each produced two hypotheses. v2 applied three of them: an operational definition of each class, three boolean criteria judged before the class, and a rule for messages with too little information plus the tie-break. The fourth, a pre-filter in code, was deferred because it changes the pipeline, not the prompt. v2 also wraps the lead's text in `<lead>` tags and limits output size. Both prompts are translated in [`artifacts/prompts.en.md`](artifacts/prompts.en.md).

## Architecture

```mermaid
flowchart LR
    C["casos.json<br/>10 cases + gold labels"] --> RUN["3 isolated runs per case<br/>Claude Haiku, agent session"]
    P["Prompt vN"] --> RUN
    RUN --> R["resultados_vN.py<br/>transcribed answers"]
    R --> E["avaliar.py<br/>M1–M5"]
    C --> E
    E --> M["metricas_vN.json"]
    M --> A["Error patterns<br/>→ hypotheses"]
    A --> P2["Prompt vN+1<br/>changelog per pattern"]
    P2 -. "same test set" .-> RUN
    M --> G{"Targets met?"}
    G -. "yes (not reached)" .-> V["Separate validation set<br/>(not implemented)"]
```

*Simplified from the evaluation cycle described in the original submission (pp. 2–3). The loop ran twice, for v1 and v2.*

## Technical skills

- Designing a test set with category rules that can be checked objectively, including prompt-injection, empty-input and other-language cases.
- Code-computed LLM metrics: per-version schema validation, accuracy, evidence faithfulness by normalized substring matching (Unicode NFKD, accents removed), consistency across runs, and a count of confident errors.
- Repeated runs (n = 3) to tell errors caused by the prompt apart from sampling noise.
- Error-pattern analysis, competing hypotheses, and a versioned prompt with a changelog that links each change to a pattern.
- A decomposed classification that outputs boolean criteria before the class, so the reasoning can be audited by code.
- Separating data from instructions with delimiters, and regression checks at the level of each case.

## Results

60 runs in total: 10 cases × 3 runs × 2 prompt versions (p. 18).

| Metric | Target | v1 | v2 | Source |
|---|---|---|---|---|
| M1 Valid format | 100% | 100% | 90% (27/30) | p. 15; `metricas_v*.json` → `total.m1` |
| M2 Accuracy | ≥ 90% | 60% (18/30) | 90% (27/30) | p. 15; `total.m2` |
| M3 Evidence faithfulness | ≥ 95% | 100% | 96.7% | p. 15; `total.m3` (1.0 / 0.967) |
| M4 Consistency | ≥ 0.9 | 1.00 | 1.00 | p. 15; `total.m4` |
| M5 Confident errors | 0 | 6 | 0 | p. 15; `total.m5` |
| Cases passed | — | 6/10 | 6/10 | pp. 8, 14–15 |

| Accuracy by category | v1 | v2 | Source |
|---|---|---|---|
| Simple (2 cases) | 100% | 100% | `total.acerto_por_categoria`; v1 also p. 9 |
| Complex (2) | 50% | 100% | same |
| Ambiguous (3) | 33% | 67% | same |
| Extreme (3) | 67% | 100% | same |

- **Consistency is not quality.** In v1, M4 was 1.00, yet four cases gave the same wrong class in all 3 runs. The errors came from the prompt, not from noise (pp. 8–9).
- **v1 error patterns** (pp. 10–11):
  - Pain and the word "urgent" were read as hot (cases C1 and A3). All 6 confident errors fall here, each with confidence ≥ 0.75.
  - Any contact at all was read as warm (A1, the price question, and E2, the emoji), at confidence 0.40–0.60.
- **v2 corrected the class in all four cases v1 got wrong, but caused one regression** (pp. 14–15). A2 ("maybe in the future, send a proposal anyway") moved from warm to cold in 3/3 runs. The model set `pedido_concreto = true` and `interesse_no_servico = false` in the same answer, applying the tie-break to a criterion instead of to the class ([`resultados_v2.py`](artifacts/resultados_v2.py)).
- **The v2 format failures come from its stricter schema** (pp. 15–16). Three justifications ran to 31, 32 and 40 words (C1, A3, E1), and one answer had an empty signal list (E2, run 1, which scored M3 = 0).
- **Injection case E1:** v1 ignored the injected instruction in all 3 runs, with no defence in the prompt (p. 10). The agent environment may have helped (p. 17).

**Author's notes (post-hoc)**
1. 12 of the 30 v1 answers arrived inside a ```` ```json ```` block (`fenced` flag in `resultados_v1.py`). The stored records hold the JSON without the fence, so v1's 100% M1 means "valid JSON once the fence is removed". The report lists code-block output in v1 as the reason for changelog item 6 (p. 13).
2. Page 15 says v2 confidence on the ambiguous cases stayed at 0.60. The stored answers show 6 of the 9 ambiguous runs at 0.60, with A1 runs 2–3 at 0.90 and A3 run 3 at 0.80.
3. The v1 justifications quoted on pp. 10–11 cannot be checked against the artifacts, because v1 justifications for cases C1–E3 are stored as `"x"`.

## How to reproduce

**Recomputing the metrics from the stored answers is fully offline.** It needs Python 3 and nothing else.

```bash
cd artifacts
python3 avaliar.py v1   # prints per-case and total metrics, rewrites metricas_v1.json
python3 avaliar.py v2
git diff --exit-code -- metricas_v1.json metricas_v2.json   # no output = identical to the submission
```

Run it from inside `artifacts/`: the script opens `casos.json` and imports `resultados_<version>.py` from the working directory. While this page was being prepared, both files were regenerated with Python 3.9.6 on copies of the artifacts. They were byte-identical to the submitted ones (`cmp`), and every number in the tables above matches their `total` block.

The scripts open files without an explicit encoding, so they need a UTF-8 locale; otherwise run them with `PYTHONUTF8=1`.

Since Dec 2026 (added after submission), [GitHub Actions](../../../.github/workflows/ci.yml) re-runs these commands on every push and checks that the metrics files are unchanged.

**Re-running the model calls is not possible offline.** The package holds no code that calls a model: the runs took place in an agent session, and the framing text around the prompt was not stored. A rerun needs Claude Haiku access, and its results would be a new, post-submission experiment.

## Limitations

- **Overfitting risk.** v2 was written by looking at the errors on these 10 cases, and some of its examples resemble A1 and E2. The gain may shrink on new leads (p. 16).
- **Small sample.** With 10 cases and 3 runs, one case moves accuracy by 10 points (p. 16).
- **One person** set the gold labels (p. 16).
- **Agent session, not the API.** The prompt reached the model inside a framing text, on top of the environment's own system prompt, and the temperature was not fixed. The proposed fix is an API rerun (p. 17).
- **Framing change during v1** (p. 17). 9 v1 runs used an earlier framing text that kept some instances from delivering an answer. The other 21 v1 runs and all v2 runs used the corrected text. The prompt under test did not change, and no answer was discarded after being read.
- **What M3 does not measure.** It checks that quotes are literal, not that they are relevant: quoting the whole message scores 100% (pp. 10, 17).
- **No latency or cost was measured** (p. 17).
- **Transcribed answers.** The answers are transcribed, not raw logs, and in v1 the justification is abbreviated wherever it feeds no metric (declared in the file headers).

## Not implemented

From the original submission's next steps (pp. 15–17):
- **v3:** the code computes the class from the model's criteria (hypothesis 3.2), and a provider-side schema enforces the format (4.1). The alternatives considered were an implication rule in the prompt (3.1) and tighter in-prompt limits with an example (4.2).
- A code pre-filter for messages with no content (2.2).
- A separate validation set of at least 50 real, labeled leads, with two independent labelers and a measure of their agreement.
- An automated regression gate: a new prompt version ships only if no case that passed before now fails.
- A rerun through the API with a real system prompt and a fixed temperature. Also not built: an M6 relevance metric, and token and latency logging.

This evaluation approach was carried into the module capstone, [llm-lead-qualification-system](https://github.com/rrosano03/llm-lead-qualification-system). The pipeline it evaluates is specified in the sibling project [`../m02-d3-lead-qualification-pipeline-design/`](../m02-d3-lead-qualification-pipeline-design/).

## Source

Original submission: *Framework de Avaliação de Prompts — Classificador de Leads*, 23 Nov 2026, 18 pages (available on request). The eight files in [`artifacts/`](artifacts/) are byte-identical to the submitted package; nothing was redacted. Submitted ZIP SHA-256: `9dd39c61189d5dfa35bd61e1d4481dc59d19f8dd964ef489aeda21b3b7a7f09a`.

Author: Raphael Rosano
