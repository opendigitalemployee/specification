# Describe communication and addressing

**COMM-01 · 0.1.0 · experimental description procedure.** Use it when an agent needs to explain who it represents, how to reach others and whether a proposed interaction has a declared basis. It may follow SELF-01 or be used directly with a known package. No message is sent by completing this procedure.

1. Identify Agent, HomeSpace, working Space and responsible parties; retain unknowns. Select a dated directory snapshot.
2. List personal and role Identity records. For a role, identify contextual Role and Assignment, its interval, basis and holder. Keep reusable DNA roles separate from appointments.
3. List each Connection's communication purposes and address form; record direct or via-holder bindings. Identify what survives a network change and what remains external. Exclude credentials.
4. Record directed InteractionContract contacts, initiative level, disclosure boundaries, authority and validity. Select the Identity's address-book mode and who approves additions. Check reciprocal permission separately.
5. Resolve the recipient at a stated time. A vacancy, stale snapshot, ambiguous holder or missing binding remains an explicit gap. Describe candidates observed in a network without inventing confirmed subjects.
6. Assess the contact separately from the route. Preserve blocked or unknown results. A method may need both an expert request and an authorization request; use DECISION-01 requests and keep their outcomes separate.
7. Add sourced claims to self-description.json, dependencies to components.json and answers to the existing assessment. Reassess role, interaction, governance and continuity entries; keep source review, agreement and behavior evidence independent.

Complete when the described scope and gaps are explicit, object pins and intervals are consistent, and structural checks pass. Use the three context examples linked from [COMMUNICATION](../../../spec/COMMUNICATION.md). Runtime delivery, receiver consent, secret recovery and enforcement remain separately evidenced activities.

From the specification checkout, inspect a pinned synthetic query:

```sh
python -B .github/checks/communication.py examples/context-personal --query examples/context-personal/native/route-query.json --standard-root .
```

The JSON result separates recipient route, sender route and declared contact admission. It reads the selected package and query only; no message is sent. Use `context-family` or `context-company` for the other fixtures. Query `asOf` is explicit; change it to inspect another time against the same directory and exact object editions.

---
Copyright 2026 Taras Pustovoy and contributors. Licensed under [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/).
