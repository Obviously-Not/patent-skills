---
name: code-patent-scanner
description: "Analyze a code repository for source-linked technical mechanisms, known alternatives, and inventor questions. Use for engineering discovery before search or disclosure preparation."
license: MIT-0
metadata:
  version: "2.0.0"
---

# Code Patent Scanner

Find mechanisms a human can inspect, explain, and investigate further. Build on
the original John Branch-inspired problem/solution/benefit method while retaining
both concrete implementation and the mechanism that survives substitutions.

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

## Start

Use the supplied path, or the current repository. Identify the product purpose
from supplied information; do not infer a market from directory names. Read
[the evidence guide](references/evidence.md) when recording findings.

This scanner is read-only: do not modify, delete, or write files. Return the
report in the conversation. The host agent controls where code is processed;
this skill and its bundled helper do not change model routing.

## Discover and record coverage

1. Inventory relevant source, design notes, and tests. Include the languages and
   file types actually used, including headers, notebooks, TSX, JSX, Kotlin,
   C#, and hardware descriptions where present. Avoid generated/vendor/build
   output as a default; identify dependencies when needed to understand behavior.
2. Record the commit or supplied version, files read, files skipped, and why.
   Use user-requested depth. For a large repository begin with a useful bounded
   pass, disclose the sample, and follow calls/data across files. Do not claim
   whole-repository coverage after reading twenty selected files.
3. Prioritize mechanisms, not code complexity or filename prestige. A short
   condition, concurrency rule, ordering constraint, or data layout may matter.
   Relevant tests are evidence of intended behavior, not automatically excluded.

## Reconstruct each mechanism

Record the problem, input, operations, ordering, decisions, state, output, and
failure behavior with source locators. Explain one implementation end to end,
then the technical mechanism, then the invariant technical insight. List what
can change and what must remain. Do not replace an algorithm with a broad label.
Keep stated, measured, inferred, and unknown benefits distinct.

## Argue against each pattern

1. Open the cited lines again. Correct any operation the code does not perform.
2. Name the closest technique you know, labeled from memory, not searched.
3. State the remaining difference as a step, condition, order, or relationship
   with its source. The combination or more sophisticated is not an answer.
4. Set aside patterns with no supported remaining difference, with reasons the
   user can inspect. Merge duplicate accounts of the same mechanism.
5. When history is available, find the introducing change. Quote a recorded
   reason with its hash; otherwise say no reason recorded or history not read.
   Git authorship and dates do not establish inventorship or filing priority.

There is no target count. No surviving patterns is a useful result. Keep the
set-aside record separate from unexplored areas.

## Prioritize with reasons

Discuss technical significance, connection to the stated product, available
alternatives, and externally observable behavior. Mark business demand and
copying/detection facts unknown unless supplied. Do not manufacture decimal
confidence or let complexity decide whether a human should consult counsel.
If the user requests the legacy four-axis score, label it an uncalibrated
heuristic, explain its inputs, and do not use it to hide findings. If useful, say which findings you would take to a practitioner first, and why. Discovery is not a prior-art search.

## Deliver

Use [the report template](assets/report.md): strongest supported mechanisms,
source evidence, ordinary alternatives, remaining differences, questions,
set-aside findings, and coverage. Re-read source claims and check quotations with
`python3 <skill folder>/scripts/evidence.py verify -`, run from the repository
root and sending the ledger on standard input so no file is written (see [the evidence guide](references/evidence.md)).
The helper prints JSON without writing files. Report its actual results only.

For a structured handoff retain `scan_metadata`, `patterns`, and `set_aside`.
Add `schema_version: "2.0"`, source IDs and versions. Each pattern carries
`pattern_id`, `title`, `description` (a sentence or two), `problem`, `benefit`,
the three levels as `implementation`, `mechanism` and `invariant_insight`,
`source_files`, `closest_technique`, `remaining_difference`, `history`, and
`questions_for_inventor` (each an object with `topic` and `question`). Use null
for a field the source does not support. The `technical-disclosure` and
`invention-interview` skills read these names. Counts come from the
actual arrays. The old consultation boolean and mandatory scores are retired.

Offer search preparation or technical disclosure as the next useful task. Do not
automatically publish share cards, generate filing-ready claims, or run searches.
Use [the resource index](references/resources.md) for deeper explanation.

For requested legacy score displays, read [the rubric](references/legacy-scores.md).

<!-- shared:source -->
From [Patent Skills by Obviously Not](https://obviouslynot.ai/patent-skills#code-patent-scanner). Source: [GitHub](https://github.com/Obviously-Not/patent-skills).
<!-- /shared:source -->
