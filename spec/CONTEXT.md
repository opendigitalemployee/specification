# Identity, spaces and stakeholders

Normative companion to [the package specification](SPECIFICATION.md), format `0.4.0-draft`. Exact JSON shapes are in [object.schema.json](schema/object.schema.json). The current checker accepts only 0.4; previous draft tags preserve historical contracts.

## DigitalEmployee and Agent

`DigitalEmployee` replaces `ClientAgent`. It selects a professional foundation, served party, environment and work. Its `agentRef` and `spaceRef` are optional as a pair: either both are absent or both select exact versions. A base design may omit persistent context; a description claiming a persistent agent and its working Space MUST supply both. Missing context remains a self-diagnosis gap, not an invented identity.

`Agent` is the persistent agent identity across work configurations, names and runtimes. Its envelope ID identifies the agent; `homeSpaceRef` selects exactly one current primary home. Optional aliases and description describe the persistent subject. Addressing belongs to Identity and its bindings; see [COMMUNICATION.md](COMMUNICATION.md).

**HomeSpace** means the Space selected as an agent's primary home. It is a relationship, not another kind or an exclusive category of Space. Several agents can share a home. The same Space may be a home for one agent and a working context for another. A change of DigitalEmployee, environment or deployment does not itself move the home.

When the referenced home is included, it MUST contain an active membership of that exact Agent. The included working Space selected by a DigitalEmployee MUST also contain that identity as an active member. A working Space may differ from the HomeSpace. External exact references are permitted under ordinary package dependency rules; until resolved, their membership relations are not verified.

The Agent home reference is authoritative for which Space is selected as home. Space membership records describe admission separately. Disagreement is an error, not an instruction to overwrite either record. A move requires updated versions and pins; previous records must not silently reinstate an old home.

## Space and membership

`Space` has a purpose, `responsiblePartyRef`, membership records, stakeholder records and a scoped stakeholder-review record. Optional environment, goal and policy references connect it to existing objects. The responsible party may be a person, family, team, organization or another named Party; a legal organization identifier is not required.

Space responsibility, object ownership, service to a beneficiary, authority over an employee and control of an Environment are separate relationships. Space membership MUST NOT be interpreted as permission, a work assignment, a representation mandate or automatic access to connected resources. No rights propagate from diagram containment.

A membership contains a local unique ID, a `memberRef` to Party, Organization or Agent, a status (`proposed`, `active`, `retired`) and a basis. Each exact member appears once per Space version. Optional `roleLabel` is an explanation; it does not instantiate Role or establish authority.

Space can link several Environments. Environment retains its controller and WorldModel/resource links. Private observations remain in their permitted sources or WorldModel scope. Sharing a Space does not expose those sources.

An `environment` package may use `entrypoints.spaces` as its root without an Environment root. This supports a small local registry containing only a Space, its parties and identities. An environment connection, mailbox or server is not mandatory.

## Stakeholder records

Each record in `Space.spec.stakeholders` contains:

| Field | Meaning |
|---|---|
| `id` | Unique record ID within this Space version |
| `partyRef` or `unresolvedParty` | Exactly one: an exact Party/Organization reference, or a description with identity and existence status |
| `aboutRef` | Optional exact Space, DigitalEmployee, Work, GoalMap or Decision; when absent, the containing Space is the scope |
| `relevance` | Nonempty, nonexclusive explanatory labels for why the party matters |
| `concerns` | One or more concerns, each with a local ID, statement, basis and handling |
| `representation` | Optional representative, scope, status and a separate mandate reference |

Useful relevance labels include `receives-result`, `contributes`, `enables-work`, `influences-decision` and `may-bear-consequence`. They are an open descriptive vocabulary, not an authority taxonomy. Existing serves/authority/controller references remain the sources for those declared relationships; a duplicate label cannot replace them.

A stakeholder need not be a member, employee or user of the Space. A person may have several interests and relationships without acquiring multiple identities. Collective Party records MUST NOT erase material individual differences. A described unnamed group is not automatically one organization or a claim of unanimous agreement.

`unresolvedParty.identityStatus` distinguishes unknown identity, partial knowledge and a group whose members are not enumerated. `existenceStatus` distinguishes an observed party, an intended future party and unconfirmed existence. Unknown names do not turn observed people into future people.

A concern basis states `kind` (`stated`, `observed`, `inferred`, `disputed`), a nonempty source description, a timestamp and optional attribution/evidence references. Source text may identify a bounded observation or document without requiring a new Source object. Use an evidence reference when machine-resolvable evidence is needed. Source completeness and truth require substantive review.

Optional `effectStatus` distinguishes a possible consequence, a reported effect and an observed effect. An inference MUST NOT be presented as the person's expressed preference or as an observed consequence. Conflicting claims should retain their separate bases; `conflictsWith` links concern IDs within this Space. IDs must resolve and cannot refer to themselves.

`handling` states an action and status: `open`, `considered` or `resolved`. Optional work, policy and check references connect it to action. A resolved concern MUST select a Decision. Its presence establishes traceability, not proof that everyone agreed or that the decision was authorized. The concern itself does not create an accepted goal.

A representation record distinguishes `unverified`, `recorded` and `revoked`. A recorded representation MUST cite a Policy or Decision through `mandateRef`, with explicit scope. The checker cannot authenticate the mandate. A contact name or family/team membership does not establish representation.

The map describes people and collective parties. Effects on technical resources or models should reference those objects through the relevant description or WorldModel records; do not reclassify them as people or assert an agent's subjective interests from its executor status.

## Review and human work

`stakeholderReview` records status, scope and limitations. `reviewed` additionally requires a reviewer reference and timestamp. It means the author declares a review of that scope, not that a validator certifies complete stakeholder discovery or agreement.

Contextual Work (outside DNA) MUST identify each contribution's performer. A `human` performer resolves to Party with category `person`; `agent` and `other-agent` resolve to DigitalEmployee; `system` resolves to Connection. Reusable DNA work may leave performers unbound. Permission is established separately, with authority/policy references where needed.

InteractionContract participants now have a typed `participantRef` and a described `contribution`, with optional authority/policy references. This makes the person and the employee explicit without introducing HumanEmployee, a personal dossier or Project/Workflow.

## Structural verification

Checks cover schemas, exact references and kinds, identity/Space membership consistency, unique local IDs, concern links, required bases, representation and resolution references, performer types, inventory and hashes. External references remain unresolved dependencies. Review quality, actual agreement, permission enforcement, stakeholder completeness and runtime behavior require separate evidence.

See the [personal](../examples/context-personal/README.md), [family](../examples/context-family/README.md) and [company](../examples/context-company/README.md) examples and the [SELF-01 stakeholder inquiry](../docs/agents/procedures/stakeholders.md).

## Communication in 0.4

Space may publish a pinned directory and contextual Role/Assignment references. Membership may declare validity separately from recordedAt. Identity is an addressable representation, not a replacement for Agent. See [communication](COMMUNICATION.md) for temporal resolution and permission boundaries.

---
Copyright 2026 Taras Pustovoy and contributors. Licensed under [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0).
