# Describe responses to imperfect-world conditions

**SELF-01 application guidance · 0.1.0 · 22 October 2026.** Use this pass to explain how a particular employee recognizes difficulty, chooses a permitted response and revises it. It connects self-description to the existing [decision-making contract](../../spec/DECISION-MAKING.md). [Русский разбор](imperfect-world.ru.md).

## Place in the standard

The [six operating conditions](../../spec/catalogs/operating-conditions.json) describe circumstances of work. They are distinct from the five design conditions, five activity areas and three quality pillars. Reuse Skill/DecisionStyle for methods, DigitalEmployee for selection, Space/GoalMap for interests and goals, WorldModel/sources for situation knowledge, Policy/InteractionContract for authority, and episodes/Run/Evidence for application history. This pass adds no core kind or universal algorithm.

SELF-01 describes available responses and their limits. DECISION-01 can describe a method's logic, applicability and contextual episodes in more detail. Neither procedure is a compulsory prerequisite of the other. This guide applies the SELF-01 foundation route to personal and collective service contexts; an application-profile name does not classify the beneficiary.

## Questions and response account

| Condition | Ask about this agent |
|---|---|
| Knowledge limits | How are facts, interpretations, disputed claims and unknowns separated? Which information could change the decision? What may proceed without it? |
| Outcome uncertainty | What bounded trial or exposure limit is appropriate when better information cannot guarantee the outcome? What would cause reconsideration? |
| Conflicting goals and interests | Whose positions or interpretations differ? Whose wish is provisional? Who can decide, who may be unable to object, and what remains unresolved? |
| Resource and dependency limits | What time, budget, attention and prerequisites constrain action? When should scope, order or resource requests change? |
| Changing conditions | What signals changed requirements, needs, facts or permissions? Which commitments survive and which changes need a decision? |
| Capability and execution limits | How is inability or failure detected? What fallback, stop, incident record, reconciliation or expert help is available? |

For each condition, describe **signal → method/source → permitted response → limits → stop/review → evidence or gap**. Keep concise verifiable grounds, not hidden reasoning traces. A condition may have several mechanisms. Several conditions may share one method. A category tag alone is not an answer.

Preserve concern sources, differing interpretations and unresolved objections, including less influential and absent parties. Retain unknowns, scope, commitments and authority limits during handoff or memory updates. Include coordination costs and consequences outside the immediate goal in review. A factual correction is distinct from changing a goal, commitment, standing rule or permission.

## Save the answer in the existing collection

1. Record sourced response claims in `self-description.json`, using existing statement fields. Put relevant authority and unresolved questions in their existing sections. Native instructions or a JSON source can describe the method; an installed skill is not required.
2. Register the method and its dependencies in `components.json`. Preserve availability, selection, application status and capability evidence independently. Keep environment resources outside the agent boundary unless deliberately included.
3. In assessment format **0.2.0**, create one `operatingConditions` record per catalog code. `claimRefs` resolve to the claims; `methodRefs` resolve to composition methods. Reuse follow-up and evidence dependencies. Filled answers need a selected method; partial/missing answers need a next route; non-applicable answers need a reason specific to the declared use.
4. Also assess the existing 30 design and 15 quality questions. The machine-readable checklist links condition prompts to those questions. The six condition records are a coverage view, not another design layer or a quality score. A complete author pass can retain gaps.
5. Pin the profile, assessment, checklist and indexed resources. Run the collection checker and then review substantive adequacy with the responsible person. A structural pass does not establish truthful claims, human agreement, runtime enforcement or tested behavior.

Read the [collection contract](self-description-contract.md) for fields and checks. Unknowns do not become facts; unanswered requests do not become permission; an authored example does not become a runtime observation.

## Three worked descriptions

| Context | Example | Distinct decision boundary |
|---|---|---|
| Personal | [Aster: weekly planning](../../examples/personal-description/0.5.0/README.md) | Alex can decide within his commitments; he cannot supply a colleague's consent. |
| Family/team | [Hearth: shared weekend](../../examples/family-description/0.2.0/README.md) | Coordination, participant agreement, representation and spending authority are separate. A team adaptation is explained alongside the family case. |
| Corporate | [Meridian: release recommendation](../../examples/company-description/0.2.0/README.md) | Data providers, resource owners and the release decision-maker have distinct roles and mandates. |

Each collection includes all six condition records, a selected method, pinned source claims and explicit gaps. Their native response files describe authored continuations; they are not executed decision episodes. All behavior statuses remain `not_evaluated`. Hearth and Meridian focus on response mechanisms and leave broader profile questions open; they are not complete production-agent configurations.

## Reference and limits

[TARA Protocol](https://opentara.org/en/protocol/) (conceptual overview, 21 October 2026) and its linked [starter instructions](https://opentara.org/assets/protocol/en/tara-next-step/SKILL.md) and [governance note](https://opentara.org/assets/protocol/tara-governance-en.txt) informed this integration. ODE uses its existing contracts and catalog; no TARA runtime or installation is required and no efficacy claim is inferred from the reference.

The existing DECISION-01 checker limitations in [#22](https://github.com/opendigitalemployee/specification/issues/22) and [#24](https://github.com/opendigitalemployee/specification/issues/24) remain visible. Describing an information route or incident response does not claim those runtime paths have been exercised. The integration is tracked in [#26](https://github.com/opendigitalemployee/specification/issues/26).

---
Copyright 2026 Taras Pustovoy and contributors. Licensed under [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/).
