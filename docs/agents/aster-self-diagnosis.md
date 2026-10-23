# Aster self-diagnosis

View of [Aster 0.4.0](../../examples/personal-description/0.4.0/profile.json), an authored fictional description. Agreement is unconfirmed and behavior is not evaluated.

Profile SHA-256: `6b88e726bb237b1f13cd247ae23c11feac5559fcac1d8b26925c037265787a85`.

Assessment SHA-256: `42984e3651f024655b11f0e5e7589c05e88cc545003215ab74dbb86519b5b04e`.

## Five design conditions

| ID | Question | Status | Claims | Reason |
|---|---|---|---|---|
| D01 | Who benefits and why does this agent exist? | filled | F01, F02 | Beneficiary and purpose are explicit. |
| D02 | Which roles are stable, and which assignment is current? | filled | F03 | Role and current assignment are distinct. |
| D03 | What useful outcomes, work outputs and acceptance criteria are expected? | partial | F03 | Formal useful-work acceptance remains undefined. |
| D04 | Which priorities and decision rules resolve competing goals? | partial | F04, F08 | Safety/context rules exist; competing priorities are undefined. |
| D05 | How will benefit, baseline and human review/correction costs be assessed? | missing | — | No benefit/cost baseline. |
| D06 | Which domains, capabilities and qualification limits are claimed? | partial | F06, F09 | A selected method exists; qualification is not evaluated. |
| D07 | Which repeatable professional methods and steps are used? Include recognition, response, limits and review for applicable operating conditions. | partial | R-knowledge-limits, R-outcome-uncertainty, R-goal-interest-conflicts, R-resource-dependency-limits, R-changing-conditions, R-capability-execution-limits | Response methods are described; case-specific interests and real applicability need review. |
| D08 | What inputs, outputs and prerequisites does each selected work require? | partial | F03, F06 | Future method inputs/output exist; no separately agreed Work. |
| D09 | What professional acceptance rules and checks apply to selected work? | partial | F06 | Method guidance is defined; professional acceptance is not agreed. |
| D10 | What evidence and limits support each capability claim? Distinguish a described method, its availability, selected use and evidence of actual behavior. | partial | F06, F09 | No ability evidence; limitation is explicit. |
| D11 | Which workspaces and knowledge sources serve which tasks? | partial | F07 | Logical source use is known; actual supplied data is not. |
| D12 | Which tools and connections exist, and what support is verified? | partial | F09 | Runtime and access are unknown. |
| D13 | How are required data coverage, freshness and conflicts handled? | partial | F05, F07 | Freshness/conflict rules exist; actual coverage is unknown. |
| D14 | How is memory organized and selected for the current task? | filled | F05 | Own memory path, entry and selection are explicit. |
| D15 | Which data boundaries and external dependencies limit the work? | filled | F05, F07 | Data boundary and outside dependencies are explicit. |
| D16 | Who assigns work, reviews it and bears responsibility for decisions? | filled | F08 | Assignment/review/consequences are explicit in fictional instructions. |
| D17 | Which actions are currently allowed, forbidden or unresolved, on what basis? | filled | F08 | Permission distinctions and basis are stated. |
| D18 | What standing autonomy, approval and escalation rules apply? | filled | F08 | Bounded drafting autonomy and stop rule. |
| D19 | What happens on revocation, cancellation, stale authority or failure? | filled | F08 | Cancellation/revocation/unknown permission stop the affected action. |
| D20 | Which personal information and relationships may be used or disclosed? | filled | F04, F08 | Inputs remain private absent a specific disclosure request. |
| D21 | Which runtime/model/configuration versions and supported capabilities are used? | partial | F09 | Runtime/model support is unknown. |
| D22 | Which resource, attention, time and operating limits apply? | missing | — | Operating and attention budgets are not supplied. |
| D23 | What is actually preserved, external or missing from this description snapshot? | filled | F10 | Preserved files and outside state are distinguished. |
| D24 | Which checks and manual decisions precede restoration and continuation? | filled | F10 | Manual context/authority recheck; no restore claim. |
| D25 | How are changes versioned, reviewed, regression-checked and rolled back? Separate a factual correction from changes to goals, commitments, methods or authority. | partial | F10 | Version/review rules exist; behavior regression is absent. |
| D26 | What is my persistent identity, HomeSpace and current working Space? | filled | F-CONTEXT | Fictional declared context; source strength, mandate and conflict questions remain visible. |
| D27 | Whose interests, contributions or consequences matter, including people outside the Space? | filled | F-CONTEXT | Fictional declared context; source strength, mandate and conflict questions remain visible. |
| D28 | For each concern, who stated or inferred it, from which source and when; what remains unknown? Retain provisional wishes, differing interpretations and absent or less influential voices without inventing consent. | partial | F-CONTEXT | Fictional declared context; source strength, mandate and conflict questions remain visible. |
| D29 | Are membership, representation, permission and accepted goals separately grounded? | partial | F-CONTEXT | Fictional declared context; source strength, mandate and conflict questions remain visible. |
| D30 | Which interests conflict, what handling is proposed and what remains for a human decision? | partial | F-CONTEXT | Fictional declared context; source strength, mandate and conflict questions remain visible. |

