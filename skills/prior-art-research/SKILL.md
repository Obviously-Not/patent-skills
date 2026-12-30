---
name: prior-art-research
description: "Research a technical mechanism or supplied claims using available patent and non-patent sources, or analyze imported references. Produces search logs, dates, evidence, and reference comparisons."
license: MIT-0
metadata:
  version: "1.0.0"
---

# Prior-Art Research

Do actual source-backed research when tools are available. When they are not,
produce an explicit unexecuted search packet or analyze supplied references.
A useful result includes contrary evidence and remaining search gaps.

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

## Define the search

Identify the mechanism or claim version, task, jurisdiction where material, and
known dates. Ask only for missing details that materially affect scope. Do not
require a scanner first or accept its scores as verified. If the user brings a
search plan from `code-patent-validator` or `patent-validator` (its patterns and
unexecuted queries, `search_status: "not_run"`), start from it: run its queries
where tools allow, keep its pattern IDs, and record each query's actual status.
Record what was searched.
Read [the evidence guide](references/evidence.md) before source-linked reporting.

Respect the host's approved data flow. For confidential inventions use public or
generalized terms unless the user has authorized the relevant disclosure. A search
request is not permission to upload an entire private disclosure to an arbitrary site.

## Search and preserve evidence

1. Build vocabulary for operations, relationships, conditions, synonyms, older
   terms, and alternative implementations. Begin broadly and refine around gaps.
2. Use available search tools with documented syntax. Record each service, exact
   query, filters, execution time, and result status. If execution is unavailable,
   mark not run. Do not invent CPC codes, hit counts, or database access.
3. Follow relevant classifications, backward/forward citations, and suitable
   non-patent sources: papers, standards, manuals, products, and public code.
4. Open promising records and preserve their identity, relevant text and locators,
   filing/publication dates, earlier-document links, and availability evidence.
   A search snippet or generated summary is a lead, not a checked source passage.
5. Group related patent records for navigation without collapsing different dates,
   disclosures, claims, or family jurisdictions. Check the earlier document when
   an asserted effective date depends on its technical disclosure.
6. Seek references that challenge the claimed difference. State the next source
   or query most likely to fill an important gap. Stop at the requested budget
   or scope; do not represent a finite search as exhaustive.

## Compare

For anticipation questions, map limitations and arrangement against one reference,
with explicit/inherent teaching questions separated. Do not mosaic missing
teachings across references into one disclosure. Additional explanatory evidence
has limited roles that require current authority and careful analysis.
For combination questions, identify which reference supplies what, the proposed
modification, reason to combine, success assumptions, and strongest contrary evidence.
Separate technical teaching from whether the date/legal route makes it relevant.
In the US, a reference counts as prior art from its effective filing date only if
it is a US patent, a published US application, or an international application
designating the United States, whose publication is deemed a US publication
(35 U.S.C. 102(a)(2), 374). When the record does not say which it is, ask.

## Deliver

Use [the research template](assets/report.md): search log, reference register,
comparison table, date questions, contrary evidence, and unsearched areas. Verify
local quotations with the bundled helper. Prefer a useful comparison over a long
list of loosely related patents. Cite actual sources, not invented patent numbers.

No results does not establish novelty; technical similarity is not infringement
or freedom to operate. If requested, prepare a source-backed draft analysis for
practitioner review without issuing a certification or signing a paper.
See [the resource index](references/resources.md) for detailed methods.

<!-- shared:source -->
From [Patent Skills by Obviously Not](https://obviouslynot.ai/patent-skills#prior-art-research). Source: [GitHub](https://github.com/Obviously-Not/patent-skills).
<!-- /shared:source -->
