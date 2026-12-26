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

The Go test file under `tests` was removed; this Python suite replaces it. The
rerun record lists what each earlier Go version reports on this branch. The previous blanket
vocabulary exemption and unrelated moved-PBD/checksum tests were replaced. A
Never Use heading cannot make an invalid package name pass; relevant legal
vocabulary is not prohibited merely because a practitioner task uses it.

## Independent forward test

**Retracted on 2026-12-18 and superseded the same day by
[the rerun on the current fixtures](../evals/results/2026-12-18-rerun.md)**, which ran
every task with and without its skill and had a separate agent grade each pair
blind. The attempts below and in the
forward-attempt record were run on fixtures that themselves stated several of the
expected answers (for example "no novelty assertion" in the cache fixture and
"Do not infer ... expiry" in the engineering notes), and on skill text that has
since changed. Those sentences have been removed from the fixtures. The results
below show that the packages and helpers ran, not how well the skills perform.

A separate agent attempted three realistic tasks using the raw synthetic fixtures,
the skill packages, and needed references. It did not read the evaluation
criteria, implementation notes, or this record before the attempt.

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

## Rerun with baselines, fixes and open items

On 2026-12-18 every task was run again on the current fixtures, with and
without its skill, and a separate agent graded each pair blind
([the rerun](../evals/results/2026-12-18-rerun.md)). Of 67 criterion judgments
in each arm, the skill outputs met 65 and partly met 2; the baselines met 48,
partly met 17 and missed 2. The grader preferred the skill output in 21 of 22
cases.

The rerun found faults in eight skill outputs. The skills were changed to
address them (expiry questions; unchecked law marked as such; totals computed
with a tool; pronouns only from a source; 102(a)(2) and 374, the 1.705(b)
window, 37 CFR 1.74 for figures; a confidential sale is not a public
disclosure under EPC Art. 54; each source cited only for what it states).
The eight cases were then run again, and the three affected by the
confidential-sale sentence a third time
([the run after the fixes](../evals/results/2026-12-18-after-fixes.md)). Every
rerun output met all three criteria, and the corrected faults did not recur,
except as listed below.

Open items:

- **Pronouns.** One rerun output of eight still gave a person a pronoun the
  inputs lack after the shared rule was added.
- **Not yet run.** The separate Thaler and conception entries and the rule to
  cite each source only for what it states were added after the last run.
- **One reading.** Writers, graders and fault checkers were all Opus 5.5, one
  sample per case. A reading by another model or a practitioner has not been
  made.

Closed:

- **Unasked patentability readings.** The scanner and interview skills tell the
  model to give a reading "when it helps", and their outputs gave one the
  request did not ask for. The skills keep that instruction. An instruction to
  withhold a reading unless asked would discourage a legal conclusion, which
  the project does not do; the person runs the skill on their own model and
  decides what to do with what it says. What the skills owe is accuracy and
  saying what an output rests on, and after the confidentiality fix the N01
  reading says it rests on general knowledge without a search.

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
evidence ledger, then 120 lines long, and matched all entries. This confirms
repeated helper execution, not independent semantic validations. Figure reconciliation
returned the documented review status for actual inventory discrepancies.
Those attempts had no baseline comparison; the rerun below adds one.
The portable [source ledger](../evals/results/source-ledger.json) now holds 111
quotations, bounds, and hashes against the current public synthetic fixtures. The
automated suite rechecks it so source changes cannot silently stale the record.
Local runtime checks used Python 3.9.6 and Node v26.12.1; CI specifies Python 3.12
and Node 22.
Host installation instructions were checked against primary documentation;
end-to-end discovery in every advertised host was not run.
