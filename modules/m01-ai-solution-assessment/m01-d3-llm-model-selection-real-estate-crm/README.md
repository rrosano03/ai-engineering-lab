# LLM model selection for a real-estate CRM

A weighted decision analysis for choosing the LLM that qualifies inbound leads in a fictional real-estate CRM. It applies hard requirements, a weighted scoring matrix, a sensitivity analysis, the cost of errors and a self-hosting break-even. All model results are illustrative.

| Project facts | |
|---|---|
| Course | Module 1, Discipline 3 — AI Solution Assessment |
| Scenario | Fictional scenario (ImobFlow, an invented SaaS CRM for real-estate agencies; p. 1) |
| Work type | Model selection analysis |
| How it was run | Not run. Illustrative scenario, no models were run. Models are identified only by category: premium proprietary, mid-tier proprietary, self-hosted open-source (pp. 2–3) |
| Evidence level | E1 — illustrative ([definitions](../../../docs/evidence-levels.md)) |

## Problem

ImobFlow (fictional) sells a CRM to 150 real-estate agencies. Together they receive about 30,000 leads a month from WhatsApp, websites and property portals (p. 1). Leads are triaged by hand: a lead takes 5 hours on average to reach a broker, and urgent buyers get no priority (p. 1). A planned paid feature would have an LLM read each lead and return JSON with property type, purpose (buy or rent), region, price range, urgency, special requirements and a two-line summary for the broker (p. 2).

Because this is a SaaS feature, the choice of model matters beyond quality. AI cost comes out of ImobFlow's margin, one model's errors repeat across every client, each agency's data must stay isolated, and switching models later affects all clients at once (p. 1).

## Solution

The analysis compares three model categories (p. 2): **A** (premium, proprietary), **B** (mid-tier, proprietary) and **C** (open-source, self-hosted on a dedicated server). It decides in five steps, and the scoring rules were fixed before the results were seen (p. 5):

1. **Hard requirements** (pass or fail): valid JSON ≥ 98%, correct urgency ≥ 88%, mean latency ≤ 5 s, and data handling that complies with LGPD, Brazil's data-protection law (p. 5).
2. **Scoring rules** turn each metric into a score from 1 to 5. Accuracy metrics use a linear scale (70% or less = 1, 100% = 5). Cost, latency and scalability are scored relative to the best option (twice the cost = 2.5, minimum 1) (p. 6).
3. **Weighted matrix** using business-driven weights instead of equal ones. Quality 45% (extraction 20, urgency 15, summary 10). Reliability 15% (valid JSON 8, consistency 7). Operations 25% (monthly cost 15, latency 10). Strategic 15% (scalability, privacy, implementation effort, 5 each) (p. 3).
4. **Sensitivity analysis** over four sets of group weights (p. 8).
5. **Cost of errors**: urgency misclassifications are converted into expected lost commission (p. 8).

Model C failed two hard requirements (valid JSON 91%, urgency 78%). It was eliminated and stays in the matrix for reference only (pp. 5–6). Model A was not chosen as the single model: it is the most accurate, but it costs about 4× as much as B and is about 3× slower (p. 9). **Recommendation:** Model B as the primary model, with Model A re-processing a lead when B marks any field "undefined" or rates urgency as high (p. 10).

## Architecture

The recommended routing below is a proposal and was not built. Redrawn from the original submission, p. 9.

```mermaid
flowchart LR
    L["Incoming lead"] --> B["Model B extracts fields as JSON"]
    B --> D{"Any field undefined or urgency high"}
    D -- "yes" --> A["Model A re-processes the lead"]
    D -- "no" --> R["Qualified lead for the broker"]
    A --> R
```

## Technical skills

- Multi-criteria decision analysis: pass/fail gates before weighted scoring, with the scoring rules fixed in advance
- Sensitivity analysis to test whether the winner depends on the chosen weights
- Turning classification error rates into expected financial loss
- Unit economics of an LLM feature: AI cost per client, gross margin, fixed versus usage-based cost
- Break-even analysis of self-hosting versus a pay-per-use API

## Results

**Illustrative scenario — no models were run.** The submission states that the results were created to illustrate the decision method and do not represent any real product (p. 3). It describes a test plan for the scenario: 50 anonymized leads from 10 agencies, an answer key built by brokers, 3 runs per model and blind ratings of the summaries (p. 3). That plan was not carried out.

