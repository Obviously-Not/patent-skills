---
name: continuation-review
description: "Review parent disclosure, claims, and prosecution history for source-grounded continuation directions and scope alternatives. Use to prepare practitioner comparisons and requested candidate claims."
license: MIT-0
metadata:
  version: "1.0.0"
---

# Continuation Review

Explore additional claim directions the supplied parent record can actually
support, connected to the user's commercial objective and reviewable evidence.
Do not treat a broad-sounding summary or a shorter claim as proof of breadth.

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

## Establish the family

Inventory the parent specification/drawings, claims as filed and allowed/current,
prosecution history, supplied family records, and target product or objective.
Record versions, actual filing/issue dates, stated pendency, benefit references,
and missing documents. Verify current copendency and procedural questions from
primary sources when they matter. Use [the evidence guide](references/evidence.md).

## Explore directions

1. Identify disclosed mechanisms, embodiments, combinations, and alternatives.
   Explain which are claimed now and which appear unclaimed, with passages.
2. Compare each candidate direction against parent claims limitation by limitation.
   Say whether it adds, omits, reframes, or merely narrows a feature. Do not equate
   text differences with claim scope or new matter.
3. Link the proposed direction to original disclosure passages and relevant figures.
   Separate an exact quotation match from the proposed support relationship.
   Identify full-scope teaching, functional-structure, and combination questions.
4. With prosecution history, show how relevant limitations entered the claims
   and what the examiner actually said. Do not invent reasons for allowance or
   assume every change was made to overcome the same rejection.
5. Describe the commercial target, actor allocation, observable behavior, and
   possible design-arounds as supplied facts or explicit hypotheses. Keep the
   disclosure ceiling visible even when a later product suggests a useful target.
6. Route family-term, disclaimer, and double-patenting questions to a sourced
   chronology. Compare claims one by one to find which claims, if any, conflict with which reference patent. A terminal disclaimer cannot be limited to those claims: it is filed for the application against each named reference and binds the whole patent's term, and makes the patent enforceable only while it is commonly owned with the reference (37 CFR 1.321(b)-(c)). The alternative is to amend or cancel the conflicting claims. Give your recommendation with that basis. Do not treat an RCE as a new family application.

## Draft and deliver

Use [the comparison template](assets/report.md): existing claim, candidate
mechanism, proposed difference, passage/figure support, prosecution context,
commercial question, and unresolved issues. If candidate claims are requested,
draft reviewable alternatives with stable IDs and a support map. Preserve new
ideas as proposals for discussion; do not quietly insert them into a purported
continuation of an earlier disclosure.

Read [the resource index](references/resources.md) for disclosure-dedication,
written description, enablement, family, and timing questions. Give your reading on patentability, priority, breadth, and the filing strategy, with what each rests on. Deliver useful candidate language and comparisons without signing or filing them.

<!-- shared:source -->
From [Patent Skills by Obviously Not](https://obviouslynot.ai/patent-skills#continuation-review). Source: [GitHub](https://github.com/Obviously-Not/patent-skills).
<!-- /shared:source -->
