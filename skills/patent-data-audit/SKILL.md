---
name: patent-data-audit
description: "Audit patent datasets, statistics, tables, and charts for denominator, cohort, classification, selection, and interpretation errors. Use before publishing research or relying on a patent metric."
license: MIT-0
metadata:
  version: "1.0.0"
---

# Patent Data Audit

Check what a measurement actually counts and whether the explanation follows
from it. Produce specific corrections, reproducible calculations, and clearer
charts when requested. Do not turn a population statistic into a person's odds.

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

## Establish the measure

Identify the question, data snapshot, source files/query, unit, population,
selection rules, period, and proposed claim. Record unavailable underlying data.
Use [the evidence guide](references/evidence.md) to preserve provenance.

## Audit

1. Recompute counts/rates from supplied records where possible. Separate people,
   inventor appearances, applications, patents, families, actions, grounds,
   claims, correspondence accounts, firms, and documents. State overlapping groups.
2. Check cohort maturity and pending applications. Distinguish all-filed,
   publicly observable, granted-only, and resolved-only populations. Do not drop
   unresolved records without identifying the conditioning and observation window.
3. Check technology definitions, primary versus any classification, field mix,
   entity status, linkage quality, missing records, duplicates, and version changes.
4. For event transitions, state eligibility for the next event and its denominator.
   Repeated statutory grounds need not be identical rejections. A period ending
   at a reply does not establish who caused the time spent in that stage.
5. Separate raw, adjusted, observational, modeled, illustrative, and causal claims.
   Before/after changes alone do not identify a policy effect. Composite indexes
   need anchors, weights, missing-data treatment, and sensitivity analysis.
6. For demographic data, record inference, unknowns, coverage, and different
   denominators. Any-woman patent share and women's inventor share are not the
   same metric. Avoid identifying individuals from inferred categories.
7. For AI benchmarks, state task, model/version, runtime, evaluator, completion,
   repeated runs, and scale. A panel score is not attorney-verified legal quality.
   Do not rank near ties or compare scores from incompatible evaluation rounds.

## Chart and deliver

Use [the audit template](assets/report.md): published claim, computation, issue,
consequence, corrected wording/chart, and source. Check axes, units, counts,
uncertainty, pending shares, and tables. Preserve a zero baseline for magnitude
bars unless a clearly labeled alternative serves the actual analytical task.
Make labels readable without color or hover and provide an accessible data table.

Use [the resource index](references/resources.md) for worked measurement examples.
Do not fabricate raw data or confidence intervals from summary percentages.
State which results were recomputed and which remain source-reported. Keep
conclusions proportional to the design and coverage.

<!-- shared:source -->
From [Patent Skills by Obviously Not](https://obviouslynot.ai/patent-skills#patent-data-audit). Source: [GitHub](https://github.com/Obviously-Not/patent-skills).
<!-- /shared:source -->
