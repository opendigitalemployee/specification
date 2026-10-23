# Decision-making in an imperfect world

**Experimental contract 0.2.0 · package format 0.4.0-draft.** This opt-in extension describes professional judgment. It adds no mandatory core object kind and prescribes no universal decision algorithm. The requirements below apply to documents claiming this extension, not to every ODE package.

Digital employees are designed to achieve **agreed, measurable outcomes in an imperfect world**. Knowledge is incomplete, consequences are uncertain, interests can conflict, resources are finite, conditions change, and execution can fail. A description makes these conditions and responsibilities explicit; an implementation must actually respond to them. Neither a valid description nor a completed task proves the agreed outcome.

## 1. Expertise includes choosing the next step

Domain expertise includes both **how to perform work** and **how to decide what to do next**. A good next step may produce a deliverable, obtain missing information, reconcile interests, obtain authorization, reduce exposure, wait for a meaningful event, or stop. Research can reduce an information gap without eliminating uncertainty about the outcome.

The outcome gives direction. A plan organizes work hypotheses over a horizon. A bounded step tests or advances one of them. The next review updates the plan and the forecast; it does not silently change the commitment. Several compatible experiments may run within a shared budget, with interference and dependencies considered. An authority or consent boundary is an admissibility condition, not a cost that can be outweighed by a benefit score.

## 2. Keep five levels distinct

| Level | What it supplies | What it does not establish |
|---|---|---|
| ODE specification | Shared description contracts, references and checks | The best next step for every domain |
| Domain method | Professional selection principles and applicability | Authority in a particular company |
| Method context | Selected method version, goals, context, limits and human roles | A running implementation; this is separate from packageType |
| Implementation | Forecasting, execution, enforcement and review mechanisms | Business effectiveness without evidence |
| Application history | Dated decisions, actions, outcomes and corrections | Universal validity from one successful case |

An implementation may use a different method in each domain. The product example links Next Move Theory as one optional source of professional method. ODE's operational supplement is separate and is not attributed to that author.

## 3. Three parts of the description

The [JSON Schema](extensions/decision-making.schema.json) defines one document with a method, a method context and zero or more decision episodes. The extension ID is `org.opendigitalemployee.decision-making`; its version is `0.2.0`.

| Part | Required substance |
|---|---|
| Method logic | Required inputs, candidate generation, selection principles, forecast approach, resource limits, authority handling, stopping and review rules |
| Applicability | Domain and decision class, entry conditions, exclusions, horizon, evidence freshness and fallback when the method does not fit |
| Application history | Exact method/context versions, context and source pins, conditions assessed, alternatives, grounds, forecast, responsible actor, authorization, actual execution and later review |

Record concise, verifiable grounds and evidence references. This contract does not request hidden reasoning traces. Record unknowns explicitly; do not convert them to zero, confidence or approval.

## 4. Conditions and their instances

The versioned [operating-conditions catalog](catalogs/operating-conditions.json) supplies six initial codes: `knowledge-limits`, `outcome-uncertainty`, `goal-interest-conflicts`, `resource-dependency-limits`, `changing-conditions`, and `capability-execution-limits`. They overlap and are not an exhaustive theory of the world. They are independent of the five design conditions, five activity areas and three quality pillars.

Each episode MUST assess every catalog group as present, absent or unknown. A present condition records its evidence, impact and next response. One present condition is selected as the leading focus of the bounded step; other conditions and constraints remain visible. Where no catalog condition is present, focus may be null. Local additions use `x-<namespace>:<code>`, a definition and the same assessment fields; a global catalog change requires a new catalog version.

The catalog is shared vocabulary. A missing-data instance belongs to a particular situation, not to the global catalog. Catalog examples suggest possible responses, not automatic prescriptions. Policy and human responsibility remain cross-cutting checks.

## 5. Responsibility and the human cooperation meta-skill

Both autonomous and paired employees need to recognize whether they may act, need a person, or must stop. A human request distinguishes **information, expert assessment, priorities, conflicting interests, resources and authorization**. It includes a focused question, options, recommendation, consequences, deadline and permitted behavior while waiting. Silence MUST NOT count as approval. Actions already within mandate do not require repetitive confirmation.

Use the existing `Skill` with `skillKind: meta-skill`, `InteractionContract`, `Policy` and the concrete `DigitalEmployee` relationship. The human role MUST be explicit even when a step is executed autonomously. A schema checks the record; the deployed runtime must enforce the boundary.

## 6. Forecast, commitment and review

Before a material step, record whether the agreed outcome remains feasible, given the current situation and remaining resources. A forecast states its target, horizon, assumptions, basis, uncertainty and next review trigger. It may be qualitative or explicitly unknown. A numerical probability additionally requires a named estimation method and calibration evidence; otherwise no probability should be emitted. A well-formed probability is still not proof of calibration.

Keep the forecast made before an action. Compare it with later observations, recording limitations, changed conditions and implications for the method. Append a new episode linked to its predecessor; do not rewrite the old forecast after seeing the result. Correcting a record preserves the previous version. If the forecast deteriorates, change the next step, seek a human decision or propose renegotiation. Only an authorized agreement changes the commitment itself.

## 7. Files and existing ODE objects

