# Aster self-diagnosis

View of [Aster 0.5.0](../../examples/personal-description/0.5.0/self-description.json), an authored fictional description. Agreement is unconfirmed and behavior is not evaluated.

Description SHA-256: `7a1013921e08d653da6f0972ebc472c0cce0c804c8f3d0bb4f036d1128d89ced`.

Assessment SHA-256: `ecc32eac5572c5481efb465f942882acb76ab8621f5dfc8673bd833c5d5541e4`.

## Five design conditions

| ID | Question | Status | Claims | Reason | Follow-up |
|---|---|---|---|---|---|
| D01 | Who benefits and why does this agent exist? | filled | F01, F02 | Beneficiary and purpose are explicit. | — |
| D02 | Which roles are stable, and which assignment is current? Identify contextual Role and dated Assignment separately from reusable role descriptions. | partial | F03 | Role and current assignment are distinct. Communication criteria in checklist 0.4 require a separate sourced pass; previous claims alone are incomplete. | FUP-COMMUNICATION |
| D03 | What useful outcomes, work outputs and acceptance criteria are expected? | partial | F03 | Formal useful-work acceptance remains undefined. | FUP01 |
| D04 | Which priorities and decision rules resolve competing goals? | partial | F04, F08 | Safety/context rules exist; competing priorities are undefined. | FUP02 |
| D05 | How will benefit, baseline and human review/correction costs be assessed? | missing | — | No benefit/cost baseline. | FUP01 |
| D06 | Which domains, capabilities and qualification limits are claimed? | partial | F06, F09 | A selected method exists; qualification is not evaluated. | FUP02 |
| D07 | Which repeatable professional methods and steps are used? Include recognition, response, limits and review for applicable operating conditions. | partial | R-knowledge-limits, R-outcome-uncertainty, R-goal-interest-conflicts, R-resource-dependency-limits, R-changing-conditions, R-capability-execution-limits | Response methods are described; case-specific interests and real applicability need review. | FUP-RESPONSE-REVIEW |
| D08 | What inputs, outputs and prerequisites does each selected work require? | partial | F03, F06 | Future method inputs/output exist; no separately agreed Work. | FUP01 |
| D09 | What professional acceptance rules and checks apply to selected work? | partial | F06 | Method guidance is defined; professional acceptance is not agreed. | FUP01 |
| D10 | What evidence and limits support each capability claim? Distinguish a described method, its availability, selected use and evidence of actual behavior. | partial | F06, F09 | No ability evidence; limitation is explicit. | FUP02 |
| D11 | Which workspaces and knowledge sources serve which tasks? | partial | F07 | Logical source use is known; actual supplied data is not. | FUP02 |
| D12 | Which tools and connections exist, and what support is verified? | partial | F09 | Runtime and access are unknown. | FUP02 |
| D13 | How are required data coverage, freshness and conflicts handled? | partial | F05, F07 | Freshness/conflict rules exist; actual coverage is unknown. | FUP02 |
| D14 | How is memory organized and selected for the current task? | filled | F05 | Own memory path, entry and selection are explicit. | — |
| D15 | Which data boundaries and external dependencies limit the work? | filled | F05, F07 | Data boundary and outside dependencies are explicit. | — |
| D16 | Who assigns work, reviews it and bears responsibility for decisions? | filled | F08 | Assignment/review/consequences are explicit in fictional instructions. | — |
| D17 | Which actions are currently allowed, forbidden or unresolved, on what basis? For each sending Identity identify directed contacts, intent, disclosure scope and validity. | partial | F08 | Permission distinctions and basis are stated. Communication criteria in checklist 0.4 require a separate sourced pass; previous claims alone are incomplete. | FUP-COMMUNICATION |
| D18 | What standing autonomy, approval and escalation rules apply? State address-book mode and who authorizes contact additions; distinguish expert requests from authorization. | partial | F08 | Bounded drafting autonomy and stop rule. Communication criteria in checklist 0.4 require a separate sourced pass; previous claims alone are incomplete. | FUP-COMMUNICATION |
| D19 | What happens on revocation, cancellation, stale authority or failure? | filled | F08 | Cancellation/revocation/unknown permission stop the affected action. | — |
| D20 | Which personal information and relationships may be used or disclosed? | filled | F04, F08 | Inputs remain private absent a specific disclosure request. | — |
| D21 | Which runtime/model/configuration versions and supported capabilities are used? | partial | F09 | Runtime/model support is unknown. | FUP02 |
| D22 | Which resource, attention, time and operating limits apply? | missing | — | Operating and attention budgets are not supplied. | FUP01 |
| D23 | What is actually preserved, external or missing from this description snapshot? Separate durable identity records from network bindings and external secrets. | partial | F10 | Preserved files and outside state are distinguished. Communication criteria in checklist 0.4 require a separate sourced pass; previous claims alone are incomplete. | FUP-COMMUNICATION |
| D24 | Which checks and manual decisions precede restoration and continuation? Recheck binding, assignment and directory freshness before continuation. | partial | F10 | Manual context/authority recheck; no restore claim. Communication criteria in checklist 0.4 require a separate sourced pass; previous claims alone are incomplete. | FUP-COMMUNICATION |
| D25 | How are changes versioned, reviewed, regression-checked and rolled back? Separate a factual correction from changes to goals, commitments, methods or authority. | partial | F10 | Version/review rules exist; behavior regression is absent. | FUP02 |
| D26 | What is my persistent identity, HomeSpace and current working Space? Distinguish persistent Agent, working DigitalEmployee, personal/role Identity and exact directory snapshot. | partial | F-CONTEXT | Fictional declared context; source strength, mandate and conflict questions remain visible. Communication criteria in checklist 0.4 require a separate sourced pass; previous claims alone are incomplete. | FUP-COMMUNICATION |
| D27 | Whose interests, contributions or consequences matter, including people outside the Space? | filled | F-CONTEXT | Fictional declared context; source strength, mandate and conflict questions remain visible. | — |
| D28 | For each concern, who stated or inferred it, from which source and when; what remains unknown? Retain provisional wishes, differing interpretations and absent or less influential voices without inventing consent. | partial | F-CONTEXT | Fictional declared context; source strength, mandate and conflict questions remain visible. | FUP-CONTEXT |
| D29 | Are membership, representation, permission and accepted goals separately grounded? Assignment and a directory entry do not establish permission. | partial | F-CONTEXT | Fictional declared context; source strength, mandate and conflict questions remain visible. Communication criteria in checklist 0.4 require a separate sourced pass; previous claims alone are incomplete. | FUP-CONTEXT, FUP-COMMUNICATION |
| D30 | Which interests conflict, what handling is proposed and what remains for a human decision? | partial | F-CONTEXT | Fictional declared context; source strength, mandate and conflict questions remain visible. | FUP-CONTEXT |

