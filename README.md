# Patent Skills

22 open-source agent skills for inventors, engineering teams, and patent
practitioners: discover mechanisms, prepare disclosures, review drafts, map
claim support, research references, and organize prosecution work.

Each folder is independently installable and MIT-0 licensed. The collection has
no private repository, account, paid API, or mandatory connector dependency.
Your agent supplies the model and tools. Actual research needs source access;
without it, a skill can analyze supplied material or prepare an unexecuted plan.

## Choose a task

### Discovery and inventor preparation

| Skill | Work product |
|---|---|
| [code-patent-scanner](code-patent-scanner/SKILL.md) | Source-linked mechanism discovery |
| [patent-scanner](patent-scanner/SKILL.md) | Technical concept analysis from descriptions |
| [invention-interview](invention-interview/SKILL.md) | Focused questions, contributor answers, and unresolved gaps |
| [technical-disclosure](technical-disclosure/SKILL.md) | Source-grounded technical description and inventor handoff |
| [inventorship-record](inventorship-record/SKILL.md) | Contribution records tied to proposed claimed subject matter |
| [disclosure-priority-timeline](disclosure-priority-timeline/SKILL.md) | Disclosure events, family dates, source support, and questions for review |
| [patent-investment-brief](patent-investment-brief/SKILL.md) | Commercial objectives, copying/detection, alternatives, and staged budget assumptions |
| [inclusive-invention-intake](inclusive-invention-intake/SKILL.md) | Low-friction engineering intake and evidence-based program experiments |

### Practitioner review and prosecution

| Skill | Work product |
|---|---|
| [application-draft-review](application-draft-review/SKILL.md) | Mechanical checks and a prioritized review issue list |
| [claim-support-map](claim-support-map/SKILL.md) | Limitation-to-passage map with gaps and generalization questions |
| [patent-figure-audit](patent-figure-audit/SKILL.md) | Bidirectional figure and reference-character reconciliation |
| [software-eligibility-review](software-eligibility-review/SKILL.md) | Practitioner worksheet linking claim mechanisms, evidence, and dated authorities |
| [office-action-review](office-action-review/SKILL.md) | Ground-by-ground record, reference mapping, and response-preparation packet |
| [continuation-review](continuation-review/SKILL.md) | Disclosed subject matter, parent-claim differences, and reviewable claim directions |
| [family-term-review](family-term-review/SKILL.md) | Sourced family chronology and term/double-patenting review matrix |

### Research, ownership, and processing

| Skill | Work product |
|---|---|
| [code-patent-validator](code-patent-validator/SKILL.md) | Code-finding search preparation |
| [patent-validator](patent-validator/SKILL.md) | Concept search preparation |
| [prior-art-research](prior-art-research/SKILL.md) | Search execution or imported results, logs, dates, and reference comparisons |
| [patent-authority-research](patent-authority-research/SKILL.md) | Primary-source research with dates, posture, limits, and paired authorities |
| [patent-data-audit](patent-data-audit/SKILL.md) | Denominators, cohort maturity, classification, and interpretation checks |
| [ownership-license-record](ownership-license-record/SKILL.md) | Contributors, agreements, license grants, and unresolved title questions |
| [ai-data-flow-review](ai-data-flow-review/SKILL.md) | Actual processing destinations, provider terms, and client/order requirements |

The two legacy validators prepare searches; `prior-art-research` performs or
records actual research when tools and sources are available. None of these
skills automatically files, signs, publishes, or certifies a legal conclusion.
Practitioner skills can prepare substantive comparisons and requested candidate
language, with the human reviewing the work and deciding what to use.

## Install one skill

Clone this repository, then copy the entire chosen folder, including references,
assets, scripts, UI metadata, and license. Installing all 22 is optional.
Do not copy only `SKILL.md` when you need its bundled resources.

```sh
git clone https://github.com/Obviously-Not/patent-skills
```

From your working project's directory, with the clone at `patent-skills`:

