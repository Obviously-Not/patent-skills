---
name: ai-data-flow-review
description: "Map an AI workflow actual processing, providers, logs, and transfers against supplied client terms or protective orders. Use for factual tool review without assuming local processing establishes compliance."
license: MIT-0
metadata:
  version: "1.0.0"
---

# AI Data-Flow Review

Produce an inspectable processing map and requirement matrix. Establish where
information goes in the actual configuration rather than relying on a product
label, privacy slogan, or the fact that a model address looks local.

## Establish the task

Identify the application/version, host agent, chosen model/provider, input types,
user location where relevant, applicable client terms or protective order, and
what technical evidence is available. Read [the evidence guide](references/evidence.md).
A factual review can proceed before all legal questions are resolved.

## Map the flow

1. Identify document/code input, text extraction, embeddings, inference, storage,
   caches, logs, crash reports, telemetry, licensing, updates, and search tools.
   Distinguish content from metadata and default from user-initiated connections.
2. Trace each connection to an actual destination and what it receives. A local
   proxy can forward to a cloud service. Record configuration, code evidence,
   observed traffic, or provider documentation and their limits separately.
3. Identify access, retention, training use, subprocessors, processing locations,
   backups/sync, and available controls from current terms. Unknown stays unknown;
   do not infer no training from no retention or no provider traffic from local UI.
4. Extract the supplied requirements with their exact terms: approved tools,
   processing location, notice/consent, external transfers, retention, and records.
   An agreed order may restrict software even when processing stays local.
5. Match each requirement to technical evidence and unresolved facts. Separate
   confidentiality, communication, contractual conditions, export questions, and
   privilege analysis; architecture alone does not settle all of them.
6. Where export or foreign-filing questions arise, identify the technology,
   persons, locations, purpose, and actual transfer. Citizenship alone is not a
   complete export analysis. Obtain the current applicable primary sources.

## Deliver

Use [the review template](assets/report.md): data-flow table, requirement/term,
evidence, configuration-specific finding, unknowns, and concrete options for the
firm to evaluate. Distinguish a documented assertion from tested behavior. Do not
claim a network audit if only a security page was read.

Use [the resource index](references/resources.md) for primary-source leads.
Do not upload protected material to test a service, change routing/security
settings, or declare an environment compliant without the user's requested scope
and evidence. Keep the benefit clear: this map gives the reviewer facts to use.
