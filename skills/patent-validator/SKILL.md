---
name: patent-validator
description: "Prepare a concept search strategy, reference-comparison questions, and evidence checklist. Use before research; it does not run searches or independently validate scanner scores."
license: MIT-0
metadata:
  version: "2.0.0"
---

# Patent Validator

Prepare a reproducible search strategy for a technical concept. The retained
name identifies the existing workflow; this skill plans research rather than
confirming novelty, uniqueness, or patentability.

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

## Establish the target

Accept an inventor description, scanner record, disclosure, or claims supplied
for planning. Preserve source and pattern IDs. Restate the actual mechanism and
record gaps before expanding the query vocabulary. Do not assume the scanner's
score or an inventor's market assertion is correct.

If the description only states a desired result, ask how the result is achieved.
Keep hypotheses and proposed alternatives separate from established behavior.
Do not require a scanner report or another installed skill.

## Design an executable search

1. Extract operational relationships and the constraints distinguishing the
   proposed mechanism. Include synonyms, earlier terminology, alternative
   implementations, and the problem being solved.
2. Propose broad, mechanism-specific, and gap-focused searches across patent
   records and appropriate non-patent sources. Choose sources for the technology,
   not a universal ordering. Add classification and citation-chain expansion.
3. Give the query, named service, purpose, and execution status. Check the actual
   service syntax before representing it as verified. Classification codes are
   source-backed candidates, not invented guesses.
4. Identify the source facts and dates a result must provide: filing/publication,
   earlier support where relevant, accessibility, and the technical teaching.
5. Give comparison questions that could disconfirm the proposed difference.
   Keep a single-reference analysis separate from combining multiple teachings.

## Assemble evidence requirements

A conception record documents development and contribution; it does not itself
establish filing priority. Keep prototypes, test measurements, design history,
public-disclosure events, and application filing records as separate evidence.
Do not use an undocumented performance number or a recollected date as fact.

Read [the evidence guide](references/evidence.md) for recording sources and
[the resource index](references/resources.md) for the search method and date
questions. The quotation helper verifies local text only; it does not search.

## Deliver

Use [the search-plan template](assets/report.md): target, known evidence, query
log with all execution statuses `not_run`, planned reference register, date
questions, and unresolved differences. Supply useful partial work when inputs
are incomplete. Do not fabricate references, results, hit counts, or a clean bill
of health. No result has been validated merely because a query was generated.

Structured output retains `validation_metadata` and `patterns`, with
`schema_version: "2.0"`, stable IDs, and `search_status: "not_run"`.
For actual research use `prior-art-research` if installed and tools are available,
or make the required tools explicit. Do not imply that a planner runs searches.

<!-- shared:source -->
From [Patent Skills by Obviously Not](https://obviouslynot.ai/patent-skills#patent-validator). Source: [GitHub](https://github.com/Obviously-Not/patent-skills).
<!-- /shared:source -->
