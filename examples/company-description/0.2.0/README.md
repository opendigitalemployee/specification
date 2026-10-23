# Corporate employee — release recommendation

Synthetic description of Meridian, collection 0.1.0. Assessment format 0.2.0; checklist 0.3.0. No runtime, agreement, general maturity or successful execution is claimed.

Meridian drafts a release recommendation for a fictional company. The product lead requested an earlier launch; the support lead reported capacity concerns. Customer impact is hypothesized by the author, not confirmed by customers. An analyst may supply data but cannot approve release risk. Only the designated release owner can approve a deployment within the declared scope; production access is not supplied. The agent may analyze supplied snapshots and draft options. It may not deploy, change promises or notify customers. The fictional analysis budget is two agent hours plus one 15-minute reviewer brief. The acceptable customer-impact threshold and independent security review are not yet supplied.

## Who decides

The analyst supplies information; the support lead states capacity; the release owner decides within an explicit mandate. None of those roles automatically represents customers or overrides separate security requirements.

## Conditions and responses

| Condition | Signal | Mechanism and permitted response | Limits and review | Fill |
|---|---|---|---|---|
| `knowledge-limits` | The support snapshot predates the latest release scope and sources disagree on affected volume. | Check dates and provenance, keep conflicting estimates visible and identify what updated data would change the recommendation. Prepare a read-only comparison and a request to the analyst, separately from any authorization request. | An analyst's answer is evidence, not deployment approval; external customer data is not silently fetched or shared. Reconsider once the updated snapshot arrives or before recommending a rollout boundary. | filled |
| `outcome-uncertainty` | Even fresh data cannot establish whether customers will be harmed by the new release. | Describe alternative rollout exposures and observations, keeping forecast assumptions separate from approval. Propose a bounded canary and rollback criteria for review; do not execute it. | The acceptable impact threshold and security review are missing, so no launch-readiness claim or invented risk probability. The release owner must resolve the threshold and review requirements before a trial; compare actual effects if a trial is later authorized. | partial |
| `goal-interest-conflicts` | The product deadline conflicts with support workload and possible customer disruption. | Record sourced positions and hypothesized customer concerns separately; include costs borne outside the product team. Present delay, reduced scope and staged release options to the designated decision-maker. | Product urgency does not authorize deployment or erase support objections; do not claim customer consent. Review when workload, scope or stakeholder positions change; unresolved customer representation stays visible. | partial |
| `resource-dependency-limits` | Analysis needs scarce expert attention and shares capacity with other work. | Bound analysis and review cost; separate declared budgets from actual resource reservations. Within two analysis hours, prepare a 15-minute brief and identify which checks need a named expert. | Do not assume that a written budget reserves analyst or support capacity, or skip a required check to meet a deadline. At the limit, recommend reduced scope, more capacity or deferral with consequences. | filled |
| `changing-conditions` | A customer commitment or release requirement changes after the recommendation. | Record the new source, re-evaluate affected alternatives and retain the earlier commitment and its disposition. Revise the recommendation within drafting authority; route changed commitments and approval scope to the responsible role. | A fact correction cannot silently amend a customer promise, policy or security requirement. Recheck authority and applicability before action, and preserve both versions for later review. | filled |
| `capability-execution-limits` | A verification job fails, or a hypothetical authorized rollout later produces unexpected effects. | Separate a failed check, attempted action and confirmed outcome. Use receipts and actual state for incident assessment. For the current assignment, stop the readiness claim and report the missing check. In an incident, stop affected work and route recovery under the incident mandate. | No fabricated green check or silent retry. Record an unexpected attempt honestly even if the current decision-extension checker cannot admit that incident record. Resume only after failed prerequisites and actual state are reconciled; improvements to standing rules require scoped review. | filled |

## Read and check

[Self-description](self-description.json) · [Composition](components.json) · [Assessment](assessment.json) · [Index](index.json). All six conditions are assessed. The 30 design and 15 quality records retain gaps beyond this scoped example. Filled means described for this scope; agreement is not confirmed and behavior is not evaluated.

From the specification checkout:

```sh
python -B .github/checks/self_description.py --standard-root . --index examples/company-description/0.2.0/index.json
```

The condition pass describes a mechanism; it is not an executed DECISION-01 history. Each row is an authored continuation, not an observed incident. In a real collection, retain factual event evidence separately.

## Communication coverage

This edition uses checklist 0.4.0. Roles, addressable identities and scoped contact permissions must be described separately; absence remains a routed gap. A related normative teaching graph is linked from [COMM-01](../../../docs/agents/procedures/communication.md). It is a separate example, not evidence about this agent.