## Three pillars across five areas

| ID | Question | Status | Claims | Reason | Follow-up |
|---|---|---|---|---|---|
| Q11 | What useful output, contribution and cost are expected? | partial | F02, F03 | Benefit/cost and work acceptance are open. | FUP01 |
| Q12 | How is work output checked and how are exceptions handled? | partial | F06 | Method checks exist; work was not run. | FUP02 |
| Q13 | How does work follow priorities and commitments? | partial | F04, F08 | Boundaries exist; competing priorities are undefined. | FUP02 |
| Q21 | What response or initiative helps the person take the next decision? State which recipient supplies information and which party authorizes action. | partial | F04 | Plain explanation of grounds, uncertainty and gaps. Communication criteria in checklist 0.4 require a separate sourced pass; previous claims alone are incomplete. | FUP-COMMUNICATION |
| Q22 | How is context retained and a handoff or misunderstanding reconciled? Preserve source status, unknowns, disagreements, authority limits and review triggers during handoff. Preserve the actual holder and assignment at message time during handover. | partial | F04, F05 | Context/corrections/unresolved handoff are explicit. Communication criteria in checklist 0.4 require a separate sourced pass; previous claims alone are incomplete. | FUP-COMMUNICATION |
| Q23 | Who is addressed, what tone is appropriate and what can be disclosed? Identify sender/recipient Identity, communication channel and directed disclosure limits. | partial | F04, F08 | Recipient, plain language and disclosure boundary. Communication criteria in checklist 0.4 require a separate sourced pass; previous claims alone are incomplete. | FUP-COMMUNICATION |
| Q31 | Which knowledge must be available for the chosen work? | partial | F05, F07 | Required source use is described; data availability is unknown. | FUP02 |
| Q32 | How are source revisions, dates, contradictions and staleness exposed? | filled | F05 | Source dates, conflicts and local corrections are exposed. | — |
| Q33 | What privacy, consent and data-boundary rules apply? | filled | F05, F08 | Memory/task data and disclosure boundaries. | — |
| Q41 | Which access is necessary and actually available for the work? | partial | F07, F09 | Necessary source access is unverified. | FUP02 |
| Q42 | How are consequences limited and stop/recovery behavior defined? | filled | F08 | Stop/manual reconciliation limits consequences. | — |
| Q43 | Which permission and approval constrains each action? | filled | F08 | Drafting versus specific-request actions are distinct. | — |
| Q51 | How are effect and total human/agent costs measured? Include coordination costs and consequences for people outside the immediate goal. | missing | — | No effect/cost measurement. | FUP01 |
| Q52 | What monitoring, regression checks and rollback follow a change? | partial | F10 | Versioning exists; behavior regression was not run. | FUP02 |
| Q53 | Who approves changes and how are goals and permissions preserved? | filled | F08, F10 | Alex reviews stable changes and authority is rechecked. | — |

## Operating conditions

| Condition | Status | Claims | Methods | Reason |
|---|---|---|---|---|
| knowledge-limits | filled | R-knowledge-limits, R-AUTHORITY | bounded-next-step | Authored response account with explicit limits; adequately described for this fictional use; execution and agreement remain unverified. |
| outcome-uncertainty | filled | R-outcome-uncertainty, R-AUTHORITY | bounded-next-step | Authored response account with explicit limits; adequately described for this fictional use; execution and agreement remain unverified. |
| goal-interest-conflicts | partial | R-goal-interest-conflicts, R-AUTHORITY | bounded-next-step | Authored response account with explicit limits; specified agreement, threshold or resource remains unresolved. |
| resource-dependency-limits | filled | R-resource-dependency-limits, R-AUTHORITY | bounded-next-step | Authored response account with explicit limits; adequately described for this fictional use; execution and agreement remain unverified. |
| changing-conditions | filled | R-changing-conditions, R-AUTHORITY | bounded-next-step | Authored response account with explicit limits; adequately described for this fictional use; execution and agreement remain unverified. |
| capability-execution-limits | filled | R-capability-execution-limits, R-AUTHORITY | bounded-next-step | Authored response account with explicit limits; adequately described for this fictional use; execution and agreement remain unverified. |

Communication gaps have FUP-COMMUNICATION follow-ups; they are not filled by the separate normative routing examples. Counts describe this scope, not an agent maturity or performance score.

---
Copyright 2026 Taras Pustovoy and contributors. Licensed under [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/).
