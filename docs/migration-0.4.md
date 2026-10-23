# Migrating a description to ODE 0.4

Create a new package or collection version. Preserve historical tags and source evidence. Active tools validate one current contract; there is no automatic migration or compatibility alias. References must be repinned after editing and package/collection hashes regenerated.

| Previous field or concept | Current name | Meaning |
|---|---|---|
| AgentIdentity | Agent | Persistent subject with HomeSpace |
| DigitalEmployee.identityRef | DigitalEmployee.agentRef | Persistent subject selected by a working configuration |
| agentRef / agentRefs pointing to DigitalEmployee | employeeRef / employeeRefs | References to working configurations; agentRef now selects Agent only |
| basedOnAgentRef | basedOnEmployeeRef | Base working configuration |
| manifest.profile, value client | manifest.packageType, value employee | Package purpose; other values remain dna, environment, backup |
| manifest.entrypoints.agents | manifest.entrypoints.employees | DigitalEmployee roots |
| decision-making.profile | decision-making.methodContext | Method in its application context |
| episode.profileVersion | episode.methodContextVersion | Exact contextual edition |
| bindings.interactionRef | bindings.interactionRefs | Selected contracts for independent requests |
| episode.humanRequest | episode.requests[] | Individually identified questions and recipients |
| Implicit approval/request connection | authorization.requestId and authorization request candidateIds | Exact request and selected actions; information is not authorization |
| profile.json in SELF-01 | self-description.json | Reflective claims; native filename is conventional, index role is authoritative |
| index role reflective_profile | reflective_description | Selected reflective artifact |
| assessment.profile | assessment.descriptionRef | Exact description ID, edition and digest |
| assessment profileRefs | claimRefs | Claim IDs in the selected description |

Identity and Assignment are new environment-layer kinds. A contextual Role has spaceRef and accountableToRef. Space.directory lists exact Identity pins with freshness bounds; Assignment and Identity bindings supply their own intervals and basis. Old AgentIdentity.channelRefs cannot be converted by renaming alone: describe the subject, representation, channel and binding separately, leaving unknowns unresolved. A directory does not create a contact permission.

Keep original object IDs where the subject/meaning is unchanged, and create a new object version. Use new IDs for a new subject, addressable representation or separate tenure. Never infer a date from a registration timestamp or fabricate a binding/permission to make a check pass.

For SELF-01, use index format 0.2.0, assessment format 0.3.0 and checklist 0.4.0. Description/composition content formats stay 0.1.0; legacy format identifiers containing personal-profile remain stable identifiers, not a new generic Profile entity. Reassess changed questions instead of copying a filled status. The new teaching editions retain gaps and follow-ups where communication details have not been supplied.

See [COMMUNICATION](../spec/COMMUNICATION.md), [DECISION-MAKING](../spec/DECISION-MAKING.md) and [SELF-01](agents/procedures/self-description.md) for the current contracts. Existing accounts, secrets, live directories and other agents are not changed by editing a description.

---
Copyright 2026 Taras Pustovoy and contributors. Licensed under [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/).
