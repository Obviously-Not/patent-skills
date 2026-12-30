---
name: ownership-license-record
description: "Organize patent contributor, assignment, employment, contractor, and open-source license records. Use to identify chain-of-title evidence, actual grants, and questions for legal review."
license: MIT-0
metadata:
  version: "1.0.0"
---

# Ownership and License Record

Make the actual instruments and contribution history easy to inspect. Keep
inventorship, authorship, patent title, contractual obligations, and licensed
permissions distinct. A founder title or contribution to code does not settle them.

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

## Inventory

Collect supplied agreements, amendments, execution records, invention schedules,
assignments, employment/contractor facts, university or funding obligations,
license versions, and public releases. Identify parties, jurisdictions, dates,
works/inventions covered, and missing documents. Read
[the evidence guide](references/evidence.md).

## Build the record

1. Link each technical contribution and relevant person to evidence. Keep an
   unresolved contributor visible even if unavailable. A person named in a filing
   and the owner listed on a record answer different questions.
2. Extract the actual assignment, promise, reservation, license, and disclosure
   language with context. Read the whole instrument rather than a magic phrase
   table. State your reading of what the clause assigns (a present assignment or a promise to assign) and to what subject matter, with its basis.
3. Trace each proposed transfer from party to party with dates, execution,
   defined subject matter, conditions, and recordation evidence. A public
   recordation entry is evidence, not automatic proof of substantive title.
4. For side projects, document work location, resources, business relationship,
   excluded works, and the applicable jurisdiction questions. Git dates alone
   do not resolve employment ownership.
5. For open-source material, identify the exact license and version, relevant
   contributors, scope of patent grants, termination provisions, and publication
   events. Separate copyright permission from patent permission.
6. A license from one party does not answer whether another party holds a
   relevant patent. Do not label the result a freedom-to-operate opinion.

## Deliver

Use [the record template](assets/report.md): contributor/invention matrix,
chain-of-title table, exact instrument excerpts, license-grant table, missing
execution/subject-matter evidence, and focused questions. If requested, prepare
candidate language for counsel to review while preserving originals and the
parties' intended allocation. A contractor-retains-rights template is not a
universal company assignment.

Use [the resource index](references/resources.md) for the relevant ownership,
license, and inventorship authorities. Check current primary text before applying
a proposition. Give your reading of title, enforceability, and inventorship with what it rests on. Do not contact contributors or sign or record an instrument on anyone's behalf.

<!-- shared:source -->
From [Patent Skills by Obviously Not](https://obviouslynot.ai/patent-skills#ownership-license-record). Source: [GitHub](https://github.com/Obviously-Not/patent-skills).
<!-- /shared:source -->
