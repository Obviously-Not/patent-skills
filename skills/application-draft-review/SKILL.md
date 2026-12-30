---
name: application-draft-review
description: "Review a patent application draft for technical clarity, source support questions, claim references, terminology, and mechanical inconsistencies. Use before filing or when reviewing a revision."
license: MIT-0
metadata:
  version: "1.0.0"
---

# Application Draft Review

Give the inventor and practitioner a prioritized list of concrete places to
review, with locators and practical consequences. Preserve original language
and distinguish suggested edits from verified facts.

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

## Read the right material

Identify provisional versus nonprovisional, the draft version, claims, description,
abstract, and actual drawing sheets supplied. Record missing papers and extraction
limits. With only extracted text, do not claim the drawings were visually checked.
Read [the evidence guide](references/evidence.md) for the source ledger.

## Mechanical pass

When Node is available, run the bundled offline checker:

```sh
node scripts/application_check.cjs input.json
```

Input keys are `kind` (`P` or `N`), `title`, `abstract`, `claims`, and `description`.
Use text with original headings and one paragraph per line where possible. The
JSON findings identify places to read, not overall compliance. Preserve differences
between must, should, and preferably. M1-M3 do not run on provisionals. M6 is a crude
word/stem comparison; M7 is a numeral reading list, not a semantic diagnosis.
Do not relabel those results as definitive support or reference-character errors.
If the runtime is unavailable, perform the feasible review and mark the helper not run.

## Substantive reading pass

1. Ask which features could change or be omitted and still perform the mechanism.
   Distinguish the sold product from other described embodiments.
2. Follow a claim's operations through the description. Identify missing causal
   detail, unsupported combinations, inconsistent names, and functional labels.
3. Check who performs each step and whether the description explains interactions
   among actors. Record detection and design-around questions and, where useful, your reading of whether a likely competing implementation would meet the claim, with the facts it assumes.
4. Check that alternatives, boundaries, and failure behavior are described where
   important. Matching words alone do not establish written description or enablement.
5. Compare figures and terminology against the supplied sheets where readable.
   Track exact labels, suffixes, and extraction uncertainty.
6. Distinguish optional embodiment wording from a factual contradiction. Do not
   remove every absolute word or add empty boilerplate throughout the application.

For a check of the draft against the requirements it has to meet (enablement,
written description, figures, contributors, AI use, dates, ownership), one check
at a time, use [the eleven checks](references/disclosure-checks.md).

## Deliver

Use [the issue template](assets/report.md): issue, location, supporting passage,
why it matters, proposed correction or question, and resolution. Separate mechanical,
interpretive, and missing-input findings. Put consequential issues before style.
Verify quoted source text with the bundled evidence helper when applicable.
Consult [the resource index](references/resources.md) only for relevant questions.

Example: if a claim references a nonexistent earlier claim, report the actual
numbers and location; do not guess the intended dependency. A clean text pass
is not a filing-ready certification. Do not sign or submit the draft.

<!-- shared:source -->
From [Patent Skills by Obviously Not](https://obviouslynot.ai/patent-skills#application-draft-review). Source: [GitHub](https://github.com/Obviously-Not/patent-skills).
<!-- /shared:source -->
