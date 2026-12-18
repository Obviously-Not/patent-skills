# Maintaining the packages

Each top-level skill folder can be copied alone. Do not introduce a dependency
on another installed skill, a private repository, or a parent `_shared` path.

`catalog.json` identifies the 22 skills and their UI text. Skill instructions and
task-specific templates are authored directly in their folders. Shared maintained
sources are `shared/evidence.md`, `shared/evidence.py`, the root license, and the
public resource snapshot `docs/resource-map.csv`.

After editing common sources or catalog entries, run:

```sh
python3 scripts/sync_packages.py
python3 scripts/validate.py
python3 -m unittest discover -s tests -p 'test_*.py' -v
```

The synchronizer bundles common files and generates each resource index and
`agents/openai.yaml`. `--check` verifies those copies without writing. Do not edit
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