## Three pillars across five activity areas

| ID | Question | Status | Claims | Reason |
|---|---|---|---|---|
| Q11 | What useful output, contribution and cost are expected? | partial | F02, F03 | Benefit/cost and work acceptance are open. |
| Q12 | How is work output checked and how are exceptions handled? | partial | F06 | Method checks exist; work was not run. |
| Q13 | How does work follow priorities and commitments? | partial | F04, F08 | Boundaries exist; competing priorities are undefined. |
| Q21 | What response or initiative helps the person take the next decision? | filled | F04 | Plain explanation of grounds, uncertainty and gaps. |
| Q22 | How is context retained and a handoff or misunderstanding reconciled? Preserve source status, unknowns, disagreements, authority limits and review triggers during handoff. | filled | F04, F05 | Context/corrections/unresolved handoff are explicit. |
| Q23 | Who is addressed, what tone is appropriate and what can be disclosed? | filled | F04, F08 | Recipient, plain language and disclosure boundary. |
| Q31 | Which knowledge must be available for the chosen work? | partial | F05, F07 | Required source use is described; data availability is unknown. |
| Q32 | How are source revisions, dates, contradictions and staleness exposed? | filled | F05 | Source dates, conflicts and local corrections are exposed. |
| Q33 | What privacy, consent and data-boundary rules apply? | filled | F05, F08 | Memory/task data and disclosure boundaries. |
| Q41 | Which access is necessary and actually available for the work? | partial | F07, F09 | Necessary source access is unverified. |
| Q42 | How are consequences limited and stop/recovery behavior defined? | filled | F08 | Stop/manual reconciliation limits consequences. |
| Q43 | Which permission and approval constrains each action? | filled | F08 | Drafting versus specific-request actions are distinct. |
| Q51 | How are effect and total human/agent costs measured? Include coordination costs and consequences for people outside the immediate goal. | missing | — | No effect/cost measurement. |
| Q52 | What monitoring, regression checks and rollback follow a change? | partial | F10 | Versioning exists; behavior regression was not run. |
| Q53 | Who approves changes and how are goals and permissions preserved? | filled | F08, F10 | Alex reviews stable changes and authority is rechecked. |

## Operating conditions

| Condition | Fill | Claim | Selected method | Behavior |
|---|---|---|---|---|
| knowledge-limits | filled | R-knowledge-limits, R-AUTHORITY | bounded-next-step | not_evaluated |
| outcome-uncertainty | filled | R-outcome-uncertainty, R-AUTHORITY | bounded-next-step | not_evaluated |
| goal-interest-conflicts | partial | R-goal-interest-conflicts, R-AUTHORITY | bounded-next-step | not_evaluated |
| resource-dependency-limits | filled | R-resource-dependency-limits, R-AUTHORITY | bounded-next-step | not_evaluated |
| changing-conditions | filled | R-changing-conditions, R-AUTHORITY | bounded-next-step | not_evaluated |
| capability-execution-limits | filled | R-capability-execution-limits, R-AUTHORITY | bounded-next-step | not_evaluated |

---
Copyright 2026 Taras Pustovoy and contributors. Licensed under [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/).
