---
name: family-term-review
description: "Organize patent family filing, issue, expiration, adjustment, extension, and disclaimer records for practitioner term and double-patenting review. Use to build a sourced chronology and a term and double-patenting reading stated with its inputs."
license: MIT-0
metadata:
  version: "1.0.0"
---

# Family Term Review

Put the family chronology and relevant claim relationships in a form a practitioner
can review. Keep statutory term, adjustments, extensions, disclaimers, maintenance,
and double-patenting questions distinct.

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

## Inventory the family

Identify jurisdiction and actual supplied applications, continuity data, claims,
filing/issue records, notices, PTA/PTE records, terminal disclaimers, ownership
records, and status data with observation dates. Include missing records. Do not
infer an actual expiration date from a patent number or issue date alone.
Read [the evidence guide](references/evidence.md).

## Build the matrix

1. Record each application's actual filing, claimed benefit chain, issue, and
   asserted term inputs with source locators. Keep earliest claimed benefit and
   actual filing dates separate. Distinguish provisional, continuation, divisional,
   CIP, and RCE; the last is not a new application family member.
2. Record term calculations as source-reported or explicitly computed with
   assumptions. Do not assume PTA and PTE receive the same legal treatment.
   A request to reconsider the patent term adjustment shown on a patent is due
   no later than two months from the grant date, extendable under 37 CFR 1.136(a)
   (37 CFR 1.705(b)); compute that date from the grant date in the record.
3. List terminal disclaimer instruments, referenced patents, dates, stated effects,
   and evidence of ownership/status changes. Keep absent and not supplied distinct.
4. Identify related claim subject matter requiring comparison. A family relationship
   alone is not a double-patenting analysis.
5. Read relevant authorities together and with their procedural forum: Cellect,
   Allergan, and Ex parte Baurin (Appeals Review Panel, precedential, August 6, 2026; it binds examiners, not courts) where applicable. Check subsequent
   history and current guidance before applying a configuration-specific proposition.
6. Highlight filing/issue/expiration ordering, unsupported links, and questions that
   need urgent practitioner review. Find claim by claim which claims, if any, conflict with which reference patent; a terminal disclaimer is then filed per application against each named reference and binds that whole patent's term and its common-ownership enforceability (37 CFR 1.321(b)-(c)), so weigh it against amending or cancelling the conflicting claims, and give your recommendation with its basis rather than one disclaimer across the family. Do not assume a remedy remains available after a particular event.

## Deliver

Use [the chronology template](assets/report.md): application, actual/benefit dates,
issue, PTA/PTE, disclaimer, status source/date, related claims, and unresolved
questions. Explain which facts a proposed legal analysis depends on. If a term
calculation is requested, expose every input and current source; leave unknown
inputs unknown and distinguish maintenance/lapse from maximum term.

Use [the resource index](references/resources.md) for connected authorities.
Do not file a disclaimer or update a docket. Give your reading of remaining term and double-patenting exposure with every input and authority it rests on.

<!-- shared:source -->
From [Patent Skills by Obviously Not](https://obviouslynot.ai/patent-skills#family-term-review). Source: [GitHub](https://github.com/Obviously-Not/patent-skills).
<!-- /shared:source -->
