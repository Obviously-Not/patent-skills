#!/usr/bin/env python3
"""Bundle maintained common resources into standalone skill folders. MIT-0."""
import argparse
import csv
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]


# Blocks every SKILL.md carries verbatim, between <!-- shared:NAME --> markers.
BLOCKS = ("notice", "confidentiality")


def with_blocks(text, skill):
    """Return text with each shared block's contents replaced by shared/NAME.md."""
    for name in BLOCKS:
        start, end = f"<!-- shared:{name} -->\n", f"<!-- /shared:{name} -->"
        # Exactly one pair: a second, stale copy would be left as it is.
        if text.count(start) != 1 or text.count(end) != 1:
            raise ValueError(f"{skill}/SKILL.md needs exactly one pair of {name} block markers")
        i = text.find(start)
        j = text.find(end, i + len(start))
        if j < 0:
            raise ValueError(f"{skill}/SKILL.md lacks the {name} block markers")
        body = shared(f"{name}.md").decode("utf-8")
        text = text[:i + len(start)] + body + text[j:]
    return text


def shared(name):
    """Read a maintained shared file; an empty one would empty every copy."""
    data = (ROOT / "shared" / name).read_bytes()
    if not data.strip():
        raise ValueError(f"shared/{name} is empty")
    return data


def expected_files():
    catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    with (ROOT / "docs/resource-map.csv").open(newline="", encoding="utf-8") as stream:
        resources = list(csv.DictReader(stream))
    files = {}
    for skill in catalog:
        folder = ROOT / skill["name"]
        files[folder / "references/evidence.md"] = shared("evidence.md")
        files[folder / "scripts/evidence.py"] = shared("evidence.py")
        files[folder / "LICENSE"] = (ROOT / "LICENSE").read_bytes()
        files[folder / "references/rules.md"] = shared("rules.md")
        skill_md = folder / "SKILL.md"
        files[skill_md] = with_blocks(skill_md.read_text(encoding="utf-8"), skill["name"]).encode()
        index = ["# Resources for " + skill["title"], "",
                 "Pages on obviouslynot.ai, patent-scanner.com, patent-actions.com and patentcontinuation.com.",
                 "Find the topic you need here; do not load every linked page. Read current primary",
                 "sources for legal propositions, fees, dates, and status. A link is not a checked citation.", ""]
        for r in resources:
            if skill["id"] in r["capability_ids"].replace(" ", "").split(","):
                index += [f'- [{r["title"]}]({r["url"]}): {r["extract"]}.',
                          f'  Preserve: {r["boundary"]}.']
        files[folder / "references/resources.md"] = ("\n".join(index) + "\n").encode()
        ui = ('interface:\n'
              f'  display_name: {json.dumps(skill["title"])}\n'
              f'  short_description: {json.dumps(skill["short_description"])}\n'
              f'  default_prompt: {json.dumps(skill["prompt"])}\n')
        files[folder / "agents/openai.yaml"] = ui.encode()
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    different = []
    try:
        expected = expected_files()
    except (OSError, ValueError, KeyError) as exc:
        print(f"Cannot build bundles: {exc}", file=sys.stderr)
        return 2
    for path, data in expected.items():
        if not path.exists() or path.read_bytes() != data:
            if args.check:
                different.append(str(path.relative_to(ROOT)))
            else:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)
    if different:
        print("Outdated bundles:\n" + "\n".join(different))
        return 1
    print("Standalone skill bundles are current.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
