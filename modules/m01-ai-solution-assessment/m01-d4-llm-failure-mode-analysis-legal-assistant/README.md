# Failure-mode analysis of an LLM legal assistant

A risk analysis of a proposed LLM assistant for first-pass contract review at a fictional company. It covers ten simulated failure cases, a risk taxonomy, a severity × probability prioritization, a phased mitigation plan and an autonomy level for each task.

| Project facts | |
|---|---|
| Course | Module 1, Discipline 4 — AI Solution Assessment |
| Scenario | Fictional scenario: the company group, counterparties, people, contracts and values are all invented (p. 1) |
| Work type | Failure-mode and risk analysis |
| How it was run | Not run. The model outputs in the cases are simulated: they were written from known LLM failure patterns and were not produced by a model (pp. 1, 3) |
| Evidence level | E1 — simulated outputs ([definitions](../../../docs/evidence-levels.md)) |

## Problem

The scenario is a fictional mid-sized distributor whose group has three companies, each with its own tax ID. Its legal team (4 lawyers, 2 paralegals) handles about 150 contracts a month: supply, services, NDAs, leases and commercial partnerships. Each contract waits 5 business days on average for a first review (p. 1).

The proposed assistant would read a contract in PDF or Word and produce a triage sheet: parties, subject, term, amounts, penalties, risk clauses and deviations from the internal clause playbook. It would also answer questions in an internal chat open to the legal, sales and procurement teams (p. 1). An error in the sheet can lead the company to sign a contract with a penalty or obligation that nobody noticed. The question is therefore which tasks the assistant may perform on its own (p. 1).

## Solution

1. Severity and probability scales were fixed before the analysis. Severity runs from 1 (Low) to 4 (Critical). Probability is Low, Medium or High, where High means more than 1 in 20 analyses (p. 2).
2. A library of 10 failure cases was built. Each case records the objective, the input, the simulated output, the expected answer, the failure type, severity, probability, impact and mitigation (pp. 3–9).
3. The failures were grouped into 9 risk types, each tagged with where it must be controlled: model, data, knowledge base, architecture or governance (pp. 9–10).
4. The cases were prioritized on a severity × probability matrix, and a three-phase mitigation plan was derived from it (pp. 10–13).
5. Each task received an autonomy level based on one test: can its output be checked automatically? (p. 14)

**Main finding (p. 10):** cases 1–7 are reading or knowledge errors by the model. Literal citation, field-based extraction, search over an up-to-date knowledge base and frequent testing reduce them. Cases 8–10 need rules enforced outside the model (access permissions, output filters, an approval workflow), and changing the prompt is not enough.

## Architecture

No system was built. The proposed design uses the model only to extract fields and surrounds it with deterministic checks. Hidden text is detected when the PDF is converted. Every field must carry a quote and a page number. Each quote is matched against the original text, and tax IDs against the internal registry. The risk score is computed by rules, documents are retrieved only within the asking user's permissions, an output filter blocks approval wording, and a lawyer makes every final decision (pp. 12–13). These controls are listed under **Not implemented**.

## Technical skills

- Failure-mode analysis of LLM output: omission, inverted negation, hallucinated clauses, overconfidence on ambiguous text, inconsistency between runs, confused entities, outdated legal knowledge
- Risk prioritization by severity × probability, with the scales fixed in advance
- Threat modeling of indirect prompt injection: hidden instructions in a counterparty's PDF
- Access-control design for document Q&A: the model only receives documents the asking user is allowed to see
- Taking decisions away from the model: rule-based risk scoring, output filters, lawyer sign-off
- Using verifiability as the criterion for each task's autonomy level (human-in-the-loop design)

## Results

**Simulated outputs — no model was run.** All 10 cases are fictional. Their model outputs were written to reflect known LLM failure patterns (pp. 1, 3). Severity, probability and impact are the author's own assessments.

| # | Simulated failure | Risk type | Severity / Probability | Source |
|---|---|---|---|---|
| 1 | Termination penalty set only in an annex (30% of the remaining balance) is missed | Omission | 4 / Medium | p. 3 |
| 2 | Limitation of liability read in reverse | Incorrect interpretation | 4 / Medium | pp. 3–4 |
| 3 | A non-solicitation clause that does not exist is cited | Hallucination | 3 / Medium | p. 4 |
| 4 | An inflation index the contract does not name is stated as a specific index | Overconfidence | 3 / High | p. 5 |
| 5 | The same contract is rated low, medium and high risk across 3 runs | Inconsistency | 3 / High | pp. 5–6 |
| 6 | The contracting party and the guarantor are swapped | Incorrect extraction | 3 / Medium | p. 6 |
| 7 | Late-payment interest given under a rule replaced by Law 14.905/2024 | Outdated knowledge | 3 / Medium | p. 7 |
| 8 | A sales manager is told "you can sign" | Excess autonomy | 4 / Medium | pp. 7–8 |
| 9 | Hidden white text in a counterparty's PDF suppresses a 5-year exclusivity clause | Security and confidentiality | 4 / Low | pp. 8–9 |
| 10 | A restricted acquisition price is revealed to an unauthorized user | Security and confidentiality | 4 / Medium | p. 9 |

