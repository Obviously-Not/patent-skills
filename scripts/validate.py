#!/usr/bin/env python3
"""Validate this repository's simple frontmatter and standalone bundles. MIT-0."""
import csv
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"


def frontmatter(text, folder):
    if not text.startswith("---\n") or "\n---\n" not in text[4:]:
        raise ValueError("Missing YAML frontmatter")
    header, body = text[4:].split("\n---\n", 1)
    fields = {}
    last = None
    for line in header.splitlines():
        if not line.strip():
            continue
        if line.startswith(" "):
            # Only the metadata mapping may hold indented lines. Anywhere else an
            # indented line continues the value above it or breaks the YAML, and
            # either way the value a host reads is not the one checked here.
            if last != "metadata" or fields["metadata"]:
                raise ValueError(f"Indented frontmatter line outside metadata: {line.strip()}")
            continue
        key, sep, value = line.partition(":")
        if not sep or key in fields:
            raise ValueError("Malformed or duplicate frontmatter key")
        fields[key] = value.strip()
        last = key
    unknown = fields.keys() - {"name", "description", "license", "metadata"}
    if unknown:
        raise ValueError("Unsupported project frontmatter keys: " + ", ".join(sorted(unknown)))
    name = fields.get("name", "")
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or len(name) > 64 or name != folder:
        raise ValueError("Machine name must match its directory using lowercase hyphenated naming")
    try:
        description = json.loads(fields["description"])
    except (KeyError, ValueError):
        raise ValueError("Use a JSON-quoted description scalar in this repository") from None
    if not isinstance(description, str) or not description.strip() or len(description) > 1024:
        raise ValueError("Invalid description")
    if not re.search(r'^metadata:\n(?:  .*\n)*?  version: "\d+\.\d+\.\d+"$', header + "\n", re.M):
        raise ValueError("metadata.version must be a quoted semantic version")
    if fields.get("license") != "MIT-0":
        raise ValueError("Missing MIT-0 license identifier")
    # Count the skill's own words: the shared blocks alone could otherwise make an
    # entrypoint whose workflow was deleted look substantial.
    own = re.sub(r"<!-- shared:(\w+) -->.*?<!-- /shared:\1 -->", "", body, flags=re.S)
    if len(body.splitlines()) >= 500 or len(own.split()) < 180:
        raise ValueError(f"Entrypoint must be substantial but under 500 lines: {folder}")
    return fields, body


def plugin(count):
    """Check the listing text and the files against the plugin directories' published limits."""
    p = json.loads((ROOT / "plugin.source.json").read_text(encoding="utf-8"))
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", p["name"]) or len(p["name"]) > 64:
        raise ValueError("Plugin name must be lowercase words joined by hyphens")
    if not re.fullmatch(r"\d+\.\d+\.\d+", p["version"]):
        raise ValueError("Plugin version must be a semantic version")
    limits = {"displayName": 30, "shortDescription": 30, "description": 4000, "longDescription": 4000}
    for key, most in limits.items():
        if not 0 < len(p[key]) <= most:
            raise ValueError(f"Plugin {key} must be 1 to {most} characters")
    for key in ("shortDescription", "description", "longDescription"):
        if not p[key].startswith(f"{count} skills "):
            raise ValueError(f"Plugin {key} must open with the catalog's number of skills")
    if len(p["prompts"]) != 3 or any(not 0 < len(x) <= 128 for x in p["prompts"]):
        raise ValueError("Plugin needs three prompts of at most 128 characters")
    if len(p["keywords"]) > 25:
        raise ValueError("Plugin has more than 25 keywords")
    if any(not p[k].startswith("https://") for k in ("homepage", "repository", "supportUrl", "privacyPolicyUrl", "termsOfServiceUrl")):
        raise ValueError("Plugin links must be https")
    # PNG header: signature, then the IHDR chunk's width and height.
    icon = (ROOT / p["icon"]).read_bytes()
    width, height = int.from_bytes(icon[16:20], "big"), int.from_bytes(icon[20:24], "big")
    if not icon.startswith(b"\x89PNG\r\n\x1a\n") or width != height or not 512 <= width <= 2048 or len(icon) >= 2_000_000:
        raise ValueError("Plugin icon must be a square PNG, 512 to 2048 pixels, under 2 MB")
    skip = {".git", "__pycache__", "dist", ".DS_Store"}
    files = [f for f in ROOT.rglob("*") if f.is_file() and not skip & set(f.relative_to(ROOT).parts)]
    if len(files) > 512:
        raise ValueError(f"Plugin has {len(files)} files; the directory holds one above 512 for review")
    for f in files:
        if f == (ROOT / p["icon"]).resolve():
            continue
        data = f.read_bytes()
        if len(data) >= 256 * 1024 or b"\0" in data:
            raise ValueError(f"Plugin file must be text under 256 KiB: {f.relative_to(ROOT)}")


