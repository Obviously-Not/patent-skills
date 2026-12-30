#!/usr/bin/env python3
"""Reconcile supplied figure inventories. No PDF/image recognition. MIT-0."""
import argparse
import json
from pathlib import Path
import sys

FIELDS = ("drawing_figures", "text_figures", "drawing_characters", "text_characters")


def entries(data, field):
    values = data.get(field)
    if not isinstance(values, list):
        raise ValueError(f"{field} must be an array, including when empty")
    result = {}
    for item in values:
        if not isinstance(item, dict):
            raise ValueError(f"{field} entries must be objects")
        value, locator = item.get("value"), item.get("locator")
        if not isinstance(value, str) or not value.strip() or not isinstance(locator, str) or not locator.strip():
            raise ValueError(f"{field} entries need nonempty string value and locator")
        # An unknown name is null, as in every other ledger these skills write.
        if item.get("name") is not None and not isinstance(item["name"], str):
            raise ValueError("name must be a string or null")
        result.setdefault(value.strip(), []).append(item)
    return result


def reconcile(data):
    if not isinstance(data, dict):
        raise ValueError("Inventory must be an object")
    groups = {field: entries(data, field) for field in FIELDS}
    unreadable = data.get("unreadable", [])
    if not isinstance(unreadable, list) or any(not isinstance(x, dict) or not isinstance(x.get("locator"), str) or not x["locator"].strip() for x in unreadable):
        raise ValueError("unreadable must be an array of objects with locators")
    result = {"counts": {}, "unmatched": {}, "name_questions": [], "unreadable": unreadable,
              "scope": "Supplied inventories only; this script does not inspect drawing images."}
    for field, items in groups.items():
        result["counts"][field] = {"unique_values": len(items), "occurrences": sum(map(len, items.values()))}
    for left, right in (("drawing_figures", "text_figures"), ("drawing_characters", "text_characters")):
        for a, b in ((left, right), (right, left)):
            result["unmatched"][a] = [{"value": value, "occurrences": groups[a][value]}
                                      for value in sorted(groups[a].keys() - groups[b].keys())]
    all_characters = {}
    for field in ("drawing_characters", "text_characters"):
        for value, occurrences in groups[field].items():
            all_characters.setdefault(value, []).extend(occurrences)
    for value, occurrences in sorted(all_characters.items()):
        names = sorted({" ".join(x["name"].lower().split()) for x in occurrences if (x.get("name") or "").strip()})
        if len(names) > 1:
            result["name_questions"].append({"value": value, "names": names,
                                            "occurrences": occurrences,
                                            "reason": "Review possible synonyms or different parts; not an automatic error"})
    result["needs_review"] = bool(unreadable or result["name_questions"] or any(result["unmatched"].values()))
    result["has_inventory"] = any(groups.values())
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inventory")
    args = parser.parse_args()
    try:
        result = reconcile(json.loads(Path(args.inventory).read_text(encoding="utf-8-sig")))
    except (ValueError, OSError, UnicodeError, TypeError) as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    return 1 if result["needs_review"] or not result["has_inventory"] else 0


if __name__ == "__main__":
    sys.exit(main())
