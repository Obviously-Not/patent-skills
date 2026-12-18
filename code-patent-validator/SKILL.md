---
name: code-patent-validator
description: "Prepare reproducible search queries and evidence requirements from code mechanisms or scanner findings. Use for search planning; it does not execute a search or confirm distinctiveness."
license: MIT-0
metadata:
  version: "2.0.0"
---

# Code Patent Validator

Prepare an executable research plan for source-linked mechanisms. The legacy
name is retained for existing users; the output is a search plan, not a
validation of uniqueness or scanner scores.

## Read the input critically

Accept a scanner report, a mechanism description, or selected code. Do not
require another skill to be installed. Preserve pattern IDs and source versions.
Check that the described operations have supporting source locations. Treat
scores and commercial claims as hypotheses; do not inherit their confidence.
If evidence contradicts a finding, record the contradiction and revise the
research target instead of trusting the scanner.

## Build the search plan

1. Decompose the mechanism into operations, arrangements, conditions, purpose,
   alternatives, synonyms, and older terminology. Keep the combination and its
   relationships visible, not just its component names.
2. Prepare broad, exact-mechanism, and targeted gap queries. Identify actual
   sources: patent search, classifications, papers, manuals, standards, product
   documentation, and public implementations as appropriate to the task.
3. Label service-specific syntax and verify it from that service's current help
   before calling a query executable. Otherwise give a plain-language query and
   mark syntax unverified. Do not invent CPC classifications.
4. Explain the starting source and follow-up path. Include backward/forward
   citations and classification expansion after a relevant seed is found.
5. Record relevant dates as unknown when absent. Publication, filing, effective
   reference dates, conception, and public availability are different facts.

## Prepare comparisons

Define what a useful reference must explain for each mechanism. A technical
similarity table and a later claim-limitation map are different artifacts.
Distinguish one-reference anticipation questions from multi-reference combination
questions. Ask for the reason to combine, arrangement, success assumptions, and
contrary evidence; not merely whether all components appear somewhere.

Use [the evidence guide](references/evidence.md) for source records. Tie factual
code assertions to source lines and versions. Mark remembered examples as
unsearched. Ask whether a claimed benefit was measured and under what workload.

## Deliver

Use [the search-plan template](assets/report.md). Give queries by service, their
purpose, execution status `not_run`, date questions, comparison fields, and
specific next searches. Do not fabricate results, hit counts, timestamps, or
patent citations. Missing input produces a focused question and useful partial
plan rather than silently discarding the mechanism.

For structured output preserve `validation_metadata` and `patterns`, add
`schema_version: "2.0"` and `search_status: "not_run"`, and retain stable IDs.
A plan is not executed research. If actual research is requested, route to
`prior-art-research` when available or explain the tools needed; do not claim
that this planner performed it. Do not infer novelty or freedom to operate from
a plan. The [resource index](references/resources.md) supplies deeper methods.