| Metric (illustrative) | Model A | Model B | Model C | Source |
|---|---|---|---|---|
| Fields extracted correctly | 96% | 93% | 84% | p. 4 |
| Urgency classified correctly | 92% | 90% | 78% | p. 4 |
| Valid JSON | 100% | 99% | 91% | p. 4 |
| Same answer in all 3 runs | 95% | 94% | 82% | p. 4 |
| Summary rating (1–5) | 4.7 | 4.4 | 3.6 | p. 4 |
| Mean latency | 4.1 s | 1.3 s | 2.0 s | p. 4 |
| Cost per 1,000 leads | R$ 38 | R$ 9 | R$ 4 + R$ 1,800/month server | p. 4 |
| Monthly cost at 30,000 leads | R$ 1,140 | R$ 270 | R$ 1,920 | p. 4 |
| **Weighted score** | 3.51 | **4.45** | 2.67 | p. 7 |

Sensitivity analysis (group weights for Quality / Reliability / Operations / Strategic; p. 8):

| Scenario | Weights | A | B | C | Winner |
|---|---|---|---|---|---|
| Base | 45 / 15 / 25 / 15 | 3.51 | 4.45 | 2.67 | B |
| Quality first | 65 / 15 / 10 / 10 | 4.00 | 4.28 | 2.79 | B |
| Cost first | 30 / 10 / 45 / 15 | 2.89 | 4.62 | 2.47 | B |
| Cost and speed ignored | 75 / 25 / 0 / 0 | 4.43 | 4.17 | 2.90 | A |

The cost of errors rests on three fictional assumptions (p. 8). One in 5 urgency errors downgrades an urgent lead. A downgraded lead is 2% more likely to be lost. The average commission is R$ 1,500. Each downgraded lead therefore has an expected loss of R$ 30. The margin column uses a fictional price of R$ 99 per agency per month (p. 10).

| Configuration | Model cost/month | Urgent leads downgraded/month | Expected loss/month | Total/month | AI cost per agency | Gross margin |
|---|---|---|---|---|---|---|
| Model A only | R$ 1,140 | 480 | R$ 14,400 | R$ 15,540 | R$ 7.60 | 92% |
| Model B only | R$ 270 | 600 | R$ 18,000 | R$ 18,270 | R$ 1.80 | 98% |
| B + A review on 12% of leads | R$ 410 | 480 | R$ 14,400 | **R$ 14,810** | R$ 2.73 | 97% |
| Model C only | R$ 1,920 | 1,320 | R$ 39,600 | R$ 41,520 | R$ 12.80 | 87% |

Sources: pp. 8–10. In the illustrative scenario, the combined setup reaches 95% correct fields and 92% correct urgency. Model A re-processes 6 of the 50 test leads (12%) (pp. 9–10). **Self-hosting break-even:** Model C becomes cheaper than Model B at about 360,000 leads per month, 12× today's volume, or about 1,800 agencies. At 450 agencies, its cost would fall to R$ 4.80 per agency (pp. 4, 10).

All of the arithmetic above was recomputed while preparing this portfolio. Every value matches the source after rounding, with one exception:

> **Reviewer note (post-hoc).** Recomputing the "Quality first" scenario from the per-criterion scores gives 4.27 for Model B. The source reports 4.28 (p. 8). The 0.01 gap is a rounding effect and does not change the ranking. The other 11 sensitivity values match.

## How to reproduce

There is nothing to re-run: no model was called, and there is no code or dataset. The scoring rules (pp. 3, 6) and the assumptions (p. 8) are enough to check every derived number in the tables above by hand.

## Limitations

- All model metrics were constructed for illustration. They are not measurements of any model (p. 3).
- The error-cost assumptions (1 in 5, 2%, R$ 1,500) and the R$ 99 price are fictional (pp. 8, 10).
- The weights reflect a business judgment. The winner changes only when cost, latency and strategic factors get zero weight (p. 8).
- The submission turns the 3-point gap in field accuracy (96% vs 93%) into about 900 more leads per month with a wrong field (p. 9). **Reviewer note (post-hoc):** this treats a per-field rate as a per-lead rate, so it is an approximation.

## Not implemented

- The lead-qualification feature itself and the B → A routing.
- A layer between the CRM and the models, so that changing provider is only a configuration change (p. 10).
- Repeating the same 50-lead test every six months or when a new model is released (p. 10).
- One-click flagging of misclassified leads by brokers, feeding the next test (p. 10).
- Prompt changes or fine-tuning to bring Model C up to the hard requirements. This was raised only as a condition, in case a client required by contract that data stay on the company's own servers (p. 8). It was proposed, not done.

## Source

Original submission: Projeto Prático M1D3: Seleção de Modelo de IA, 14 Nov 2026, 11 pages (available on request).

Author: Raphael Rosano
