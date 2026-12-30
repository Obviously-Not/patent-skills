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
   how long stored state stays valid and what ends or consumes it,
   and what happens when the system does not know an answer.
4. Ask what was done before, what changed, what alternatives were tried, and
   what tradeoffs remain. Distinguish recollection from a searched comparison.
5. Capture alternatives that still work and the relationships that cannot change.
   Describe implementation, mechanism, and invariant insight without erasing detail.
6. Ask for measured results and their setup where available. Label an expected
   benefit as expected. Do not turn a rough impression into a benchmark.
7. Record who proposed which technical feature, what the user recalls, and dated
   artifacts. Questions about contributions are not an inventorship determination.

For a short first pass (problem, solution, why it is better, what the inventor
knows of, the path they lean toward, any public disclosure), use
[the first check](references/first-check.md). To describe the idea at three
levels with the inventor, use [the three levels](references/three-levels.md).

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
the approved payee and amount are rechecked at execution. Ask about a hash, an
expiration interval or an atomic state transition; do not add one without evidence.

Produce requested documents while preserving source notes. End with the most
useful next preparation step. When asked, or when it helps, give your reading on patentability, inventorship, ownership, or whether to file, with what it rests on and which answers would change it. Do not substitute a disclaimer for the interview.

<!-- shared:source -->
From [Patent Skills by Obviously Not](https://obviouslynot.ai/patent-skills#invention-interview). Source: [GitHub](https://github.com/Obviously-Not/patent-skills).
<!-- /shared:source -->