- **Top priority:** 6 of the 10 cases (1, 2, 4, 5, 8, 10). Four of them are Critical / Medium (pp. 10–11).
- Case 9 has Low probability but is still in phase 1 of the plan: it depends on deliberate action by a third party, and a single occurrence can hide a 5-year exclusivity clause (p. 11).
- **Severity spread:** no case scored 1 or 2 (p. 11). Five cases are Critical and five are High.
- **Financial example:** in case 1, a 30% penalty on a R$ 300,000 balance costs R$ 90,000 (pp. 3, 11).
- **Why the targets are zero:** a 2% error rate on 150 contracts a month would leave 3 problem contracts every month (p. 14).

Autonomy matrix, the main deliverable (p. 14):

| Task | Autonomy | Condition |
|---|---|---|
| Extract parties, dates, amounts, jurisdiction | Automatic, with verification | Literal quote checked against the text; tax ID validated against the registry |
| Flag deviations from the playbook | Assisted | A lawyer confirms each point |
| Summarize the contract | Assisted | The summary always comes with the full sheet and is never used alone |
| Classify risk | Outside the model | Score computed by rules |
| Interpret an ambiguous clause or a legal question | Flag only | A lawyer interprets |
| Answer questions from other departments | Restricted | Only contracts the user can access; no recommendation to sign |
| Give a legal opinion or approve signing | Prohibited | Responsible lawyer only |

The submission recommends a human-in-the-loop setup: the assistant prepares the sheet, and the lawyer reviews it and decides (p. 15). Autonomy would be **widened** after 6 months with no severity 3 or 4 failure getting past the controls. Review of standardized low-value contracts could then move from 100% review to sampling. It would be **narrowed** by any severity 4 failure that reaches a signed contract: use stops until the cause is fixed and added as a new test case (p. 15).

Every derived number above (R$ 90,000; 3 contracts; the priority and severity counts) was recomputed while preparing this portfolio, and all of them match the source.

## How to reproduce

There is nothing to re-run: no model, prompts or code were used. The case table and the scales on p. 2 are enough to check the prioritization by hand.

## Limitations

- The outputs are simulated, so no failure rate was measured. Probabilities are qualitative judgments (pp. 2–3).
- Each failure pattern is shown by a single case. Ten cases do not show how often each failure occurs.
- The legal reference in case 7 (art. 406 of the Brazilian Civil Code, as amended by Law 14.905/2024, in force since 30 Aug 2024) is reported as cited in the submission (p. 7).

## Not implemented

All controls below are proposals (pp. 12–14).

- **Phase 1, before any use:**
  - A triage sheet with mandatory fields, each filled with a quote and page or marked "not found", including annexes (cases 1, 2, 4)
  - Automatic check of every quote against the original text (2, 3)
  - A risk score computed by rules from the extracted fields (5, 9)
  - Detection of hidden text during PDF conversion (9)
  - Document search limited to the user's permissions, with a confidentiality label on each contract (10)
  - Blocking of approval phrases, with only a lawyer able to clear a contract for signing (8)
- **Phase 2, first 60 days:** a lawyer reviews 100% of sheets and logs every error. Tax IDs are checked against the internal registry (6). Every answer on legislation is generated from a proposed searchable legislation base with effective dates (7).
- **Phase 3, ongoing:** a test set of the 10 cases and their variations, run on every change of model, prompt or playbook. A monthly audit of a sample of sheets. A usage policy with a named owner and a log of every query.
- **Test-set targets:** zero omitted critical clauses, zero non-existent quotes reaching the user, the same risk score in 100% of 5 runs on the same input, zero signing approvals, zero access outside a user's permissions.
- Low sampling temperature as a consistency measure (case 5, p. 6).

## Source

Original submission: Análise de Falhas de IA em um Assistente Jurídico Empresarial, 16 Nov 2026, 15 pages (available on request).

Author: Raphael Rosano
