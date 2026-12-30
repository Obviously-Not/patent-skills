# Patent Skills by Obviously Not

22 open-source skills for inventors, engineering teams, and patent practitioners. Give your AI agent
the code, notes, draft, or Office action you have, and ask for the work you need: find the mechanisms
in a codebase, interview an inventor, write a technical disclosure, search prior art, map claims to
their support, check figures against the text, or work through a rejection.

Try one of these:

- Interview me about this feature and turn my answers into a technical brief.
- Review this draft application and list what to fix, most important first.
- Read this Office action and explain each rejection.

**What they read, write, and send.** A skill is a set of instructions your agent follows. It reads the
files and text you give it, and writes a file only when you ask for one. Each comes with a small helper
script that runs on your computer and uses no network. When a task needs a search, your agent uses its
own search tools. The skills send nothing to us, and they need no account or key.

**What an output says.** Each one says what produced it, what was read, and what was not checked. It is
a model's analysis, not the opinion of a registered patent practitioner. The skills do not file or
sign anything.

**Help.** [Open an issue](https://github.com/Obviously-Not/patent-skills/issues) or
[write to us](https://obviouslynot.ai/contact). There is a plain-language page for every skill at
[obviouslynot.ai/patent-skills](https://obviouslynot.ai/patent-skills), and a
[privacy policy](https://obviouslynot.ai/privacy).

## Install

**Claude Code:**

```
/plugin install obviously-not-patent-skills --marketplace Obviously-Not/patent-skills
```

**Codex:**

```sh
codex plugin marketplace add Obviously-Not/patent-skills
codex plugin add obviously-not-patent-skills@obviously-not
```

**Gemini CLI:**

```sh
gemini extensions install https://github.com/Obviously-Not/patent-skills
```

**Any other agent, or only the skills you choose:**

```sh
npx skills add Obviously-Not/patent-skills
```

That command comes from [skills.sh](https://www.skills.sh), which counts installs anonymously. Set
`DISABLE_TELEMETRY=1` to turn the count off.

**By hand:** each folder in `skills/` works alone. Clone the repository and copy the whole folder,
not only its `SKILL.md`, into your agent's skills folder: `.claude/skills/`, `.agents/skills/`, or
`.gemini/skills/`.

**If a skill does not appear,** restart the agent and list its skills (`/skills` in Claude Code,
Codex, and Gemini CLI). Install one copy only: two skills with the same name can hide each other.

## Choose a task

### Discovery and inventor preparation

| Skill | Work product |
|---|---|
| [code-patent-scanner](skills/code-patent-scanner/SKILL.md) | Source-linked mechanism discovery |
| [patent-scanner](skills/patent-scanner/SKILL.md) | Technical concept analysis from descriptions |
| [invention-interview](skills/invention-interview/SKILL.md) | Focused questions, contributor answers, and unresolved gaps |
| [technical-disclosure](skills/technical-disclosure/SKILL.md) | Source-grounded technical description and inventor handoff |
| [inventorship-record](skills/inventorship-record/SKILL.md) | Contribution records tied to proposed claimed subject matter |
| [disclosure-priority-timeline](skills/disclosure-priority-timeline/SKILL.md) | Disclosure events, family dates, source support, and questions for review |
| [patent-investment-brief](skills/patent-investment-brief/SKILL.md) | Commercial objectives, copying/detection, alternatives, and staged budget assumptions |
| [inclusive-invention-intake](skills/inclusive-invention-intake/SKILL.md) | Low-friction engineering intake and evidence-based program experiments |

### Practitioner review and prosecution

| Skill | Work product |
|---|---|
| [application-draft-review](skills/application-draft-review/SKILL.md) | Mechanical checks and a prioritized review issue list |
| [claim-support-map](skills/claim-support-map/SKILL.md) | Limitation-to-passage map with gaps and generalization questions |
| [patent-figure-audit](skills/patent-figure-audit/SKILL.md) | Bidirectional figure and reference-character reconciliation |
| [software-eligibility-review](skills/software-eligibility-review/SKILL.md) | Practitioner worksheet linking claim mechanisms, evidence, and dated authorities |
| [office-action-review](skills/office-action-review/SKILL.md) | Ground-by-ground record, reference mapping, and response-preparation packet |
| [continuation-review](skills/continuation-review/SKILL.md) | Disclosed subject matter, parent-claim differences, and reviewable claim directions |
| [family-term-review](skills/family-term-review/SKILL.md) | Sourced family chronology and term/double-patenting review matrix |

### Research, ownership, and processing

| Skill | Work product |
|---|---|
| [code-patent-validator](skills/code-patent-validator/SKILL.md) | Code-finding search preparation |
| [patent-validator](skills/patent-validator/SKILL.md) | Concept search preparation |
| [prior-art-research](skills/prior-art-research/SKILL.md) | Search execution or imported results, logs, dates, and reference comparisons |
| [patent-authority-research](skills/patent-authority-research/SKILL.md) | Primary-source research with dates, posture, limits, and paired authorities |
| [patent-data-audit](skills/patent-data-audit/SKILL.md) | Denominators, cohort maturity, classification, and interpretation checks |
| [ownership-license-record](skills/ownership-license-record/SKILL.md) | Contributors, agreements, license grants, and unresolved title questions |
| [ai-data-flow-review](skills/ai-data-flow-review/SKILL.md) | Actual processing destinations, provider terms, and client/order requirements |

The two legacy validators prepare searches; `prior-art-research` performs or
records actual research when tools and sources are available. None of these
skills automatically files, signs, publishes, or certifies a legal conclusion.
Practitioner skills can prepare substantive comparisons and requested candidate
language, with the human reviewing the work and deciding what to use.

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
python3 skills/claim-support-map/scripts/evidence.py manifest source.txt
python3 skills/claim-support-map/scripts/evidence.py verify ledger.json
node skills/application-draft-review/scripts/application_check.cjs input.json
python3 skills/patent-figure-audit/scripts/reconcile_figures.py inventory.json
```

The quotation helper checks local text and source hashes, not semantic or legal
sufficiency. The application checker counts and matches extracted text; it does
not inspect drawings. Figure reconciliation compares supplied inventories; it
does not recognize labels in images. See each skill for input and exit-status details.
Python helpers need Python 3.9+; the application helper needs Node 18+.

## Sources and development

The [resource map](https://github.com/Obviously-Not/patent-skills/blob/main/docs/resource-map.csv) links each skill to the pages that help it
on [obviouslynot.ai](https://obviouslynot.ai), [patent-scanner.com](https://patent-scanner.com),
[patent-actions.com](https://patent-actions.com) and
[patentcontinuation.com](https://patentcontinuation.com). Each skill bundles its own relevant index. Current legal
propositions, fees, and procedures require checking current primary sources;
linked articles are starting references, not a legal database snapshot.

- [Migration and scope changes](https://github.com/Obviously-Not/patent-skills/blob/main/docs/migration-v2.md)
- [Mechanical checks and provenance](https://github.com/Obviously-Not/patent-skills/blob/main/docs/mechanical-checks.md)
- [Evaluation cases and actual validation](https://github.com/Obviously-Not/patent-skills/blob/main/docs/validation.md)
- [Maintaining standalone packages](https://github.com/Obviously-Not/patent-skills/blob/main/docs/development.md)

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
