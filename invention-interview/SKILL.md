---
name: invention-interview
description: "Interview an inventor about a feature, design, or code finding and turn the answers into a technical brief. Use when mechanism, alternatives, benefits, or contributor details are incomplete."
license: MIT-0
metadata:
  version: "1.0.0"
---

# Invention Interview

Help the inventor explain what actually happens and why it matters. Finish with
a useful technical brief, not just a transcript or a list of unanswered questions.

## Inputs and working style

Start from the supplied feature description, notes, sketches, code findings, or
existing disclosure. A repository is optional. Restate the supported mechanism
in ordinary technical language. Match depth to the user's task; ask a small batch
of high-impact questions and continue useful drafting while answers are pending.
Do not force a complete form before providing value.

## Interview

1. Separate the desired result from the mechanism that achieves it. For a label
   such as intelligent routing, ask what information is read and the exact rule
   that selects a destination. Preserve the inventor's terminology with definitions.
2. Ask what starts the process, what data enters, what each part does, in what
   order, and what decisions or calculations occur. Follow a real example end to end.
3. Explore failures, races, absent values, boundary conditions, state changes,
   and what happens when the system does not know an answer.
4. Ask what was done before, what changed, what alternatives were tried, and
   what tradeoffs remain. Distinguish recollection from a searched comparison.
5. Capture alternatives that still work and the relationships that cannot change.
   Describe implementation, mechanism, and invariant insight without erasing detail.
6. Ask for measured results and their setup where available. Label an expected
   benefit as expected. Do not turn a rough impression into a benchmark.
7. Record who proposed which technical feature, what the user recalls, and dated
   artifacts. Questions about contributions are not an inventorship determination.

## Resolve and deliver

Read [the evidence guide](references/evidence.md) to separate assertions,
observations, inferences, and proposals. Read only relevant entries from
[the resource index](references/resources.md). For each important gap quote what
the current material says, then ask the specific missing question. Mark not
applicable when appropriate. Do not ask about screens for a mechanism with none.

Use [the brief template](assets/report.md): mechanism, one worked implementation,
known alternatives, benefits and evidence, contributor notes, and outstanding
questions. Confirm factual corrections with the inventor instead of silently
rewriting their account. Preserve unconfirmed answers explicitly.

Example: if approval is mentioned but the payment-time check is not, ask whether
the approved payee and amount are rechecked at execution. Do not add a hash,
expiration interval, or atomic state transition without evidence.

Produce requested documents while preserving source notes. End with the most
useful next preparation step. Do not decide patentability, inventorship, ownership,
or whether to file, and do not substitute a disclaimer for the interview.
