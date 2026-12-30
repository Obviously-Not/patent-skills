---
name: patent-scanner
description: "Analyze a described technical concept, reconstruct its mechanism, and identify alternatives and missing details. Use when an inventor has notes or an idea rather than source code."
license: MIT-0
metadata:
  version: "2.0.0"
---

# Patent Scanner

Turn a description into an inspectable technical concept record. Start with
what the inventor actually supplied, and ask for the details that would otherwise
have to be invented. This scanner is read-only and returns its report in chat;
it does not write or modify files or configure the host model.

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

## Establish the mechanism

Read the supplied notes, sketches, or answers. Distinguish a product objective
from an operation that achieves it. Restate what is known in a few sentences.
If the description is only a label, ask the highest-impact questions needed to
move forward; do not demand a full disclosure before helping.

Ask about the trigger, inputs, decisions and calculation rules, ordering, stored
state and how long it stays valid or what ends it, outputs, failure/concurrency behavior, and alternatives that still work.
Ask for measurements only where relevant and leave unmeasured benefits visible.
Keep a proposed future implementation separate from something already built.

## Explain at three levels

1. Representative implementation: the concrete version described or built.
2. Technical mechanism: operations and relationships causing the result.
3. Invariant technical insight: what stays true across supported variations.

Preserve thresholds and ordering if they do the technical work. Renaming machine
learning as pattern recognition is not a mechanism explanation. Do not invent
synergies or a historical reason nobody else combined the components.

## Challenge the account

Name known techniques as remembered, not searched. State what evidence supports
a remaining technical difference. Ask what was tried before and what failed.
Merge duplicate mechanisms; set aside unsupported or ordinary patterns with
reasons. No findings is acceptable, and unknown is different from routine.

Record technical relevance and commercial questions with rationales. Do not
assign precise defensibility or consultation scores from an incomplete story.
Optional legacy scores are uncalibrated heuristics, not filters or legal advice.
A useful simple mechanism need not be complex, foundational, or paradigm-shifting.

## Evidence and output

Use [the evidence guide](references/evidence.md) to distinguish supplied facts,
inference, and proposals. The [report template](assets/report.md) organizes the
concept, three levels, ordinary alternatives, differences, benefits, questions,
and set-aside items. When source documents exist, retain exact passages and
check them with the bundled quotation helper, sending the ledger on standard input
(`verify -`, run from the folder the sources are in) so no file is written. Never claim a check was run if it
was not. Human conception, assignment, eligibility, novelty, and search coverage
are separate questions; this task does not settle them.

For a structured handoff use `schema_version: "2.0"`, `scan_metadata`,
`patterns`, `set_aside`, and source IDs. Preserve stable `pattern_id` values.
Each pattern carries `pattern_id`, `title`, `description` (a sentence or two),
`problem`, `benefit`, the three levels as `implementation`, `mechanism` and
`invariant_insight`, `closest_technique`, `remaining_difference`, and
`questions_for_inventor` (each an object with `topic` and `question`). Record
`user_claims` separately from supported `technical_details`. Use null for
unknown business facts. Compute summary counts from the actual records.
The old mandatory score and consultation boolean are retired.

Suggest a focused interview, disclosure, or search plan when useful. The
validators prepare searches; they do not execute them. Do not produce promotional
share text or filing instructions by default. Consult
[the resource index](references/resources.md) for relevant questions and examples.

For requested legacy score displays, read [the rubric](references/legacy-scores.md).

<!-- shared:source -->
From [Patent Skills by Obviously Not](https://obviouslynot.ai/patent-skills#patent-scanner). Source: [GitHub](https://github.com/Obviously-Not/patent-skills).
<!-- /shared:source -->
