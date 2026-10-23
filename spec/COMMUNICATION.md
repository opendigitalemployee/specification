# Communication and addressing

Normative companion for package format **0.4.0-draft**. Terms and JSON shapes are in the glossary and object schema. MUST, MUST NOT, SHOULD and MAY in this document express requirements, prohibitions, recommendations and options for this contract.

## Agent, identity and participation

Agent is the persistent individual record; DigitalEmployee is a working configuration selecting Agent through agentRef. Identity is an addressable representation, personal or role. A subject may be Agent, Party or the existing Organization. A folder is one implementation, not the definition of an agent. A record does not establish agency, capability, consent or authority.

HomeSpace remains Agent.homeSpaceRef. Space membership, a role Assignment, a representation mandate, contact permission and acceptance of a goal are distinct. Directory publication does not establish any of the other relationships. Families and teams do not require an Organization or legal identifier.

Role retains its reusable DNA meaning. A contextual Role in the environment layer MUST identify spaceRef and accountableToRef. It defines a stable place of responsibility; a holder change does not rename it. Assignment selects exact holderRef, roleRef and spaceRef, a basis, status and interval. roleLabel alone is not a routable role identity. An assignment does not grant authority or capability.

Known interval bounds use RFC3339 with a timezone and are half-open [since, until); null until means open-ended. Membership, Assignment and Binding may retain an unknown since as null. Such an Assignment or Binding cannot establish a route at a requested time; a possibly overlapping unknown tenure blocks arbitrary selection of a different holder. recordedAt is evidence-recording time, not a substitute for participation start. Date-only or bounded historical observations remain in their source evidence instead of becoming invented exact timestamps. A later membership episode gets a new local ID, with prior Space versions preserving history. Assignment restart after an interruption gets a new object ID; closing its uninterrupted interval updates its version. A status of ended requires an end.

## Directory and exact snapshots

Space.directory contains identityRefs, separate observationSourceRefs, asOf and validUntil. These are exact object pins, not latest lookups. Published identities need not be members. The directory can be a private projection; it does not require exposing every contact or underlying person record.

Unestablished network names remain sourced observations, for example a Source with a native candidate listing. A name collision MUST NOT create a subject, assignment or permission. Missing dates and uncertain holders remain unknown. Current routing requires a selected, sufficiently fresh directory and explicit asOf; an unresolved external pin is not evidence of absence.

At a role Identity, resolve the selected Space's assignments at asOf. Only an established active/ended assignment whose interval contains that moment can select the holder. A vacancy, disputed basis, unresolved dependency or multiple eligible holders yields unresolved/ambiguous, never an arbitrary recipient. Group delivery needs a separate explicit policy and is outside this version's automatic resolver.

## Bindings and channels

Connection.communication declares one or more purposes (record, live-delivery, external, human), addressForm and optional durability. Purposes describe intended use, not verified capability. Other Connection objects retain their general external-system meaning.

Identity.bindings has local unique IDs, connectionRef, route, validity, state and basis. A direct binding supplies address and/or nativeId. A via-holder binding is valid only on a role Identity and selects one personal Identity of the established holder with a direct binding on the same channel in the selected directory. None or several yields unresolved/ambiguous. General chains of relays are not defined.

Binding state active is a declaration; verifiedAt is a dated observation, not perpetual readiness. Superseded and revoked bindings remain in versioned history. Native IDs live in bindings; secretRefs refer to credentials held separately. Address equality does not prove subject equality.

Routing returns the original Identity, actual holder, Assignment pin where relevant, chosen binding and time. Via-holder delivery MUST retain the role addressee and MUST NOT become personal permission of the holder. Historical messages retain the holder/assignment used at the time; new appointments do not reattribute prior work or transfer old correspondence access and credentials. Runtime evidence can preserve the resolution result through existing Run/Evidence artifacts.

## Directed contacts

An InteractionContract with communication is a directed contact: senderRef and recipientRef select Identity, authorityRef identifies the declared granting party, and validity, status, basis and allowedDisclosureRefs bound its use. Both endpoints MUST appear in participants. channelRef, policyRefs and proactivity.level are explicit. Contact creation is not authentication of approval.

The sending Identity's addressBook selects contactRefs. closed allows only selected contacts; approval identifies approverRef for additions; open requires policyRefs defining delegated limits. These modes govern maintenance of the book, not permission to contact arbitrary recipients. A new contact still needs its own basis and policy.

The initiative levels are:

- direct: own initiative within the selected contract and its limits;
- on-request: a specific recorded initiating request must identify authority, contract and intent, within the applicable time and scope;
- via-owner: propose contact to the configured authority; no direct send to the target.

Permission is directional. A reciprocal response, another Identity of the same Agent, family membership, role succession or a directory listing MUST NOT imply it. Revoked, suspended, expired or disputed contacts cannot establish a current route permission. Applicable deny wins; additional approval requirements and unresolved policies remain unresolved. Conflicting grants do not silently cancel a restriction.

The reference checker compares declared intent and explicit disclosure references. It does not interpret arbitrary policy prose or prove that free text contains no private information. Actual message content, receiving-side consent, access to the transport and enforcement require their own review/evidence. Its positive result is declared-permitted, not a permission token.

## Files and use

Agent remains in the agent layer. Identity and Assignment are environment records; Role and InteractionContract may be contextual environment records. The five package layers do not change. Storage containment never propagates access.

Use [COMM-01](../docs/agents/procedures/communication.md) to describe and inspect the graph. [Personal](../examples/context-personal/COMMUNICATION.md), [family/team](../examples/context-family/COMMUNICATION.md) and [company](../examples/context-company/COMMUNICATION.md) graphs show role handover, indirect delivery and unestablished names. Structural tests simulate resolution; no transport is executed.

---
Copyright 2026 Taras Pustovoy and contributors. Licensed under [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0).