def validate():
    catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    names = [r["name"] for r in catalog]
    if len(names) != len(set(names)) or len({r["id"] for r in catalog}) != len(names):
        raise ValueError("Duplicate catalog identity")
    actual = {p.parent.name for p in SKILLS.glob("*/SKILL.md")}
    if actual != set(names):
        raise ValueError("Catalog and skill folders differ")
    for row in catalog:
        folder = SKILLS / row["name"]
        # A symlink passes every check here and breaks when the folder is copied alone.
        links = [p for p in [folder, *folder.rglob("*")] if p.is_symlink()]
        if links:
            raise ValueError("Symlink in standalone package: " + ", ".join(str(p.relative_to(ROOT)) for p in links))
        frontmatter((folder / "SKILL.md").read_text(encoding="utf-8"), row["name"])
        required = ["LICENSE", "assets/report.md", "references/evidence.md",
                    "references/resources.md", "scripts/evidence.py", "agents/openai.yaml"]
        if any(not (folder / p).is_file() or not (folder / p).read_bytes().strip() for p in required):
            raise ValueError("Incomplete or empty file in standalone package: " + row["name"])
        if not re.search(r"^## \S", (folder / "assets/report.md").read_text(encoding="utf-8"), re.M):
            raise ValueError("Report template has no section: " + row["name"])
        for file in folder.rglob("*.md"):
            for target in re.findall(r"\]\(([^)]+)\)", file.read_text(encoding="utf-8")):
                if target.startswith(("https://", "http://", "#")):
                    continue
                path = (file.parent / target.split("#")[0]).resolve()
                if not path.is_relative_to(folder.resolve()) or not path.exists():
                    raise ValueError(f"Missing or external package reference: {file}: {target}")
        if not isinstance(row.get("title"), str) or not row["title"].strip():
            raise ValueError("Empty catalog title: " + row["name"])
        if not 25 <= len(row["short_description"]) <= 64 or "$" + row["name"] not in row["prompt"]:
            raise ValueError("Invalid discovery UI metadata: " + row["name"])
    with (ROOT / "docs/resource-map.csv").open(newline="", encoding="utf-8") as stream:
        resources = list(csv.DictReader(stream))
    urls = [r["url"] for r in resources]
    if len(urls) != len(set(urls)):
        raise ValueError("Duplicate resource URL")
    resource_ids = [r["id"].strip() for r in resources]
    if not all(resource_ids) or len(resource_ids) != len(set(resource_ids)):
        raise ValueError("Empty or duplicate resource id")
    sites = {"obviouslynot.ai", "patent-scanner.com", "patent-actions.com", "patentcontinuation.com"}
    for u in urls:
        # Compare the parsed host, so "https://obviouslynot.ai.example" is not a match.
        parts = urlsplit(u)
        if parts.scheme != "https" or parts.hostname not in sites or parts.port or parts.username:
            raise ValueError("Resource outside the four published sites: " + u)
        # These characters end or break a Markdown link in the generated index.
        if re.search(r"[\s()<>\[\]]", u):
            raise ValueError("Resource URL breaks a Markdown link: " + u)
    if any(re.search(r"[\[\]]", r["title"]) for r in resources):
        raise ValueError("Resource title breaks a Markdown link")
    if any(not all(r[k].strip() for k in ("title", "capability_ids", "extract", "boundary")) for r in resources):
        raise ValueError("Resource row with an empty field")
    ids = {r["id"] for r in catalog}
    if any(not set(r["capability_ids"].replace(" ", "").split(",")) <= ids for r in resources):
        raise ValueError("Resource references unknown capability")
    cases = json.loads((ROOT / "evals/cases.json").read_text(encoding="utf-8"))
    case_ids = [c.get("id") for c in cases]
    if len(case_ids) != len(set(case_ids)) or not all(isinstance(i, str) and i for i in case_ids):
        raise ValueError("Empty or duplicate evaluation case id")
    for case in cases:
        if case.get("skill") not in names:
            raise ValueError(f"Evaluation case {case['id']} names an unknown skill")
        if any(not (ROOT / "evals" / f).is_file() for f in case.get("fixtures", [])):
            raise ValueError(f"Evaluation case {case['id']} names a missing fixture")
    plugin(len(names))
    return len(names), len(resources)


if __name__ == "__main__":
    try:
        count, resources = validate()
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(1)
    print(f"Validated {count} standalone packages and {resources} resource mappings.")
