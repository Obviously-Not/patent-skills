# Maintaining the packages

Each folder in `skills/` can be copied alone. Do not introduce a dependency
on another installed skill, a private repository, or a parent `_shared` path.

`catalog.json` identifies the 22 skills and their UI text. Skill instructions and
task-specific templates are authored directly in their folders. Shared maintained
sources are `shared/evidence.md`, `shared/evidence.py`, `shared/rules.md`, the
root license, and the public resource snapshot `docs/resource-map.csv`.

Every `SKILL.md` also carries three blocks, between `<!-- shared:NAME -->` and
`<!-- /shared:NAME -->` markers: `notice` (what produced the output, one notice, and
an instruction to answer legal questions fully as the model's reading),
`confidentiality`, and `source` (one line linking the skill's place on our page;
`{skill}` becomes its name). Edit `shared/NAME.md`, never the copy in a skill; the
synchronizer rewrites the copies and `--check` fails if one has drifted.

After editing common sources or catalog entries, run:

```sh
python3 scripts/sync_packages.py
python3 scripts/validate.py
python3 -m unittest discover -s tests -p 'test_*.py' -v
```

The synchronizer bundles common files and generates each resource index,
`agents/openai.yaml`, and the plugin manifests. `--check` verifies those copies without writing. Do not edit
the bundled common copies directly; package-specific references and helpers remain
directly authored. UI metadata does not disable implicit skill discovery.

The project validator checks our simple frontmatter convention: lowercase machine
name, JSON-quoted description scalar (valid YAML), MIT-0 license, and metadata.
It is not a general YAML parser or a replacement for host-specific validation.
The Agent Skills reference validator can additionally be used when available.

Preserve applicable authority dates and boundaries when updating reference notes.
Do not import every linked article into the entrypoint or turn descriptive
filing statistics into requirements. Update the resource snapshot and tests
deliberately if the audited library grows.

Before publication, inspect the staged file list and ensure new examples are public,
synthetic, or specifically approved. Local file paths, keys, client documents, and
unfiled invention details do not belong in a public fixture. The public helpers
and task instructions are distinct from users' confidential inputs.

Use `evals/cases.json` to test actual task behavior and compare a baseline prompt.
Do not mark an evaluation successful merely because it has an expected rubric.

## The plugin

The repository is one plugin for every host, so the skills are never copied into a
second package. `plugin.source.json` holds the name, version, listing text, and
links; edit it and run the synchronizer, which writes:

| File | Read by |
|---|---|
| `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json` | Claude Code and Claude's directory |
| `plugin.json` (Agent Plugins format) | Codex, and OpenAI's directory through the ZIP |
| `.agents/plugins/marketplace.json` | Codex, installing from this repository |
| `gemini-extension.json` | Gemini CLI and its gallery |

`scripts/validate.py` checks the limits most likely to drift: text lengths, the icon's
size, file sizes, and the number of files. Run `claude plugin validate .` and
`gemini extensions validate .` before a release; they check the rest. `python3 scripts/build_plugin_zip.py` writes
`dist/obviously-not-patent-skills.zip` for OpenAI's directory, which takes an upload.

To release, raise `version`, run the synchronizer and the checks, then tag the commit
`v` plus the version. Keep `name` as it is: installed copies and the
directories identify the plugin by it. The display name can change.
