---
name: office-action-review
description: "Read an Office Action and prosecution record into a ground-by-ground work packet, claim/reference map, and response preparation. Use for practitioner review and requested draft response sections."
license: MIT-0
metadata:
  version: "1.0.0"
---

# Office Action Review

Help the practitioner get oriented, see the evidence, and prepare an editable
response. For each ground, give your reading of whether the rejection is right and the response you would recommend, with its basis. A past outcome frequency or a model score is not evidence for an approach. The practitioner decides what is filed.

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

## Identify the record

Inventory the action, its date/type, current claims, earlier actions/replies,
references, notices, and supplied file history. Record missing papers, OCR limits,
and versions. Distinguish what the action states from what a rule may require.
Do not call the record complete simply because an application number is known.
Read [the evidence guide](references/evidence.md).

## Build the ground register

1. List every rejection, objection, requirement, affected claim, statutory
   subsection, and cited reference from the actual action. Keep section 112
   subsections separate. Quote examiner text with locators and verify it.
2. Compare previous actions and amendments where supplied. Label new, maintained,
   modified, withdrawn, or unknown with evidence; the same statutory ground does
   not necessarily mean the same rejection, references, or claim version.
3. Map the examiner's cited passages to current claim limitations. Keep a cited
   teaching, the examiner's proposed combination, and your inference separate.
4. Identify missing limitations, arrangement/timing questions, combination reasons,
   support, and contrary evidence. Keep strongest opposing explanations visible.
5. For procedural choices, verify current sources and fees. Do not offer expired
   pilots as live options. A printed response period is not a complete verified
   docket deadline; state assumptions for any requested date calculation.

## Prepare the response

Use [the work-packet template](assets/report.md) to record the selected approach
for each item: arguments, amendments, both, cancellation, or undecided. If the
user supplies a strategy or requests candidate sections, draft concrete language
with source-linked factual assertions and authorities checked against primary text.
Keep proposed claim amendments, dependent-claim effects, and original language
visible. Do not fabricate a reference teaching, concession, interview, or prior filing.

Keep claims documents, remarks, drawing amendments, procedural requests, and
reference lists distinct. A corpus observation about what replies contained is
not evidence that a particular argument overcame a rejection.

## Deliver

Provide the issue register, evidence/claim maps, response outline or requested
draft sections, and unresolved record gaps. Flag unsupported quotations rather
than incorporating them as verified. Cite [the resource index](references/resources.md)
for deeper methods and current authorities. This skill does not sign, file,
certify the response, or replace the user's docket.

<!-- shared:source -->
From [Patent Skills by Obviously Not](https://obviouslynot.ai/patent-skills#office-action-review). Source: [GitHub](https://github.com/Obviously-Not/patent-skills).
<!-- /shared:source -->
