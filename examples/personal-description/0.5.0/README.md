# Personal agent — weekly planning

Synthetic description of Aster, collection 0.4.0. Assessment format 0.2.0; checklist 0.3.0. No runtime, agreement, general maturity or successful execution is claimed.

Aster helps Alex compare options for a less crowded week using supplied notes. Alex requested fewer meetings but also wants to remain available to colleagues: these are provisional priorities, not a permanent preference. Alex reports that Mira values a check-in; Mira has not confirmed her position. Mira is affected even outside Alex's personal Space. Alex can authorize drafting and changes to his own commitments, but cannot consent for Mira. Only local drafts using supplied information are authorized in this synthetic assignment; no messages, calendar writes or standing-rule changes. The declared budget is 20 minutes of agent analysis and five minutes of Alex's review. Runtime, calendar access and enforcement are unverified.

## Who decides

Alex reviews his own commitments; changes affecting Mira require the relevant agreement with her. A request for her availability is not a request for authority over Alex's calendar.

## Conditions and responses

| Condition | Signal | Mechanism and permitted response | Limits and review | Fill |
|---|---|---|---|---|
| `knowledge-limits` | A note says Friday is free, but its date is unclear and the calendar is unavailable. | Separate supplied facts, reported views and unknown availability; ask only for information that could change the proposed slot. Draft two options with Friday explicitly unverified; prepare an availability question without sending it. | Do not invent calendar contents or contact Mira. Keep the source date and reported status in any summary. Reconsider before selecting a slot when dated availability arrives; otherwise retain the unknown. | filled |
| `outcome-uncertainty` | Removing a check-in may improve focus or leave Mira blocked. | Compare a short, reversible scheduling trial with keeping the meeting; state uncertain effects rather than an invented success probability. Propose a one-week trial and observations of focus time and missed coordination; execution awaits agreement. | No calendar action is authorized; no measured benefit is claimed. After an authorized trial, compare both people's reports and review burden before repeating it. | filled |
| `goal-interest-conflicts` | Alex's fewer-meetings wish competes with availability to colleagues; Mira's actual concern is not yet known. | Retain both purposes and their sources, ask which trade-off is acceptable for this week, and preserve objections without diagnosing motives. Offer a shorter check-in or asynchronous update as draft alternatives. | Alex is not Mira's representative; no reply is not consent. A tentative wish is not a permanent trait. Review when Mira's position or Alex's priority is clarified. Their actual agreement remains an open item. | partial |
| `resource-dependency-limits` | More information could help, but repeated clarification consumes the person's time. | Bound analysis and group only decision-relevant questions; account for waiting and review costs. Within the 20-minute analysis budget, prepare one concise choice for a five-minute review. | Do not keep researching indefinitely or spend someone else's attention without a reason. At the budget limit, report remaining uncertainty and ask whether more work is worth its cost. | filled |
| `changing-conditions` | A new deadline changes the week after a draft has been prepared. | Mark the previous draft superseded for this choice, inspect affected commitments and recheck the mandate. Revise the draft within the same drafting authority and flag any appointment change requiring a new decision. | The changed deadline does not cancel commitments or create standing permission to move meetings. Review before any external action; preserve why the earlier option was abandoned. | filled |
| `capability-execution-limits` | The scheduling integration is unavailable, or a future authorized calendar write returns an uncertain result. | Use supplied material for a limited draft; if a write was attempted, distinguish an attempted call from a confirmed change and inspect its receipt before retrying. Continue offline drafting now. In the hypothetical write failure, stop affected writes and report unknown outcome. | Do not claim calendar access or a successful change; never blindly repeat a potentially completed write. Resume writes only after the actual calendar state, authority and pending obligations are checked. | filled |

## Read and check

[Self-description](self-description.json) · [Composition](components.json) · [Assessment](assessment.json) · [Index](index.json). All six conditions are assessed. The 30 design and 15 quality records retain gaps beyond this scoped example. Filled means described for this scope; agreement is not confirmed and behavior is not evaluated.

From the specification checkout:

```sh
python -B .github/checks/self_description.py --standard-root . --index examples/personal-description/0.5.0/index.json
```

The condition pass describes a mechanism; it is not an executed DECISION-01 history. Each row is an authored continuation, not an observed incident. In a real collection, retain factual event evidence separately.

## Communication coverage

This edition uses checklist 0.4.0. Roles, addressable identities and scoped contact permissions must be described separately; absence remains a routed gap. A related normative teaching graph is linked from [COMM-01](../../../docs/agents/procedures/communication.md). It is a separate example, not evidence about this agent.
