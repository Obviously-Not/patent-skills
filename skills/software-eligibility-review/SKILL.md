---
name: software-eligibility-review
description: "Prepare a source-backed software patent eligibility worksheet for supplied claims and disclosure. Use for practitioner review with separate US, EPO, and UK authority routes."
license: MIT-0
metadata:
  version: "1.0.0"
---

# Software Eligibility Review

Help a practitioner examine what the claim actually requires, what technical
improvement is asserted, and what evidence supports it. Produce a useful worksheet
and your reading of whether each claim is eligible under the applicable framework, with what it rests on.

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

## Establish the frame

Identify the claim version, disclosure, examination or litigation setting,
jurisdiction, and relevant date. If jurisdiction is unknown, prepare the factual
mechanism record first and ask before applying a jurisdiction-specific framework.
Use [the evidence guide](references/evidence.md) and current primary authorities
located through [the resource index](references/resources.md).

## Read claims and evidence

1. Preserve the actual limitations and dependencies. Separate the desired result
   from the recited operation, arrangement, timing, threshold, or data relationship.
2. Identify the claimed improvement, the earlier technical problem, and the causal
   link between the mechanism and the asserted effect. Record measurements,
   specification passages, and gaps. Do not invent a technical benefit.
3. Distinguish an improvement described only in the specification from a feature
   actually present in the claim. Identify functional labels needing explanation.
4. Prepare both the strongest mechanism-focused account and the strongest opposing
   characterization. Keep each tied to the actual claim and sources.

## Route by jurisdiction

- US: distinguish court doctrine from USPTO examination guidance. Organize relevant
  abstract-idea, practical-application, and additional-elements questions against
  current sources. Eligibility is separate from novelty, obviousness, and section 112.
- EPO: distinguish the software exclusion and technical effect from the contribution
  to inventive step. Annotate technical/nontechnical feature questions using the
  relevant EPC, guidelines, and COMVIK authorities; do not import US tests.
- UK: check current UK statute and controlling interpretation. Emotional Perception AI v Comptroller-General [2026] UKSC 3 (February 11, 2026) replaced the Aerotel approach with the EPO's G 1/19 approach; check UKIPO practice issued since then.

Do not assume adding generic hardware, a technological label, or a timing word
settles eligibility. A favorable case supplies an analogy with limits, not a recipe.

## Deliver

Use [the worksheet](assets/report.md): limitation, claimed operation, asserted
improvement, supporting evidence, authority/proposition, opposing account, and
specific drafting or inventor questions. If a declaration packet is requested,
separate factual measurements and sources from proposed testimony; never invent
sworn facts or assume a declaration cures missing original disclosure.

Check quotations with the bundled helper on local text. Mark inaccessible primary
sources unverified and continue the factual analysis. State unresolved issues in
ordinary language; keep candidate revisions separate from source claims.

<!-- shared:source -->
From [Patent Skills by Obviously Not](https://obviouslynot.ai/patent-skills#software-eligibility-review). Source: [GitHub](https://github.com/Obviously-Not/patent-skills).
<!-- /shared:source -->
