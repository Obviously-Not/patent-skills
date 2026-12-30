---
name: ai-data-flow-review
description: "Map an AI workflow's actual processing, providers, logs, and transfers against supplied client terms or protective orders. Use for factual tool review without assuming local processing establishes compliance."
license: MIT-0
metadata:
  version: "1.0.0"
---

# AI Data-Flow Review

Produce an inspectable processing map and requirement matrix. Establish where
information goes in the actual configuration rather than relying on a product
label, privacy slogan, or the fact that a model address looks local.

<!-- shared:notice -->
## About This Output

Start every output by saying what produced it:

- **What produced it:** the agent's model, if the agent knows it, and the inputs read: files and line ranges, documents and pages, or the text the user gave.
- **What it did not do:** any search not run, source not read, or check not performed.
- **One notice, once:** "This is a model's analysis of the inputs named above. It is not the opinion of a registered patent practitioner, and using this skill does not create an attorney-client relationship."

Answer the user's questions fully. That includes questions about patentability, novelty, obviousness, eligibility, inventorship, infringement and which filing path to consider. Give your reasons and name the inputs they rest on. When a conclusion is your reading, say so. Add no further disclaimers to individual sentences. The rules these questions turn on most often are in [Rules Worth Knowing](references/rules.md).
<!-- /shared:notice -->

<!-- shared:confidentiality -->
## Keep It Confidential Until You Decide

What this skill produces may describe an idea that is not filed yet. Keep it between you, the people working on it with you, and your patent practitioner until you have decided what to file. A public post, talk, demo or open-source release before filing, or a sale or offer for sale even under a confidentiality agreement, starts the US one-year clock. In many other countries a public disclosure before filing can end the chance of a patent; a sale or offer kept confidential is not, on its own, a public disclosure at the European Patent Office (see [Rules Worth Knowing](references/rules.md)). This skill never suggests sharing its findings publicly.

Your agent's model provider sees what the agent reads, as with any agent task. For material that must stay on your computer, run the agent with a local model, and check the agent's other paths too: web searches, document extraction, logs, telemetry and file sync can also send text off the machine.
<!-- /shared:confidentiality -->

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

<!-- shared:source -->
From [Patent Skills by Obviously Not](https://obviouslynot.ai/patent-skills#ai-data-flow-review). Source: [GitHub](https://github.com/Obviously-Not/patent-skills).
<!-- /shared:source -->
