#!/usr/bin/env python3
"""Offline source manifests and locator-scoped quotation checks. MIT-0."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys


def normalize(text):
    return " ".join(text.split())


def lines_of(text):
    # Count lines the way an editor does: only CR, LF and CRLF end a line. str.splitlines
    # also splits on form feeds and other separators, which shifts every later line number.
    lines = re.split(r"\r\n|\r|\n", text)
    return lines[:-1] if lines and lines[-1] == "" else lines


def contains_quote(text, quote):
    value = normalize(quote)
    # A truncated final digit must not match a longer reference character.
    # A quote ending in "8." or "1,000" must not match "8.5" or "1,000,000" either.
    # A quote that starts with a digit must start a token: only the start of the text,
    # a space or an opening bracket or quote mark may precede it. Anything else (a sign,
    # a tolerance, a range, a currency mark, a decimal point) would be dropped from the
    # number: "5 °C" is not in "-5 °C" or "±5 °C", and "5 mm" is not in "3-5 mm".
    # And ".5 ms" is not in "4.5 ms".
    left = r"(?<!\w)" if value[0].isalnum() or value[0] == "_" else ""
    if value[0].isdigit():
        left = "(?<![^\\s(\\[{\"'\u201c\u2018])"
    elif value[0] in ".," and value[1:2].isdigit():
        left += r"(?<!\d)"
    right = r"(?!\w)" if value[-1].isalnum() or value[-1] == "_" else ""
    if re.search(r"\d[.,]?$", value):
        right += r"(?![.,]?\d)"
    return re.search(left + re.escape(value) + right, normalize(text)) is not None


def manifest(paths):
    result = []
    for i, name in enumerate(paths, 1):
        path = Path(name)
        data = path.read_bytes()
        text = data.decode("utf-8")
        result.append({"id": f"S{i}", "path": name,
                       "sha256": hashlib.sha256(data).hexdigest(),
                       "lines": len(lines_of(text)), "bytes": len(data)})
    return {"schema_version": "1.0", "sources": result, "evidence": [],
            "findings": [], "questions": [], "not_checked": []}


# Keys that name a place in a source. Only start_line and end_line are checked; any
# other such key (a page, a paragraph, a single "line", a nested "locator") is one
# the helper cannot check, so the row is reported rather than matched anywhere.
CHECKED_BOUNDS = ("start_line", "end_line")
LOCATOR_KEY = re.compile(r"line|page|para|loc|column|section", re.I)


def unique_ids(items, kind):
    if not isinstance(items, list):
        raise ValueError(f"{kind} must be an array")
    result = {}
    for item in items:
        if not isinstance(item, dict) or not isinstance(item.get("id"), str) or not item["id"]:
            raise ValueError(f"Every {kind} entry needs a nonempty string id")
        if item["id"] in result:
            raise ValueError(f"Duplicate {kind} id: {item['id']}")
        result[item["id"]] = item
    return result


def verify(ledger, base):
    if not isinstance(ledger, dict):
        raise ValueError("Ledger must be an object")
    sources = unique_ids(ledger.get("sources"), "sources")
    evidence = unique_ids(ledger.get("evidence"), "evidence")
    source_results, texts = {}, {}
    for sid, source in sources.items():
        if not isinstance(source.get("path"), str) or not source["path"]:
            source_results[sid] = {"status": "not_checked", "reason": "No local text path"}
            continue
        try:
            data = (base / source["path"]).read_bytes()
            text = data.decode("utf-8")
        except (OSError, UnicodeError) as exc:
            source_results[sid] = {"status": "not_checked", "reason": str(exc)}
            continue
        digest = hashlib.sha256(data).hexdigest()
        expected = source.get("sha256")
        if expected is not None and not (isinstance(expected, str) and re.fullmatch(r"[0-9a-f]{64}", expected)):
            raise ValueError(f"sha256 on {sid} must be 64 lowercase hex digits or null")
        if expected is not None and expected != digest:
            source_results[sid] = {"status": "source_changed", "sha256": digest}
            continue
        source_results[sid] = {"status": "read", "sha256": digest,
                               "lines": len(lines_of(text))}
        texts[sid] = text
    checked = []
    for eid, item in evidence.items():
        row = {"id": eid, "source_id": item.get("source_id")}
        sid = item.get("source_id")
        if not isinstance(sid, str) or sid not in sources:
            raise ValueError(f"Unknown source_id on {eid}")
        quote = item.get("quote")
        if not isinstance(quote, str) or not normalize(quote):
            raise ValueError(f"Nonempty quote required on {eid}")
        if sid not in texts:
            row.update(status="not_checked", reason=source_results[sid]["status"])
        elif (any(LOCATOR_KEY.search(k) and k not in CHECKED_BOUNDS for k in item)
              and (item.get("start_line") is None or item.get("end_line") is None)):
            other = sorted(k for k in item if LOCATOR_KEY.search(k) and k not in CHECKED_BOUNDS)
            row.update(status="not_checked", reason="Only start_line and end_line are checked; give both to check a row that also has " + ", ".join(other))
        elif not lines_of(texts[sid]):
            row.update(status="not_found", reason="Source text is empty")
        else:
            lines = lines_of(texts[sid])
            # A null bound is an absent bound.
            start = 1 if item.get("start_line") is None else item["start_line"]
            end = len(lines) if item.get("end_line") is None else item["end_line"]
            if type(start) is not int or type(end) is not int or start < 1 or end < start or end > len(lines):
                # One bad locator is a finding about that row, not a reason to stop
                # checking every other row.
                row.update(status="not_checked", reason=f"Invalid line bounds: {start}-{end} in a {len(lines)}-line source")
                checked.append(row)
                continue
            matched = contains_quote("\n".join(lines[start - 1:end]), quote)
            row.update(status="matched" if matched else "not_found", start_line=start, end_line=end)
        checked.append(row)
    counts = {status: sum(r["status"] == status for r in checked)
              for status in ("matched", "not_found", "not_checked")}
    return {"sources": source_results, "evidence": checked, "counts": counts,
            "all_matched": bool(checked) and counts["matched"] == len(checked)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("manifest").add_argument("paths", nargs="+")
    sub.add_parser("verify").add_argument("ledger")
    args = parser.parse_args()
    try:
        if args.command == "manifest":
            output, status = manifest(args.paths), 0
        else:
            if args.ledger == "-":
                # A ledger on standard input lets a read-only task verify without
                # writing a file; its paths resolve from the current folder.
                output = verify(json.loads(sys.stdin.read().lstrip("\ufeff")), Path.cwd())
            else:
                path = Path(args.ledger).resolve()
                output = verify(json.loads(path.read_text(encoding="utf-8-sig")), path.parent)
            status = 0 if output["all_matched"] else 1
    except (OSError, UnicodeError, ValueError, TypeError) as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 2
    print(json.dumps(output, ensure_ascii=False, indent=2))
    return status


if __name__ == "__main__":
    sys.exit(main())
