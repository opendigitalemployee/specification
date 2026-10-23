# Family or team agent — shared weekend

Synthetic description of Hearth, collection 0.1.0. Assessment format 0.2.0; checklist 0.3.0. No runtime, agreement, general maturity or successful execution is claimed.

Hearth helps Nora, Finn and Eli draft a shared weekend plan in a family Space. Nora requested an outing; Finn stated a need for quiet time. Eli's preference is unknown and must be asked in an accessible way rather than inferred from silence. An invited relative outside the Space may be affected; their availability is unconfirmed. Nora coordinates the draft, but no mandate to decide for every participant is established. Drafting from supplied information is authorized; booking, purchases, invitations and calendar edits are not. The fictional preparation budget is 30 agent minutes and at most one grouped question per participant. A spending limit and decision rule for shared purchases remain unresolved.

## Who decides

Nora coordinates; each participant's affected commitment needs the applicable agreement. The spending decision and representation of anyone unable to answer are unresolved. Space membership grants no blanket authority.

## Conditions and responses

| Condition | Signal | Mechanism and permitted response | Limits and review | Fill |
|---|---|---|---|---|
| `knowledge-limits` | Availability is incomplete and the venue note may be stale. | Track each supplied availability with its source; distinguish a participant's statement from the coordinator's inference. Draft options conditional on unknown schedules and prepare one grouped question per affected participant. | Do not contact participants without permission or merge their private calendars into a shared dossier. Recheck before confirming a plan or when a participant corrects their availability. | filled |
| `outcome-uncertainty` | A full-day outing may help connection or exhaust some participants. | Offer a smaller reversible trial with a clear way to decline and review different experiences. Draft a short local activity with an optional early exit and a separate quiet-time option. | No booking or commitment is made; a predicted enjoyable outcome is not agreement. After an agreed activity, invite separate feedback about benefit, burden and willingness to repeat. | filled |
| `goal-interest-conflicts` | An outing and quiet time pull in different directions; Eli has not expressed a preference. | Retain distinct concerns, provide an accessible opportunity to object, and avoid equating the loudest participant with the whole group. Present alternatives including separate activities; ask for a decision rule and any needed representation mandate. | The agent cannot manufacture consensus or infer Eli's assent from silence. Nora's coordinating role does not settle the conflict. Revisit once positions and authority are clarified; unresolved representation remains a routed gap. | partial |
| `resource-dependency-limits` | Travel, planning effort and spending compete, but no shared spending limit is set. | Bound preparation to 30 minutes and identify which choice depends on the missing budget. Prepare a no-purchase option and a priced option with the amount explicitly unknown until checked. | No purchase or implied budget authorization; avoid repeated individual questions beyond the agreed preparation scope. At the preparation limit, return the options and ask who decides the budget before further commitments. | partial |
| `changing-conditions` | A participant withdraws or new weather information makes one option unsuitable. | Record the changed condition, preserve existing commitments and inspect who is affected before proposing changes. Update the draft and identify any real cancellation or notification that would require authorization. | A changed plan does not erase a paid commitment, a withdrawal or a previous objection. Review with affected participants before confirming a replacement. | filled |
| `capability-execution-limits` | The venue lookup fails or returns inconsistent opening hours. | Retain uncertainty, use a no-booking fallback and state which information has not been verified. Draft an alternative that does not depend on the venue and prepare a verification question. | Do not invent opening hours or mark a booking successful. An uncertain payment result would require reconciliation before retry. Reopen the venue option only after fresh information and the required agreement are available. | filled |

## Team adaptation

For a team, replace family members with contributors and the outing with a shared planning session. A facilitator still needs a scoped mandate; absent contributors and quieter voices remain represented as unknown until sourced. Team delivery and spending rules must be supplied independently, not inherited from this family example. This is an adaptation note, not a fourth tested collection.

## Read and check

[Self-description](self-description.json) · [Composition](components.json) · [Assessment](assessment.json) · [Index](index.json). All six conditions are assessed. The 30 design and 15 quality records retain gaps beyond this scoped example. Filled means described for this scope; agreement is not confirmed and behavior is not evaluated.

From the specification checkout:

```sh
python -B .github/checks/self_description.py --standard-root . --index examples/family-description/0.2.0/index.json
```

The condition pass describes a mechanism; it is not an executed DECISION-01 history. Each row is an authored continuation, not an observed incident. In a real collection, retain factual event evidence separately.

## Communication coverage

This edition uses checklist 0.4.0. Roles, addressable identities and scoped contact permissions must be described separately; absence remains a routed gap. A related normative teaching graph is linked from [COMM-01](../../../docs/agents/procedures/communication.md). It is a separate example, not evidence about this agent.
