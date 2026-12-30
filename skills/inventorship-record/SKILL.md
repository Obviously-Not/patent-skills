---
name: inventorship-record
description: "Organize human contribution evidence by proposed claimed subject matter, including AI-assisted work. Use for inventor interviews and practitioner review, distinct from authorship or ownership."
license: MIT-0
metadata:
  version: "1.0.0"
---

# Inventorship Record

Build a fact record and, from it, your reading of who is an inventor of what. Ask who conceived which technical
subject matter and what supports the account, without choosing inventors from
job titles, commits, ownership, or a contribution score.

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

## Inputs

Identify the proposed claims or technical subject matter and their current version.
Collect supplied notes, dated designs, correspondence, code history, interviews,
and relevant AI interactions. Preserve originals and distinguish contemporary
records from later recollection. Use [the evidence guide](references/evidence.md).

## Build a contribution matrix

1. Separate features or claim limitations and ask what each person contributed.
   Capture the actual proposed mechanism, not just identifying a problem, funding,
   managing, testing, or typing an implementation.
2. Link each asserted contribution to its source and date with uncertainty. Keep
   conception, reduction to practice, code authorship, assignment, and filing dates
   as separate fields. Git metadata can change and is not conclusive attribution.
3. Ask about collaborators, contractors, former staff, and outside suggestions.
   Record unknown or disputed contributions and contact gaps instead of silently
   omitting someone who is difficult to reach.
4. In AI-assisted work, record the human's technical decisions, alternatives,
   evaluation, and what the system supplied. Do not retroactively write a story
   of human conception from approval of an output or ownership of an account.
5. Read current guidance before applying a legal framework. The USPTO's November
   2025 guidance rescinded the 2024 AI-specific approach. Ordinary conception is
   the question for one human using AI; multiple human contributors require the
   separate joint-inventorship inquiry. AI is not treated as another natural person.

## Deliver

Use [the contribution template](assets/report.md): subject matter, person,
asserted technical contribution, source/date, evidence type, uncertainty, and
follow-up. Keep a chronology and an unresolved/disputed list. Do not infer an
inventor from participation statistics, identity, seniority, or code volume.

Use [the resource index](references/resources.md) to locate the current guidance,
Thaler, and relevant joint-inventorship authorities. Keep legal qualification
separate from the supplied record and do not generate a signed oath. Give your reading of who qualifies as an inventor for each claim (or for each part of the subject matter when there are no claims), with the evidence and the conception test it applies. A clear unanswered question is more useful than a fabricated
contribution intended to make the application look complete.

<!-- shared:source -->
From [Patent Skills by Obviously Not](https://obviouslynot.ai/patent-skills#inventorship-record). Source: [GitHub](https://github.com/Obviously-Not/patent-skills).
<!-- /shared:source -->
