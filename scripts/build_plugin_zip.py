#!/usr/bin/env python3
"""Build the ZIP that OpenAI's plugin directory takes, from the same files. MIT-0."""
from pathlib import Path
import json
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]


def members():
    """Return the package's files: the manifest, what it names, and the skills."""
    icon = json.loads((ROOT / "plugin.source.json").read_text(encoding="utf-8"))["icon"]
    skills = [p for p in (ROOT / "skills").rglob("*")
              if p.is_file() and p.name != ".DS_Store" and "__pycache__" not in p.parts]
    return sorted([ROOT / "plugin.json", ROOT / "README.md", ROOT / "LICENSE", ROOT / icon, *skills])


def main():
    out = ROOT / "dist/obviously-not-patent-skills.zip"
    out.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in members():
            # A fixed date, so the same files always give the same ZIP.
            info = zipfile.ZipInfo(path.relative_to(ROOT).as_posix(), (2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, path.read_bytes())
    print(f"Wrote {out.relative_to(ROOT)}: {len(members())} files, {out.stat().st_size} bytes.")


if __name__ == "__main__":
    sys.exit(main())
