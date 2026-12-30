---
name: disclosure-priority-timeline
description: "Build a sourced timeline of disclosures, sales, filings, family links, and earlier-disclosure support questions. Use to prepare timing review without inventing filing dates or docket deadlines."
license: MIT-0
metadata:
  version: "1.0.0"
---

# Disclosure and Priority Timeline

Separate what happened, what was disclosed, and what the filing record shows.
Prepare a chronology and focused timing questions; do not collapse all events
into an automatic one-year countdown.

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

## Assemble the record

Identify supplied repositories/releases, demonstrations, offers or sales,
publications, private disclosures, confidentiality terms, applications, benefit
claims, and intended jurisdictions. Record actual documents and version dates.
Distinguish author, committer, publication, accessibility, filing, issue, and
notification dates. Preserve date uncertainty and time zone where material.
Read [the evidence guide](references/evidence.md).

## Analyze the factual timeline

1. For each event, record who acted, what subject matter it exposed, to whom,
   with what access/confidentiality conditions, and the evidence for the date.
2. Keep public accessibility separate from sale/use questions. A private event,
   a confidential agreement, and a public URL are not interchangeable facts.
3. Record each application's filing date, type, family links, named inventors,
   benefit reference, and relevant procedural record. Do not infer a valid benefit
   claim from a family label or a sentence mentioning another application.
4. Map proposed claimed subject matter to the earlier documents when priority
   is at issue. Different limitations or claims may raise different support questions.
5. Distinguish the inventor's own disclosures from third-party disclosures and
   earlier-filed patent documents. Do not use publication-only date filters as a
   complete prior-art screen.
6. Locate current primary sources for the specific jurisdiction and task. Separate
   a late subsequent filing from an omitted/delayed reference and their distinct
   procedural routes. Say whether, on the supplied record, a missed date looks restorable, citing the rule and its conditions, and name the facts that would change that reading.

## Deliver

Use [the timeline template](assets/report.md): event/date/source, technical
subject matter, accessibility/terms, family record, support questions, and urgent issues, each with your reading and its basis. If asked to calculate a candidate date,
state the trigger, jurisdiction, rule version, assumptions, and unresolved facts;
label it for confirmation against the actual docket. Do not silently enter a docket
or file a paper. A conception date does not itself establish filing priority.

Use [the resource index](references/resources.md) for the relevant statutory,
benefit, restoration, and disclosure sources. Do not promise worldwide protection
from a provisional filing or a local processing choice.

<!-- shared:source -->
From [Patent Skills by Obviously Not](https://obviouslynot.ai/patent-skills#disclosure-priority-timeline). Source: [GitHub](https://github.com/Obviously-Not/patent-skills).
<!-- /shared:source -->
