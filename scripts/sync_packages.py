#!/usr/bin/env python3
"""Bundle common resources into the skill folders and write each host's plugin manifest. MIT-0."""
import argparse
import csv
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"


# Blocks every SKILL.md carries verbatim, between <!-- shared:NAME --> markers.
BLOCKS = ("notice", "confidentiality", "source")


def with_blocks(text, skill):
    """Return text with each shared block's contents replaced by shared/NAME.md."""
    for name in BLOCKS:
        start, end = f"<!-- shared:{name} -->\n", f"<!-- /shared:{name} -->"
        # Exactly one pair: a second, stale copy would be left as it is.
        if text.count(start) != 1 or text.count(end) != 1:
            raise ValueError(f"skills/{skill}/SKILL.md needs exactly one pair of {name} block markers")
        i = text.find(start)
        j = text.find(end, i + len(start))
        if j < 0:
            raise ValueError(f"skills/{skill}/SKILL.md lacks the {name} block markers")
        body = shared(f"{name}.md").decode("utf-8").replace("{skill}", skill)
        text = text[:i + len(start)] + body + text[j:]
    return text


def shared(name):
    """Read a maintained shared file; an empty one would empty every copy."""
    data = (ROOT / "shared" / name).read_bytes()
    if not data.strip():
        raise ValueError(f"shared/{name} is empty")
    return data


def manifests():
    """Return every host's manifest, all written from plugin.source.json."""
    p = json.loads((ROOT / "plugin.source.json").read_text(encoding="utf-8"))
    package = {k: p[k] for k in ("name", "version", "description", "author", "homepage",
                                 "repository", "license", "keywords")}
    return {
        ".claude-plugin/plugin.json": {
            **package, "displayName": p["displayName"], "icon": p["icon"],
            "documentationUrl": p["homepage"], "supportUrl": p["supportUrl"],
            "privacyPolicyUrl": p["privacyPolicyUrl"], "termsOfServiceUrl": p["termsOfServiceUrl"]},
        ".claude-plugin/marketplace.json": {
            "name": p["marketplace"], "owner": p["author"],
            "metadata": {"description": p["description"]},
            "plugins": [{"name": p["name"], "source": "./", "description": p["description"]}]},
        # The Agent Plugins format: OpenAI reads its listing from the extension.
        "plugin.json": {
            "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json", **package,
            "extensions": {"com.openai": {"interface": {
                "displayName": p["displayName"], "shortDescription": p["shortDescription"],
                "longDescription": p["longDescription"], "developerName": p["author"]["name"],
                "category": p["category"], "capabilities": [], "websiteURL": p["homepage"],
                "supportURL": p["supportUrl"], "privacyPolicyURL": p["privacyPolicyUrl"],
                "termsOfServiceURL": p["termsOfServiceUrl"], "defaultPrompt": p["prompts"],
                "logo": p["icon"], "composerIcon": p["icon"]}}}},
        ".agents/plugins/marketplace.json": {
            "name": p["marketplace"], "interface": {"displayName": p["author"]["name"]},
            "plugins": [{"name": p["name"], "source": {"source": "local", "path": "./"},
                         "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
                         "category": p["category"]}]},
        "gemini-extension.json": {k: p[k] for k in ("name", "version", "description")},
    }


def expected_files():
    catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    with (ROOT / "docs/resource-map.csv").open(newline="", encoding="utf-8") as stream:
        resources = list(csv.DictReader(stream))
    files = {}
    for skill in catalog:
        folder = SKILLS / skill["name"]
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
    for name, manifest in manifests().items():
        files[ROOT / name] = (json.dumps(manifest, indent=2, ensure_ascii=False) + "\n").encode()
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
