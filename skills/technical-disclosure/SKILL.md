---
name: technical-disclosure
description: "Draft a technical invention disclosure from notes, interview answers, diagrams, or source-linked findings. Use to explain operations, alternatives, and evidence for practitioner review."
license: MIT-0
metadata:
  version: "1.0.0"
---

# Technical Disclosure

Turn supplied engineering material into a coherent, editable explanation a
practitioner or another engineer can inspect. Keep source facts and proposed
extensions distinguishable throughout.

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

## Establish the source material

Inventory the notes, code findings, figures, measurements, and versions supplied.
Identify the requested audience and output. When material is thin, write a useful
partial disclosure and ask the questions that would materially improve it.
Use [the evidence guide](references/evidence.md) for source records and proposals.

## Write the explanation

1. State the problem and the specific mechanism addressing it. Explain operations
   and relationships; a list of named technologies is not an explanation.
2. Choose an organization suited to the material. Lead with steps for a sequence,
   parts for an arrangement, or a short setting explanation if needed. Include
   user interaction only when it participates in how the mechanism works.
3. Describe one complete implementation from input to output. Preserve data
   representation, decision rules, state, order, conditions, and failure handling.
4. Explain the same mechanism at three levels: concrete implementation, technical
   mechanism, invariant insight. List what can change and what must remain.
5. Separate built behavior, inventor-described alternatives, and agent-proposed
   possibilities. Mark an agent proposal `[Suggested]` until the inventor accepts
   it; once accepted it is the inventor's text, with no other label (see
   [the evidence guide](references/evidence.md)). Accepting a proposal now does
   not make it part of an earlier filing. Keep uncertain measurements and ranges unknown.
6. Define terms consistently. Describe helpful figures and where the text explains
   their parts. Do not rely on a link to code as the complete technical explanation.
7. Include benefits with evidence and tradeoffs. Preserve a specific workload,
   baseline, and units for measurements. Do not invent improvements.

## Review the description

To walk the inventor through a full disclosure form section by section, or to start
from a scanner report or a Concept Scanner export, use
[the disclosure form](references/disclosure-form.md).

Use [the twenty-property review](references/description-checklist.md) for relevant
items. Answer with a source passage, a gap, or not applicable. It is an engineering
review, not a legal completeness score.
Use [the resource index](references/resources.md) to explore a needed topic.

Unless you walked [the disclosure form](references/disclosure-form.md), which has
its own output shape, use [the disclosure template](assets/report.md), adapting its order. Deliver the
technical narrative first, then alternatives, source map, and prioritized gaps.
If asked to revise an existing document, preserve the original and explain changes.
Do not add unknown facts merely to make the document look complete.

Example: notes that say a queue retries failures do not support a particular
backoff function. State the known behavior and ask for the actual retry rule.
A provisional-style organization may be requested, but the output is a draft for
review, not a finding that filing requirements or earlier-priority support are met.

<!-- shared:source -->
From [Patent Skills by Obviously Not](https://obviouslynot.ai/patent-skills#technical-disclosure). Source: [GitHub](https://github.com/Obviously-Not/patent-skills).
<!-- /shared:source -->
