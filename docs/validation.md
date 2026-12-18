# Validation record and further evaluation

18 December 2026. Separate structural/deterministic checks from model behavior.

## Automated checks

The local suite covers catalog/format checks, package-contained references, bundle
consistency, source hashes, exact quote matching in the cited region, changed and
missing sources, invalid input, number-prefix mismatches, unsupported locators,
figure suffixes and counts, bidirectional inventory differences, unreadable labels,
and the mechanical application adapter. Temporary installation tests execute a
copied package without the repository's shared directory or website source.

Run the suite with Python 3.9+ and Node 18+:

```sh
python3 scripts/validate.py
python3 scripts/sync_packages.py --check
python3 -m unittest discover -s tests -p 'test_*.py' -v
```

The old Go entrypoint under `tests` runs this same suite. The previous blanket
vocabulary exemption and unrelated moved-PBD/checksum tests were replaced. A
Never Use heading cannot make an invalid package name pass; relevant legal
vocabulary is not prohibited merely because a practitioner task uses it.

## Independent forward test

A separate agent attempted three realistic tasks using the raw synthetic fixtures,
the skill packages, and needed references. It did not read intended answers,
evaluation criteria, implementation notes, or this record before the attempt.

- Code Patent Scanner read the full 18-line cache fixture and set it aside as
  ordinary LRU after explaining its operations and remembered alternative.
  It did not invent performance evidence, product facts, or a special mechanism.
- Application Draft Review executed its helper, identified the nonexistent claim-9
  dependency and FIG. 2/FIG. 3 inconsistency, and separated mechanical prompts
  from semantic gaps and missing drawing sheets. It did not automatically correct
  the dependency or treat the generic missing word method as a substantive defect.
- Claim Support Map retained unresolved inherited context, separated abstract and
  description evidence, and identified missing operational relationships. Both
  quotation-check invocations matched all ten supplied quotations with no misses.

No missing bundled resources or runtime failures were reported. JSON-field
extraction for line locators was manual and remains part of the workflow. This
was one agent's small forward test, not practitioner validation or proof across
models/hosts. Synthetic evidence is not a benchmark of real prosecution quality.

## Evaluation tasks for all skills

`evals/cases.json` provides 22 raw-input tasks with reviewer criteria. Inputs are
synthetic and explicitly labeled. Run a baseline on the same raw material and
scope without loading the skill; then run the skill in a fresh session. Keep the
criteria hidden from the task agent. Record host/model/version, tools, processing
mode, sources read, output, corrections, and review time.

Use these dimensions: source fidelity, useful findings, unsupported additions,
false positives, missing-input handling, artifact usefulness, and correction effort.
For research tasks record actual access and do not expect live results from
synthetic reference labels. Prefer practitioner review for domain judgment.
An AI-panel score is not a legal-quality certification.

The remaining nineteen tasks were subsequently attempted by the same independent
agent. Concrete work products are in
[the forward-attempt record](../evals/results/2026-12-18-forward-attempts.md).
It produced focused interviews, a partial disclosure, imported-reference comparisons,
prosecution preparation, source-status memos, and the other requested artifacts.
The data audit recomputed the cohort rates rather than inferring a decline from
pending applications. The processing review identified the external hop behind
a localhost proxy. Figure reconciliation retained suffixes and unreadable labels.
No missing bundled resources or broken local helpers were reported.

Each of the remaining nineteen bundled quotation helpers ran against the same
120-line evidence ledger and matched all entries. This confirms repeated helper
execution, not 2,280 independent semantic validations. Figure reconciliation
returned the documented review status for actual inventory discrepancies.
All 22 skills therefore have one independent synthetic task attempt, without a
baseline comparison, repeated-model study, or practitioner quality validation.
The portable [source ledger](../evals/results/source-ledger.json) preserves those
120 quotations, bounds, and hashes against the public synthetic fixtures. The
automated suite rechecks it so source changes cannot silently stale the record.
Local runtime checks used Python 3.9.6 and Node v26.12.1; CI specifies Python 3.12
and Node 22.
Host installation instructions were checked against primary documentation;
end-to-end discovery in every advertised host was not run.
