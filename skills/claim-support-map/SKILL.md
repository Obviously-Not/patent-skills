---
name: claim-support-map
description: "Map supplied patent claim limitations to disclosure passages and drawings, including dependency and earlier-version questions. Use for drafting, review, or continuation preparation."
license: MIT-0
metadata:
  version: "1.0.0"
---

# Claim Support Map

Place the claim beside the evidence a human needs to assess its proposed scope.
Keep exact text verification separate from the meaning and sufficiency of support.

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

## Inputs

Identify the claim version, specification version, drawings, and family documents
actually supplied. Preserve claim numbering. If earlier-priority support is requested,
identify each earlier document separately; do not assume all family members share
one effective date. Read [the evidence guide](references/evidence.md).

## Build the map

1. Preserve the exact claim and its dependencies. Resolve inherited limitations
   through the dependency chain and flag missing claims or ambiguous references.
2. Divide the claim into reviewable limitations without silently changing
   negation, actor, timing, dependency, or a relationship among components.
3. Find candidate supporting passages, figure references, and relevant definitions.
   Preserve locators and original words. If terminology differs, explain the proposed
   correspondence rather than rewriting the source to make it match.
4. Distinguish a direct description, a proposed inference, support for only a
   narrower example, and a gap. State when separate passages do not explicitly
   establish the claimed combination or order.
5. Consider the full proposed scope, alternatives, working ranges, and functional
   structure. Keep written-description and enablement questions separate.
6. For version comparisons, map each limitation to each dated document. For each claim, give your reading of whether each earlier document supports the claim as a whole under 35 U.S.C. 112(a) (written description and enablement; best mode is not required), and why: that decides whether the claim gets the earlier document's date (35 U.S.C. 119(e), 120; MPEP 211.05). Highlight later explicit detail the claim relies on. A claim can keep the earlier date although the later document adds detail the claim does not need, and lose it with no new words, as when a broad claim rests on one narrow example. "New matter" (35 U.S.C. 132(a)) is the bar on amending an application, and on a continuation or divisional; a continuation-in-part may add matter, and its claims that need the added matter get only its own filing date.

## Verify and deliver

Use the quotation helper on extracted text and supplied line bounds. A quote
matching a file is only a text match. Finding the same word in an unrelated sense
is not support; different words can describe the same mechanism.

Use [the support-table template](assets/report.md): claim/limitation, inherited
context, candidate passage and locator, drawing, match status, proposed semantic
relationship, unresolved question, and reviewer decision. Keep original text and
candidate edits separate. Structured rows should have stable IDs.

Example: a disclosure of checking approval before a transaction does not, without
more, establish that it checks the same transaction at execution time. Identify the
relationship that needs support instead of treating both as matching check steps.

Load [the resource index](references/resources.md) for the relevant description,
enablement, and benefit-claim authorities. Check current primary text before
applying a legal proposition. Do not conclude that quotations alone establish
sufficient support or the broadest defensible claim.

<!-- shared:source -->
From [Patent Skills by Obviously Not](https://obviouslynot.ai/patent-skills#claim-support-map). Source: [GitHub](https://github.com/Obviously-Not/patent-skills).
<!-- /shared:source -->