**Claude Code** ([host documentation](https://code.claude.com/docs/en/skills)):

```sh
mkdir -p .claude/skills
cp -R patent-skills/technical-disclosure .claude/skills/
```

Invoke `/technical-disclosure`, or ask for the relevant task. For personal use,
choose the host's personal skills location instead of the project directory.

**Codex CLI / IDE** ([host documentation](https://developers.openai.com/codex/skills/)):

```sh
mkdir -p .agents/skills
cp -R patent-skills/technical-disclosure .agents/skills/
```

Invoke `$technical-disclosure` or select it through `/skills`. The desktop app also
has skill-management controls. Check discovery in your installed host version.

**Gemini CLI** ([host documentation](https://geminicli.com/docs/cli/skills/)):

```sh
mkdir -p .gemini/skills
cp -R patent-skills/technical-disclosure .gemini/skills/
```

Use the host's skill list/reload controls to confirm discovery. Its documented
`.agents/skills` alias can also be used. Do not install two same-named copies.

**Other Agent Skills hosts:** use the host's documented skill directory or import
flow and confirm that the machine name appears. The packages follow the common
[Agent Skills specification](https://agentskills.io/specification); host discovery,
permissions, and tool support vary. We do not claim a fresh end-to-end test in
every host. Directly pasting instructions into chat does not install the helpers.

## Useful starting requests

- Use `$invention-interview` to help me explain how this feature works.
- Use `$application-draft-review` to review this draft and list concrete issues.
- Use `$claim-support-map` to put these claims beside the supporting passages.
- Use `$patent-figure-audit` to reconcile the supplied sheets and specification.
- Use `$office-action-review` to prepare a response outline for my chosen approach.

The `$` syntax is for Codex; use the invocation convention of your host.

## Processing and helpers

The host controls model routing, logs, and data handling. A skill does not select
a provider because an API key is set, configure a local model, or inherit the
controls of the downloadable programs. Use a host configured for your material.
The two discovery scanners remain read-only. Other skills can create the files
you request while preserving originals.

Bundled helpers run offline, use no API keys, and print JSON:

```sh
python3 claim-support-map/scripts/evidence.py manifest source.txt
python3 claim-support-map/scripts/evidence.py verify ledger.json
node application-draft-review/scripts/application_check.cjs input.json
python3 patent-figure-audit/scripts/reconcile_figures.py inventory.json
```

The quotation helper checks local text and source hashes, not semantic or legal
sufficiency. The application checker counts and matches extracted text; it does
not inspect drawings. Figure reconciliation compares supplied inventories; it
does not recognize labels in images. See each skill for input and exit-status details.
Python helpers need Python 3.9+; the application helper needs Node 18+.

## Sources and development

The [resource map](docs/resource-map.csv) links each skill to the pages that help it
on [obviouslynot.ai](https://obviouslynot.ai), [patent-scanner.com](https://patent-scanner.com),
[patent-actions.com](https://patent-actions.com) and
[patentcontinuation.com](https://patentcontinuation.com). Each skill bundles its own relevant index. Current legal
propositions, fees, and procedures require checking current primary sources;
linked articles are starting references, not a legal database snapshot.

- [Migration and scope changes](docs/migration-v2.md)
- [Mechanical checks and provenance](docs/mechanical-checks.md)
- [Evaluation cases and actual validation](docs/validation.md)
- [Maintaining standalone packages](docs/development.md)

Run the local checks from the repository root:

```sh
python3 scripts/validate.py
python3 scripts/sync_packages.py --check
python3 -m unittest discover -s tests -p 'test_*.py' -v
```

These checks do not establish model accuracy or legal quality. Behavioral
evaluation tasks are in `evals/cases.json`.

## Related work

These prompt-based workflows are distinct from the downloadable
[Concept Scanner](https://patent-scanner.com/) and
[Patent Practitioner Tools](https://patentcontinuation.com/), also described for
[Office Action work](https://patent-actions.com/). The company hub is
[Obviously Not](https://obviouslynot.ai/patent-skills).
The earlier principle-extraction skills live in
[Live Neon Skills](https://github.com/live-neon/skills).

## License

[MIT No Attribution (MIT-0)](LICENSE). Each installable folder includes the license.
Examples and evaluation inputs added in this expansion are synthetic, not client
files or private patent applications. The collection helps people prepare and
inspect work; it does not provide representation or replace professional judgment.
