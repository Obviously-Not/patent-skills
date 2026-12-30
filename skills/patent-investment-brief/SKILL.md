---
name: patent-investment-brief
description: "Prepare a commercial patent-investment brief covering copying, detectability, markets, alternatives, and staged budget assumptions. Use before choosing what to fund or discuss with a practitioner."
license: MIT-0
metadata:
  version: "1.0.0"
---

# Patent Investment Brief

Help the inventor or company articulate what a patent investment is intended to
accomplish and what evidence would justify the next stage. Produce a decision
brief that includes your recommendation on whether and how to file, with its assumptions. Do not invent a value figure.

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

## Gather the useful facts

Identify the technical mechanism, product, business model, stage, target markets,
known disclosure dates, budget constraints, and intended decision. Start with
supplied information and ask the missing high-impact questions. Read
[the evidence guide](references/evidence.md).

## Build the business case

1. Describe the mechanism and what a competitor would gain from copying it.
   Distinguish the protected technical behavior from a product name or market size.
2. Ask what copying could be observed externally and what evidence could be
   obtained. Internal/server operations and multiple actors raise factual questions;
   do not infer infringement or enforceability from an architectural diagram.
3. Explore technically plausible design-arounds, product life, target jurisdictions,
   and how the contemplated scope maps to the commercial objective.
4. Separate possible objectives: exclusion, licensing, negotiation, defensive use,
   financing support, or another stated purpose. Do not promise that a patent
   produces investment or that litigation is the mandatory next expense.
5. Compare alternatives such as secrecy, controlled publication, or execution
   advantage where relevant. Secrecy requires factual controls; publication has
   timing implications. Recommend a protection path as your reading, with the facts it depends on; the user decides.
6. Build a staged budget: investigation/disclosure, optional provisional versus
   direct filing, prosecution, issue, maintenance, and optional international work.
   Use current government schedules and labeled practitioner estimates or
   user-entered quotes. Separate historical medians from present quotations.
7. State the evidence and business milestone that would justify the next spend,
   and what result would support pausing. Keep unknowns and ranges explicit.

## Deliver

Use [the investment-brief template](assets/report.md): objective, mechanism,
copying/detection, alternatives, markets, timeline questions, stage costs with
sources/assumptions, and next-stage decision criteria. Do not invent demand,
customer willingness to pay, licensing revenue, or a numerical value score.

Use [the resource index](references/resources.md) for cost and strategy sources.
This is preparation for a business and practitioner decision. Keep financial
assumptions inspectable and legal readings marked as yours, with their basis.

<!-- shared:source -->
From [Patent Skills by Obviously Not](https://obviouslynot.ai/patent-skills#patent-investment-brief). Source: [GitHub](https://github.com/Obviously-Not/patent-skills).
<!-- /shared:source -->