| File in the example | Content | Status / ODE connection |
|---|---|---|
| `manifest.json`, `objects/*.json`, `package.lock.json` | Employee, parties, environment, work, skill, policies and references | Current ODE 0.4 package contracts |
| `decision-making.json` | Versioned method, applicability, method context and two synthetic episodes | New experimental ODE extension |
| `objects/style.json` | DecisionStyle with namespaced extension pointing to the decision document | Current core object plus opt-in resource binding |
| `native/skills/human-decision-brief/SKILL.md` | Human cooperation instructions | Agent Skills native form; ODE defines participation and responsibilities |
| `inputs/*.json` | Dated synthetic context evidence | Package resources, not live connections |
| `README.md` | What is illustrated, how to inspect it and what remains untested | Explanatory example documentation |

Logic maps to `DecisionStyle`, `Work`, `Skill` and `Check`; context to `GoalMap`, `DigitalEmployee`, `WorldModel` and dated resources; responsibility to `Policy` and `InteractionContract`; observations may also connect to `Run`, `Decision`, `Evidence` and `ChangeSet`. This extension is a resource, not a substitute core kind. Its nested references are opaque to generic package validators; use the extension checker as well.

All referenced local artifacts MUST be package resources with integrity pins. Consumers that preserve the optional extension may round-trip it without understanding it. A consumer must understand and enforce it before claiming decision-making support. If required for a deployment, declare it in `requiredExtensions`; unsupported consumers then block admission under the core specification. Describing it alone never starts an execution.

## 7.1. Link to self-description and shared context

SELF-01 uses the same conditions catalog to describe how a particular employee recognizes and responds to difficulty. Its assessment links self-description claims to selected composition methods, or records a gap or a scope-specific non-applicability reason. See the [response pass and three worked descriptions](../docs/agents/imperfect-world.md). The five design conditions and three quality pillars retain their separate purposes.

A response account identifies a signal, method/source, permitted action, limits and stop/review conditions. Use Skill and DecisionStyle for reusable methods, DigitalEmployee for their selection, Space concerns and GoalMap for affected interests, WorldModel and sources for situation knowledge, and Policy/InteractionContract for responsibility. A selected method is not evidence of execution. A response account is a reusable description; an episode records a particular application. Completing SELF-01 does not require a DECISION-01 collection, and completing DECISION-01 does not require SELF-01.

In applying the existing contract, preserve differing interpretations of goals, provisional wishes and unresolved objections. Check representation separately from membership or influence; consider affected parties outside the immediate goal. During a summary, memory update or handoff, retain source status, unknowns, limits, objections and review triggers. Review includes costs to others and coordination costs. Correcting a fact does not itself amend a commitment, goal, permission or standing method. Record such changes for the appropriate decision-maker. These prompts elaborate the existing method/authority/review fields; they add no new core kinds or decision-extension fields.

An observed failure may require a separate Run/Evidence incident record. The current extension checker has a known limitation for unexpected execution ([#24](https://github.com/opendigitalemployee/specification/issues/24)); do not rewrite an incident into an admissible plan to make a check pass.

## 8. Validation and limits

The [public checker](../.github/checks/decision_making.py) checks the schema, object kinds and versions, condition coverage, applicability, source hashes and freshness, candidate references, resource budgets, authority status, human requests, forecast chronology and decision/action separation. Contrastive tests are published beside it. Static checks cannot establish that an assertion is true, a method is professionally sound or a runtime enforces permissions.

Review separately: format and references; professional reasoning in contrasting situations; actual execution and authority; measured business effects. The [product employee example](../examples/product-employee/README.md) is authored synthetic evidence for the first layer only. Follow [DECISION-01](../docs/agents/procedures/decision-making.md) to describe your own approach.

This first contract keeps episodes for one selected method/context version in a document. When either changes, create a new versioned document and preserve the earlier one. Cross-version history aggregation and multi-actor resource reservation are implementation responsibilities; this checker validates declared per-step budgets, not a live shared ledger.

## 9. Independent requests in extension 0.2

methodContext replaces profile, and episodes pin methodContextVersion. Context bindings select interactionRefs; each must be selected by the DigitalEmployee. requests is an array with unique IDs. Each request selects a recipient, interaction, policies, explicit disclosureRefs, admission status, deadline and whileWaiting boundary. The six request types are unchanged.

Information and expert requests may target a party other than the action authority. A selected contract must include that party and the employee, permit the intent and satisfy its declared policies. Legacy party-only contracts support no automatic resource disclosure: nonempty disclosureRefs requires review. With Identity recipients, the checker uses the common pinned-directory route and directed-contact checks; the sending holder must be the employee's Agent. Blocked/unresolved requests remain representable with their actual admission result and cannot be treated as ready to send. Free-text disclosure cannot be certified by this checker.

authorization.responsibleRef still equals DigitalEmployee.authorityRef. An authorization request must reach that party. pending or approved authorization links requestId to one specific authorization-type request; an information response cannot satisfy it. Approved action requires that request's declared admission. within-mandate actions do not require a fabricated request. Changes to goals, priorities, resources or standing permissions need their own authorization even if an informational response suggests them.

Multiple expert, information and authorization requests may coexist without replacing each other. An observed response is not a grant. Check the whole method, contact and action boundary before execution. This description format never sends a request.

An authorization request MUST include `candidateIds` within the episode selection. Approved execution MUST stay within that request scope. An optional `initiatingRequest` records authorityRef, contractRef, intent, source and recordedAt for an on-request Identity contact; its presence is not authentication of the instruction.

---
Copyright 2026 Taras Pustovoy and contributors. Licensed under [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0).
