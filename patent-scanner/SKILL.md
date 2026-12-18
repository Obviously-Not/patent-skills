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

## Establish the mechanism

Read the supplied notes, sketches, or answers. Distinguish a product objective
from an operation that achieves it. Restate what is known in a few sentences.
If the description is only a label, ask the highest-impact questions needed to
move forward; do not demand a full disclosure before helping.

Ask about the trigger, inputs, decisions and calculation rules, ordering, stored
state, outputs, failure/concurrency behavior, and alternatives that still work.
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
check them with the bundled quotation helper. Never claim a check was run if it
was not. Human conception, assignment, eligibility, novelty, and search coverage
are separate questions; this task does not settle them.

For a structured handoff use `schema_version: "2.0"`, `scan_metadata`,
`patterns`, `set_aside`, and source IDs. Preserve stable `pattern_id` values.
Record `user_claims` separately from supported `technical_details`. Use null for
unknown business facts. Compute summary counts from the actual records.
The old mandatory score and consultation boolean are retired.

Suggest a focused interview, disclosure, or search plan when useful. The
validators prepare searches; they do not execute them. Do not produce promotional
share text or filing instructions by default. Consult
[the resource index](references/resources.md) for relevant questions and examples.

For requested legacy score displays, read [the rubric](references/legacy-scores.md).
