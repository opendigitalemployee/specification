# Glossary composition

The bilingual [ODE glossary](glossary.json) uses [glossary.schema.json](glossary.schema.json). Base namespace is ode. A single extension uses the same format with its own namespace/version and extends identifying the base namespace, exact version, source locator and SHA-256 of supplied base bytes. Validation never fetches the network.

Local term and group IDs are unique. Qualified seeAlso references use namespace:term-id. Unqualified references in an extension are local. The composed view preserves base IDs and prefixes local IDs with the extension namespace. Collisions, unresolved terms/kinds, stale pins and chained/cyclic inheritance are rejected. An extension cannot override a base namespace or redefine the meaning of its IDs. A local refinement gets its own ID and an explicit relationship. Term revision and reviewed translations remain separate from glossary version.

externalMappings relation implementation documents an implementation-specific correspondence, with a public URL or private local locator, version when known, and a scope note. It is not exact equivalence, tested behavior or a universal implementation requirement. Private locators must be excluded from public projections. Other existing relation values retain their meanings. FPF mappings are conceptual references, not claims of full FPF conformance.

The [synthetic extension](../examples/glossary-extension/glossary.json) illustrates file-post over communication-channel. The public checker composes the pinned base and extension; documentation uses the same resulting term model. Use English and Russian definitions with explicit editorial status.

## Distinct names

Package type is manifest.packageType (dna, environment, employee, backup). Method context is decision-making.methodContext. Agent self-description is the SELF-01 collection; its main file is self-description.json. Application profile is a selection of application scenarios proposed in issue #2. A future Person profile describes a human and remains a separately qualified concept. These terms do not introduce new package layers or core kinds.

---
Copyright 2026 Taras Pustovoy and contributors. Licensed under [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0).
