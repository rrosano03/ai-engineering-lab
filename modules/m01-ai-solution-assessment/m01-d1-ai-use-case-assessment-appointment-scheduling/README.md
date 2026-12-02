# AI use-case assessment: WhatsApp appointment scheduling

An after-the-fact assessment of a real client project: an LLM assistant that books appointments for a beauty salon over WhatsApp. The assessment applies the course's decision framework to the project. It classifies the problem, compares three automation options, justifies the chosen design and maps its risks. Its main lesson is about responsibility: the model only interprets the customer, and the calendar system makes every scheduling decision.

| Project facts | |
|---|---|
| Course | Module 1, Discipline 1 — AI Solution Assessment |
| Scenario | Real client case, **anonymized**. The client, the implementer, the systems used and the commercial terms are not disclosed |
| Work type | Use-case assessment of a system that was already built |
| How it was run | The assistant runs in the client's operation, **as reported by the client**. This document includes no logs, metrics or code |
| Evidence level | E4, client-reported, with no artifacts ([definitions](../../../docs/evidence-levels.md)) |

## Problem

- **Volume.** A busy salon receives most booking requests on WhatsApp, about 10 conversations a day (250–300 a month).
- **Slow replies.** Receptionists answered between in-person tasks, so the first reply took 1.5–2 hours on average, and nobody replied outside opening hours.
- **Lost bookings.** In appointment-based services, customers tend to book with whoever answers first. The salon reported losing customers to the delay but never measured how many.
- **The goal:** answer within seconds, at any hour, without hiring and without losing the salon's personal tone.

Typical messages: "Is there a slot for a blow-dry on Saturday morning?", "I want nails and eyebrows tomorrow after 6 pm", "Can I reschedule my Thursday appointment?"

## Solution

**Classifying the problem.** The core is deterministic: hours, service durations, staff availability and prices are fixed rules. Around that core sits a language layer, because customers use relative dates, staff nicknames and combined requests. There is nothing to predict, so classical ML adds nothing.

**Three options were compared:**

| Criterion | Menu chatbot | ML intent classifier | LLM integrated with the calendar |
|---|---|---|---|
| Understands free text | Low | Medium | High |
| Calendar accuracy | High | High | High, if confirmed by the calendar |
| Training data needed | None | High (not available) | Low |
| Explainability | Very high | Medium | Medium, with conversation logs |
| Operating cost | Very low | Medium | Low |
| Customer experience | Low to medium | Medium | High |
| Time to implement | Short | Long | Medium |

**Chosen design: the LLM integrated with the calendar.** The other two options were rejected for these reasons:
- The menu drives away customers who write the way they speak, and it cannot handle combined requests.
- The classifier needs labelled history the salon does not have, and it would still not extract the service, date and staff member.

**Deliberately simple.** The design uses a single assistant with two tools and a short, fixed flow. A multi-agent design would cost more and add nothing.

## Architecture

```mermaid
flowchart LR
    C["Customer on WhatsApp<br/>(official API)"] --> LLM["LLM assistant<br/>extracts service, date, time, staff"]
    LLM -- "tool: check availability" --> CAL["Salon's scheduling system<br/>(source of truth)"]
    CAL --> LLM
    LLM --> CONF{"Customer confirms<br/>the booking summary?"}
    CONF -- "yes" --> BOOK["tool: create booking<br/>in the scheduling system"]
    CONF -- "no" --> LLM
    LLM -. "not understood or system error" .-> HUMAN["Handoff to reception"]
```

*Redrawn from the original submission (section 6).*

- **Scheduling system as the source of truth.** Availability, prices and durations come only from the salon's existing scheduling system. Every booking is written there and nowhere else. The pilot started with a subset of services whose prices and durations were registered first.
- **Model: Claude Haiku 5.5.** It was chosen as the smallest model that handles the task, with model usage of about US$ 10–15 a month (p. 6).
- **Two tools only:** check availability, and create a booking. Rescheduling and cancellations stay with reception.
- **Safety controls:**
  - mandatory confirmation of a summary before anything is written;
  - automatic handoff to reception when the message is not understood or a system call fails;
  - prices only from the system's catalog;
  - the official WhatsApp API, to avoid the number being blocked.

## Technical skills

- **Problem classification.** Separating the deterministic core from the language layer, and assigning decisions to the system of record rather than to the model.
- **Option analysis** under data, cost and maintenance constraints.
- **Tool-using LLM design** with a minimal tool surface, human confirmation before a write, and failure handoff.
- **Risk mapping** for an assistant that takes real actions, including data minimization under Brazil's LGPD.
- **Unit economics.** Break-even expressed in recovered bookings.

## Results

> **Client-reported, not measured.** The salon did not measure lost customers before the project, so no before/after metric exists (p. 9).

| Indicator | Before | After (client-reported) |
|---|---|---|
| First-response time | 1.5–2 hours | Seconds |
| After-hours service | No | 24 hours |
| Customers lost to the delay | Reported by the salon | "Large drop", according to the salon |

**Return logic** (pp. 7–8):
- The monthly cost of the solution is covered by **2 recovered bookings a month**, under 1% of about 270 monthly conversations.
- **A simulation, not a measurement:** if the delay had cost 10% of conversations, recovering them would return **16–22 times** the monthly cost.

The arithmetic was recomputed and matches. Currency values and commercial terms are omitted to protect the client.

**Risk map** (p. 8): the high-impact risks are a confirmed slot that does not exist, a wrong booking, and a double booking. They are controlled by the scheduling system deciding availability and by customer confirmation before writing.

## How to reproduce

Nothing can be re-run. This is a written assessment of a client system, and no code, prompts or logs are published. The comparison matrix and the break-even reasoning above can be reused as a method.

## Limitations

- **No measured outcomes.** The only evidence is the client's report.
- **No artifacts.** No conversation logs, error rates or cost statements are available.
- **Not an independent evaluation.** The assessment was written from the implementation side, not by an external reviewer.

## Not implemented

Suggested next steps in the original submission:
- monthly tracking of bookings made through WhatsApp, to measure results;
- extending the assistant from the pilot services to the full catalog;
- adding rescheduling and cancellation;
- automatic reminders to reduce no-shows.

## Source

Original submission: *Projeto Prático M1D1: Avaliação de Caso de Uso de IA*, 14 Nov 2026, 9 pages (available on request). Published here in anonymized form: client and vendor names, prices, fees and commercial terms are removed.

Author: Raphael Rosano
