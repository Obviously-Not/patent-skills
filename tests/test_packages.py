"""Controlled package/helper checks, not model-quality evaluations."""
import copy
import hashlib
import importlib.util
import json
import re
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


evidence = load("evidence", ROOT / "shared/evidence.py")
validator = load("validator", ROOT / "scripts/validate.py")
figures = load("figures", ROOT / "skills/patent-figure-audit/scripts/reconcile_figures.py")


class Packages(unittest.TestCase):
    def test_catalog_and_standalone_references(self):
        with (ROOT / "docs/resource-map.csv").open(newline="", encoding="utf-8") as stream:
            rows = sum(1 for _ in stream) - 1
        self.assertEqual(validator.validate(), (22, rows))

    def test_bundles_match_maintained_sources(self):
        proc = subprocess.run([sys.executable, "scripts/sync_packages.py", "--check"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)

    def test_every_manifest_carries_the_listing(self):
        source = json.loads((ROOT / "plugin.source.json").read_text(encoding="utf-8"))
        for name in (".claude-plugin/plugin.json", "plugin.json", "gemini-extension.json"):
            manifest = json.loads((ROOT / name).read_text(encoding="utf-8"))
            for key in ("name", "version", "description"):
                self.assertEqual(manifest[key], source[key], name)

    def test_plugin_zip_holds_the_skills_and_no_development_files(self):
        with tempfile.TemporaryDirectory() as td:
            copy = Path(td) / "repo"
            shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns(".git", "__pycache__", "dist"))
            build = lambda: subprocess.run([sys.executable, "-I", str(copy / "scripts/build_plugin_zip.py")], check=True, capture_output=True)
            build()
            path = copy / "dist/obviously-not-patent-skills.zip"
            first = path.read_bytes()
            with zipfile.ZipFile(path) as archive:
                names = archive.namelist()
                interface = json.loads(archive.read("plugin.json"))["extensions"]["com.openai"]["interface"]
            self.assertEqual(sum(n.endswith("/SKILL.md") for n in names), 22)
            self.assertEqual({n.split("/")[0] for n in names}, {"LICENSE", "README.md", "assets", "plugin.json", "skills"})
            self.assertIn(interface["logo"].removeprefix("./"), names)
            build()
            self.assertEqual(path.read_bytes(), first)

    def test_shared_block_drift_is_seen(self):
        sync = load("sync", ROOT / "scripts/sync_packages.py")
        text = (ROOT / "skills/patent-scanner/SKILL.md").read_text(encoding="utf-8")
        drifted = text.replace("One notice, once", "One notice, twice", 1)
        self.assertNotEqual(drifted, text)
        self.assertEqual(sync.with_blocks(drifted, "patent-scanner"), text)
        with self.assertRaisesRegex(ValueError, "skills/patent-scanner/SKILL.md needs exactly one pair of notice block markers"):
            sync.with_blocks(text.replace("<!-- /shared:notice -->", ""), "patent-scanner")

    def test_bad_name_not_excused_by_never_use_heading(self):
        text = (ROOT / "skills/patent-scanner/SKILL.md").read_text(encoding="utf-8")
        text = text.replace("name: patent-scanner", "name: Patent Scanner") + "\n## Never Use\n"
        with self.assertRaises(ValueError):
            validator.frontmatter(text, "patent-scanner")

    def test_unknown_keys_rejected(self):
        text = (ROOT / "skills/patent-scanner/SKILL.md").read_text(encoding="utf-8").replace("license: MIT-0", "license: MIT-0\nmade-up: yes")
        with self.assertRaises(ValueError):
            validator.frontmatter(text, "patent-scanner")

    def test_indented_line_outside_metadata_rejected(self):
        text = (ROOT / "skills/patent-scanner/SKILL.md").read_text(encoding="utf-8")
        for key in ("license: MIT-0\n", "name: patent-scanner\n"):
            with self.assertRaises(ValueError):
                validator.frontmatter(text.replace(key, key + "  OR proprietary\n", 1), "patent-scanner")
        validator.frontmatter(text, "patent-scanner")

    def test_resource_urls_and_catalog_titles(self):
        def run(edit):
            with tempfile.TemporaryDirectory() as td:
                copy = Path(td) / "repo"
                shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns(".git", "__pycache__"))
                edit(copy)
                return subprocess.run([sys.executable, "-I", str(copy / "scripts/validate.py")], capture_output=True, text=True)
        def url(new):
            def edit(copy):
                path = copy / "docs/resource-map.csv"
                text = path.read_text(encoding="utf-8")
                path.write_text(text.replace("https://obviouslynot.ai/protecting-creativity-ai", new, 1), encoding="utf-8")
            return edit
        for bad in ("https://obviouslynot.ai.example/x", "https://obviouslynot.ai/a b", "https://obviouslynot.ai/a)b", "http://obviouslynot.ai/x"):
            self.assertEqual(run(url(bad)).returncode, 1, bad)
        def title(copy):
            path = copy / "catalog.json"
            data = json.loads(path.read_text(encoding="utf-8"))
            data[0]["title"] = " "
            path.write_text(json.dumps(data), encoding="utf-8")
        proc = run(title)
        self.assertEqual(proc.returncode, 1)
        self.assertIn("Empty catalog title", proc.stderr)

    def broken_copy(self, name, transform, regenerate=False):
        """Return the validator's and the bundle check's exit codes after one edit."""
        with tempfile.TemporaryDirectory() as td:
            copy = Path(td) / "repo"
            shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns(".git", "__pycache__"))
            path = copy / name
            text = path.read_text(encoding="utf-8")
            changed = transform(text)
            self.assertNotEqual(changed, text, name)
            path.write_text(changed, encoding="utf-8")
            # A change to a shared file is only accepted if the bundles can be rebuilt from it.
            if regenerate and subprocess.run([sys.executable, "-I", str(copy / "scripts/sync_packages.py")], capture_output=True).returncode:
                return ("sync refused",)
            return tuple(subprocess.run([sys.executable, "-I", str(copy / script), *args], capture_output=True, text=True).returncode
                         for script, args in (("scripts/validate.py", []), ("scripts/sync_packages.py", ["--check"])))

    def test_broken_packages_are_rejected(self):
        cases = {
            "workflow deleted": ("skills/family-term-review/SKILL.md", lambda s: s[:s.index("## Inventory the family")]),
            "empty report": ("skills/family-term-review/assets/report.md", lambda s: ""),
            "second block": ("skills/family-term-review/SKILL.md", lambda s: s + "\n<!-- shared:notice -->\nstale\n<!-- /shared:notice -->\n"),
            "empty rules": ("shared/rules.md", lambda s: "", True),
            "duplicate case": ("evals/cases.json", lambda s: s.replace('"id": "N07"', '"id": "N06"')),
            "listing count": ("plugin.source.json", lambda s: s.replace('"22 skills for patent work"', '"21 skills for patent work"'), True),
            "listing name too long": ("plugin.source.json", lambda s: s.replace("Patent Skills by Obviously Not", "Patent Skills by Obviously Not!"), True),
            "manifest edited by hand": ("plugin.json", lambda s: s.replace("2.0.0", "2.0.1", 1)),
            "duplicate resource": ("docs/resource-map.csv", lambda s: s.replace("1,Protecting Creativity", "2,Protecting Creativity", 1)),
        }
        for label, (name, transform, *regenerate) in cases.items():
            with self.subTest(label):
                self.assertNotEqual(self.broken_copy(name, transform, *regenerate), (0, 0), label)

    def test_figure_command_line(self):
        script = ROOT / "skills/patent-figure-audit/scripts/reconcile_figures.py"
        entry = {"value": "1", "locator": "sheet 1"}
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "inventory.json"
            for extra, code in (([], 0), ([{"value": "2", "locator": "p. 3"}], 1)):
                path.write_text(json.dumps({"drawing_figures": [entry], "text_figures": [entry] + extra,
                                            "drawing_characters": [], "text_characters": []}), encoding="utf-8")
                proc = subprocess.run([sys.executable, "-I", str(script), str(path)], capture_output=True, text=True)
                self.assertEqual(proc.returncode, code, proc.stderr)
                self.assertIn("unmatched", json.loads(proc.stdout))

    def test_forward_record_locators_are_within_their_fixtures(self):
        text = (ROOT / "evals/results/2026-12-18-forward-attempts.md").read_text(encoding="utf-8")
        counts = {k: int(v) for k, v in re.findall(r"\b([A-Z])=(\d+)\b", re.search(r"Fixture line counts at \w+: ([^.]+)\.", text).group(1))}
        found = re.findall(r"\b([" + "".join(counts) + r"]):(\d+)(?:-(\d+))?\b", text)
        self.assertTrue(found)
        for source, start, end in found:
            self.assertTrue(1 <= int(start) <= int(end or start) <= counts[source], f"{source}:{start}-{end}")

    def test_symlinked_bundled_file_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            copy = Path(td) / "repo"
            shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns(".git", "__pycache__"))
            helper = copy / "skills/patent-scanner/scripts/evidence.py"
            helper.unlink()
            helper.symlink_to("../../../shared/evidence.py")
            proc = subprocess.run([sys.executable, "-I", str(copy / "scripts/validate.py")], capture_output=True, text=True)
            self.assertEqual(proc.returncode, 1)
            self.assertIn("Symlink in standalone package", proc.stderr)

    def test_relevant_legal_vocabulary_allowed(self):
        validator.frontmatter((ROOT / "skills/patent-authority-research/SKILL.md").read_text(encoding="utf-8"), "patent-authority-research")

    def test_all_skills_have_evaluation_cases(self):
        cases = json.loads((ROOT / "evals/cases.json").read_text(encoding="utf-8"))
        catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
        self.assertEqual({r["skill"] for r in cases}, {r["name"] for r in catalog})
        for row in cases:
            self.assertTrue(row["prompt"])
            self.assertGreaterEqual(len(row["criteria"]), 3)
            for relative in row["fixtures"]:
                self.assertTrue((ROOT / "evals" / relative).is_file(), relative)


class Evidence(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name)
        self.source = self.base / "source.txt"
        self.source.write_text("cache 100 stores data.\nThe threshold is 8.\ncache 10 is mentioned elsewhere.\n", encoding="utf-8")
        self.ledger = {"sources": [{"id": "S1", "path": "source.txt"}],
                       "evidence": [{"id": "E1", "source_id": "S1", "quote": "The threshold is 8.", "start_line": 2, "end_line": 2}]}

    def check(self):
        return evidence.verify(self.ledger, self.base)

    def test_match_and_actual_counts(self):
        result = self.check()
        self.assertTrue(result["all_matched"])
        self.assertEqual(result["counts"], {"matched": 1, "not_found": 0, "not_checked": 0})

    def test_number_ending_in_punctuation_needs_a_boundary(self):
        self.assertTrue(evidence.contains_quote("The threshold is 8.", "The threshold is 8."))
        self.assertTrue(evidence.contains_quote("cost $1,000 today", "$1,000"))
        self.assertFalse(evidence.contains_quote("The threshold is 8.5 ms", "The threshold is 8."))
        self.assertFalse(evidence.contains_quote("cost $1,000,000 today", "$1,000"))
        self.assertFalse(evidence.contains_quote("about 21,000 units", "1,000 units"))

    def test_quote_cannot_drop_a_sign_or_decimal_point(self):
        self.assertFalse(evidence.contains_quote("Below -5 \u00b0C.", "5 \u00b0C"))
        self.assertFalse(evidence.contains_quote("Below \u22125 \u00b0C.", "5 \u00b0C"))
        self.assertFalse(evidence.contains_quote("Tolerate .5 mm.", "5 mm"))
        self.assertFalse(evidence.contains_quote("Delay 4.5 ms.", ".5 ms"))
        self.assertTrue(evidence.contains_quote("Below -5 \u00b0C.", "-5 \u00b0C"))
        self.assertTrue(evidence.contains_quote("Tolerate .5 mm.", ".5 mm"))
        self.assertTrue(evidence.contains_quote("Delay 4.5 ms.", "4.5 ms"))
        self.assertTrue(evidence.contains_quote("pages 3 and 5 mm", "5 mm"))

    def test_quote_cannot_drop_a_tolerance_or_range_start(self):
        for text in ("x \u00b15 mm", "between 3\u20135 mm", "between 3-5 mm", "cost $5 mm"):
            self.assertFalse(evidence.contains_quote(text, "5 mm"), text)
        for text in ("(5 mm)", "\"5 mm\"", "\u201c5 mm\u201d", "5 mm"):
            self.assertTrue(evidence.contains_quote(text, "5 mm"), text)

    def test_unchecked_locator_keys_are_reported(self):
        for extra in ({"line": 1}, {"locator": {"start_line": 1, "end_line": 1}}):
            row = {"id": "E1", "source_id": "S1", "quote": "The threshold is 8.", **extra}
            self.ledger["evidence"] = [row]
            self.assertEqual(self.check()["evidence"][0]["status"], "not_checked", extra)
        self.ledger["evidence"][0].update(start_line=2, end_line=2)
        self.assertEqual(self.check()["evidence"][0]["status"], "matched")

    def test_hash_must_be_hex_or_null(self):
        self.ledger["sources"][0]["sha256"] = None
        self.assertTrue(self.check()["all_matched"])
        for bad in (False, "abc", "A" * 64):
            self.ledger["sources"][0]["sha256"] = bad
            with self.assertRaises(ValueError):
                self.check()

    def test_bad_bounds_on_one_row_leave_the_others_checked(self):
        self.ledger["evidence"].append({"id": "E2", "source_id": "S1", "quote": "cache", "start_line": 2, "end_line": 9})
        result = self.check()
        self.assertEqual([r["status"] for r in result["evidence"]], ["matched", "not_checked"])
        self.assertIn("Invalid line bounds", result["evidence"][1]["reason"])

    def test_null_bounds_are_absent_bounds(self):
        self.ledger["evidence"][0].update(start_line=None, end_line=None)
        self.assertEqual(self.check()["evidence"][0]["status"], "matched")

    def test_line_numbers_count_only_line_breaks(self):
        self.source.write_text("form\ffeed and\u2028separator\nThe threshold is 8.\n", encoding="utf-8")
        self.assertEqual(self.check()["evidence"][0]["status"], "matched")
        self.assertEqual(evidence.manifest([str(self.source)])["sources"][0]["lines"], 2)

    def test_ledger_with_a_byte_order_mark_is_read(self):
        path = self.base / "ledger.json"
        path.write_text("\ufeff" + json.dumps(self.ledger), encoding="utf-8")
        proc = subprocess.run([sys.executable, "-I", str(ROOT / "shared/evidence.py"), "verify", str(path)], capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stderr)

    def test_empty_evidence_exits_one(self):
        path = self.base / "ledger.json"
        path.write_text(json.dumps({"sources": self.ledger["sources"], "evidence": []}), encoding="utf-8")
        proc = subprocess.run([sys.executable, "-I", str(ROOT / "shared/evidence.py"), "verify", str(path)], capture_output=True, text=True)
        self.assertEqual(proc.returncode, 1, proc.stderr)

    def test_wrong_locator_does_not_match_elsewhere(self):
        self.ledger["evidence"][0].update(start_line=1, end_line=1)
        self.assertEqual(self.check()["evidence"][0]["status"], "not_found")

    def test_number_cannot_match_longer_character_prefix(self):
        self.ledger["evidence"][0].update(quote="cache 10", start_line=1, end_line=1)
        self.assertEqual(self.check()["evidence"][0]["status"], "not_found")

    def test_changed_hash_blocks_verification(self):
        self.ledger["sources"][0]["sha256"] = "0" * 64
        result = self.check()
        self.assertFalse(result["all_matched"])
        self.assertEqual(result["sources"]["S1"]["status"], "source_changed")

    def test_whitespace_only_normalization(self):
        self.ledger["evidence"][0]["quote"] = "The\n threshold is 8."
        self.assertTrue(self.check()["all_matched"])
        self.ledger["evidence"][0]["quote"] = "The threshold is 9."
        self.assertFalse(self.check()["all_matched"])

    def test_empty_quote_and_duplicate_ids_invalid(self):
        self.ledger["evidence"][0]["quote"] = " "
        with self.assertRaises(ValueError):
            self.check()
        self.ledger["evidence"][0]["quote"] = "cache"
        self.ledger["evidence"].append(copy.deepcopy(self.ledger["evidence"][0]))
        with self.assertRaises(ValueError):
            self.check()

    def test_unknown_source_and_invalid_bounds(self):
        self.ledger["evidence"][0]["source_id"] = "missing"
        with self.assertRaises(ValueError):
            self.check()
        self.ledger["evidence"][0].update(source_id="S1", end_line=999)
        self.assertEqual(self.check()["evidence"][0]["status"], "not_checked")
        self.ledger["evidence"][0].update(end_line="2")
        self.assertEqual(self.check()["evidence"][0]["status"], "not_checked")

    def test_missing_source_not_checked(self):
        self.source.unlink()
        self.assertEqual(self.check()["evidence"][0]["status"], "not_checked")

    def test_empty_source_is_a_result_not_invalid_input(self):
        empty = self.base / "empty.txt"
        empty.write_text("", encoding="utf-8")
        self.ledger["sources"].append({"id": "S2", "path": "empty.txt"})
        self.ledger["evidence"].append({"id": "E2", "source_id": "S2", "quote": "x"})
        result = self.check()
        self.assertEqual([r["status"] for r in result["evidence"]], ["matched", "not_found"])

    def test_page_locator_not_silently_ignored(self):
        self.ledger["evidence"][0]["pdf_page"] = 8
        del self.ledger["evidence"][0]["end_line"]
        self.assertEqual(self.check()["evidence"][0]["status"], "not_checked")

    def test_page_note_with_line_bounds_is_still_checked(self):
        self.ledger["evidence"][0].update(page=3, paragraph=None)
        self.assertEqual(self.check()["evidence"][0]["status"], "matched")

    def test_ledger_on_standard_input_writes_nothing(self):
        before = sorted(p.name for p in self.base.iterdir())
        proc = subprocess.run([sys.executable, "-I", str(ROOT / "shared/evidence.py"), "verify", "-"], input=json.dumps(self.ledger), cwd=self.base, capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertTrue(json.loads(proc.stdout)["all_matched"])
        self.assertEqual(sorted(p.name for p in self.base.iterdir()), before)

    def test_manifest_hash(self):
        source = evidence.manifest([str(self.source)])["sources"][0]
        self.assertEqual(source["sha256"], hashlib.sha256(self.source.read_bytes()).hexdigest())

    def test_published_forward_evidence_reproduces(self):
        path = ROOT / "evals/results/source-ledger.json"
        result = evidence.verify(json.loads(path.read_text(encoding="utf-8")), path.parent)
        self.assertTrue(result["all_matched"])
        self.assertEqual(result["counts"]["matched"], 111)

    def test_copied_helper_runs_independently(self):
        folder = self.base / "installed"
        shutil.copytree(ROOT / "skills/claim-support-map", folder)
        ledger = self.base / "ledger.json"
        ledger.write_text(json.dumps(self.ledger), encoding="utf-8")
        proc = subprocess.run([sys.executable, str(folder / "scripts/evidence.py"), "verify", str(ledger)], cwd=self.base, capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertTrue(json.loads(proc.stdout)["all_matched"])

    def test_invalid_cli_json_fails_cleanly(self):
        path = self.base / "bad.json"
        path.write_text("{bad", encoding="utf-8")
        proc = subprocess.run([sys.executable, str(ROOT / "shared/evidence.py"), "verify", str(path)], capture_output=True, text=True)
        self.assertEqual(proc.returncode, 2)
        self.assertIn("error", json.loads(proc.stderr))


class Figures(unittest.TestCase):
    def entry(self, value, name="cache"):
        return {"value": value, "locator": "sheet 1", "name": name}

    def inventory(self):
        return {"drawing_figures": [self.entry("2A")], "text_figures": [self.entry("2A")],
                "drawing_characters": [self.entry("102"), self.entry("102a"), self.entry("102")],
                "text_characters": [self.entry("102")], "unreadable": []}

    def test_suffixes_and_actual_counts(self):
        result = figures.reconcile(self.inventory())
        self.assertEqual(result["counts"]["drawing_characters"], {"unique_values": 2, "occurrences": 3})
        self.assertEqual([r["value"] for r in result["unmatched"]["drawing_characters"]], ["102a"])

    def test_names_are_review_questions(self):
        data = self.inventory()
        data["text_characters"][0]["name"] = "caches"
        self.assertEqual(figures.reconcile(data)["name_questions"][0]["value"], "102")

    def test_unreadable_does_not_become_invented_character(self):
        data = self.inventory()
        data["unreadable"] = [{"locator": "sheet 2, lower right"}]
        result = figures.reconcile(data)
        self.assertEqual(len(result["unreadable"]), 1)
        self.assertEqual(result["counts"]["drawing_characters"]["unique_values"], 2)

    def test_bidirectional_difference(self):
        data = self.inventory()
        data["text_figures"].append(self.entry("3"))
        self.assertEqual(figures.reconcile(data)["unmatched"]["text_figures"][0]["value"], "3")

    def test_null_name_is_an_unknown_name(self):
        data = self.inventory()
        data["text_characters"][0]["name"] = None
        self.assertEqual(figures.reconcile(data)["name_questions"], [])

    def test_missing_locator_invalid(self):
        data = self.inventory()
        data["text_figures"][0].pop("locator")
        with self.assertRaises(ValueError):
            figures.reconcile(data)


class Application(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not shutil.which("node"):
            raise unittest.SkipTest("Node is required for mechanical checks")

    def run_checker(self, kind="N", overrides=None):
        data = json.loads((ROOT / "evals/fixtures/draft.json").read_text(encoding="utf-8"))
        data["kind"] = kind
        data.update(overrides or {})
        proc = subprocess.run(["node", str(ROOT / "skills/application-draft-review/scripts/application_check.cjs")], input=json.dumps(data), capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        return json.loads(proc.stdout)

    def test_planted_dependency_figure_and_word_issues(self):
        ids = {f["check"] for f in self.run_checker()["findings"]}
        self.assertTrue({"M4", "M5", "M6"} <= ids)

    def test_provisional_skips_nonprovisional_checks(self):
        result = self.run_checker("P")
        self.assertTrue({"M1", "M2", "M3"} <= set(result["notRun"]))
        self.assertFalse({"M1", "M2", "M3"} & {f["check"] for f in result["findings"]})

    def test_invalid_kind_not_silently_nonprovisional(self):
        proc = subprocess.run(["node", str(ROOT / "skills/application-draft-review/scripts/application_check.cjs")], input='{"kind":"unknown"}', capture_output=True, text=True)
        self.assertEqual(proc.returncode, 2)
        self.assertIn("error", json.loads(proc.stderr))

    def test_title_and_abstract_boundaries(self):
        below = self.run_checker(overrides={"title": "x" * 500, "abstract": " ".join(["word"] * 150)})
        self.assertFalse({"M2", "M3"} & {r["check"] for r in below["findings"]})
        above = self.run_checker(overrides={"title": "x" * 501, "abstract": " ".join(["word"] * 151)})
        self.assertTrue({"M2", "M3"} <= {r["check"] for r in above["findings"]})

    def test_numeral_reading_list_and_incorporation(self):
        text = "BACKGROUND\nExisting caches.\nBRIEF DESCRIPTION OF THE DRAWINGS\nFIG. 1 shows storage.\nDETAILED DESCRIPTION\nFIG. 1 shows cache 100. The cache 100 holds data. A buffer 100 holds data. The buffer 100 is active. The manual is incorporated by reference."
        result = self.run_checker(overrides={"description": text})
        self.assertTrue({"M7", "M8"} <= {r["check"] for r in result["findings"]})

    def test_section_order_reported(self):
        self.assertIn("M1", {r["check"] for r in self.run_checker()["findings"]})

    def m4(self, description):
        body = "BACKGROUND\nExisting widgets.\n" + description
        result = self.run_checker(overrides={"description": body, "claims": "1. A widget."})
        return sorted(f["finding"] for f in result["findings"] if f["check"] == "M4"), result

    def test_figure_lists_are_not_ranges(self):
        found, _ = self.m4("BRIEF DESCRIPTION OF THE DRAWINGS\nFIGS. 1 and 5 are views.\nDETAILED DESCRIPTION\nFIG. 1 shows a widget. FIG. 5 shows more.")
        self.assertEqual(found, [])
        found, _ = self.m4("BRIEF DESCRIPTION OF THE DRAWINGS\nFIGS. 1, 2 and 3 are views.\nDETAILED DESCRIPTION\nFIG. 1 shows a widget. FIG. 2 and FIG. 3 show more.")
        self.assertEqual(found, [])
        found, _ = self.m4("BRIEF DESCRIPTION OF THE DRAWINGS\nFIGS. 1-3 are views.\nDETAILED DESCRIPTION\nFIG. 1 shows a widget. FIG. 3 shows more.")
        self.assertEqual(found, ["FIG. 2 is listed but never referred to in the description"])
        found, _ = self.m4("BRIEF DESCRIPTION OF THE DRAWINGS\nFIG. 1 is a view.\nDETAILED DESCRIPTION\nIn FIG. 1, 200 denotes a widget.")
        self.assertEqual(found, [])

    def test_figure_suffixes_are_compared(self):
        found, _ = self.m4("BRIEF DESCRIPTION OF THE DRAWINGS\nFIG. 1A is a view. FIG. 1B is a view.\nDETAILED DESCRIPTION\nFIG. 1A shows a widget.")
        self.assertEqual(found, ["FIG. 1B is listed but never referred to in the description"])
        found, _ = self.m4("BRIEF DESCRIPTION OF THE DRAWINGS\nFIGS. 1A-1C are views.\nDETAILED DESCRIPTION\nFIG. 1 shows a widget.")
        self.assertEqual(found, [])

    def test_detailed_description_of_the_drawings_is_the_body(self):
        found, result = self.m4("BRIEF DESCRIPTION OF THE DRAWINGS\nFIG. 1 is a view.\nDETAILED DESCRIPTION OF THE DRAWINGS\nFIG. 1 shows a widget.")
        self.assertEqual(found, [])
        self.assertNotIn("no detailed description section", {f["finding"] for f in result["findings"]})

    def test_title_case_headings_are_read(self):
        found, result = self.m4("Brief Description of the Drawings\nFIG. 1 is a view.\nDetailed Description of the Drawings\nFIG. 1 shows a widget. FIG. 2 shows more.")
        self.assertEqual(found, ["FIG. 2 is referred to but not listed"])
        self.assertNotIn("M4", result["notRun"])

    def test_a_section_name_starting_with_abstract_does_not_end_the_description(self):
        found, result = self.m4("BRIEF DESCRIPTION OF THE DRAWINGS\nFIG. 1 is a view.\nDETAILED DESCRIPTION\nFIG. 1 shows a widget.\nABSTRACTION LAYER\nFIG. 2 shows a layer.")
        self.assertEqual(found, ["FIG. 2 is referred to but not listed"])
        self.assertIsNone(result["read"]["stoppedAt"])
        _, result = self.m4("DETAILED DESCRIPTION\nA widget.\nABSTRACT\nFIG. 9 shows a widget.")
        self.assertEqual(result["read"]["stoppedAt"], "ABSTRACT")

    def test_figure_list_ends_before_a_part_number(self):
        found, _ = self.m4("BRIEF DESCRIPTION OF THE DRAWINGS\nFIGS. 1 and 2 are views.\nDETAILED DESCRIPTION\nIn FIGS. 1 and 2, 100 denotes a widget.")
        self.assertEqual(found, [])

    def test_amendment_status_and_wrapped_references(self):
        result = self.run_checker(overrides={"claims": "1. (Original) A device.\n2. (Currently amended) The device of claim 1.\n3. The device of claim\n   9."})
        self.assertEqual(result["read"]["claims"], 3)
        self.assertEqual(result["read"]["independent"], 1)
        self.assertEqual([f["data"] for f in result["findings"] if f["check"] == "M5"], [{"claim": 3, "ref": "9"}])

    def test_heading_forms_with_colons_and_enumerators(self):
        claims_text = "1. A method comprising a sprocket gearbox."
        _, result = self.m4("BRIEF DESCRIPTION OF THE DRAWINGS\nFIG. 1 is a view.\nDETAILED DESCRIPTION\nFIG. 1 shows a widget.\nWHAT IS CLAIMED IS:\n" + claims_text)
        self.assertEqual(result["read"]["stoppedAt"], "WHAT IS CLAIMED IS:")
        found, result = self.m4("II. BRIEF DESCRIPTION OF THE DRAWINGS\nFIG. 1 is a view.\nIII. DETAILED DESCRIPTION\nFIG. 1 shows a widget. FIG. 2 shows more.")
        self.assertEqual(found, ["FIG. 2 is referred to but not listed"])
        self.assertNotIn("no detailed description section", {f["finding"] for f in result["findings"]})

    def test_subheadings_do_not_switch_the_section(self):
        found, result = self.m4("BRIEF DESCRIPTION OF THE DRAWINGS\nFIG. 1 is a view.\nFIG. 2 is a flow chart.\nDETAILED DESCRIPTION\nFIG. 1 shows a widget.\nDescription of Figure 2\nFIG. 2 shows the steps.\nBackground Subtraction Module\nIt removes noise.")
        self.assertEqual(found, [])
        self.assertNotIn("M1", {f["check"] for f in result["findings"]})

    def test_canceled_claims_are_not_merged(self):
        result = self.run_checker(overrides={"claims": "1. A device.\n2. (Canceled)\n3-5. (Canceled)\n6. The device of claim 2."})
        self.assertEqual(result["read"]["claims"], 2)
        self.assertEqual([f["data"] for f in result["findings"] if f["check"] == "M5"], [{"claim": 6, "ref": "2"}])
        self.assertFalse([f for f in result["findings"] if f["check"] == "M6" and f["data"]["word"] == "canceled"])

    def test_figure_range_with_repeated_prefix(self):
        found, _ = self.m4("BRIEF DESCRIPTION OF THE DRAWINGS\nFIGS. 1-3 are views.\nDETAILED DESCRIPTION\nFIG. 1 through FIG. 3 show the device 100. In FIG. 1, 200 denotes a part.")
        self.assertEqual(found, [])

    def m5(self, claims):
        result = self.run_checker(overrides={"claims": claims})
        return [f["data"] for f in result["findings"] if f["check"] == "M5"]

    def test_claim_lists_ranges_and_order(self):
        self.assertEqual(self.m5("1. A widget.\n2. The widget of any of claims 1 or 9."), [{"claim": 2, "ref": "9"}])
        self.assertEqual(self.m5("1. A widget.\n2. The widget of claim 1.\n3. The widget of any of claims 1-2."), [])
        self.assertEqual(self.m5("1. A widget.\n2. The widget of claim 1.\n3. The widget of claims 1 to 4."), [{"claim": 3, "ref": "3"}, {"claim": 3, "ref": "4"}])
        self.assertEqual(self.m5("2. The widget of claim 1.\n1. A widget."), [{"claim": 2, "ref": "1"}])
        self.assertEqual(self.m5("1. A widget.\n2. The widget of claim 1, 20 times."), [])

    def test_figure_ranges_and_an_empty_drawings_list(self):
        found, _ = self.m4("BRIEF DESCRIPTION OF THE DRAWINGS\nFIGS. 1-31 are views.\nDETAILED DESCRIPTION\nFIGS. 1 and 31 show the widget.")
        self.assertIn("FIG. 2 is listed but never referred to in the description", found)
        found, result = self.m4("BRIEF DESCRIPTION OF THE DRAWINGS\nFIGS. 1-500 are views.\nDETAILED DESCRIPTION\nFIG. 1 shows the widget.")
        self.assertEqual(found, [])
        self.assertIn("M4", result["notRun"])
        found, _ = self.m4("BRIEF DESCRIPTION OF THE DRAWINGS\n\nDETAILED DESCRIPTION\nFIG. 2 shows the widget.")
        self.assertEqual(found, ["FIG. 2 is referred to but not listed"])

    def test_numeral_suffix_and_incorporation_wording(self):
        text = ("BACKGROUND\nx\nBRIEF DESCRIPTION OF THE DRAWINGS\nFIG. 1 is a view.\nDETAILED DESCRIPTION\nFIG. 1 shows a widget. "
                "A sensor 100A monitors a sensor 100A. A battery 100A charges a battery 100A. The code incorporates a reference counter.")
        result = self.run_checker(overrides={"description": text})
        self.assertIn("M7", {f["check"] for f in result["findings"]})
        self.assertNotIn("M8", {f["check"] for f in result["findings"]})
        result = self.run_checker(overrides={"description": text + " The manual is incorporated herein by reference."})
        messages = [f["finding"] for f in result["findings"] if f["check"] == "M8"]
        self.assertEqual(len(messages), 1)
        self.assertNotIn("B12", messages[0])

    def test_long_1_77_heading_is_read(self):
        text = ("BACKGROUND\nx\nBRIEF DESCRIPTION OF THE DRAWINGS\nFIG. 1 is a view.\nDETAILED DESCRIPTION\nFIG. 1 shows a widget.\n"
                "STATEMENT REGARDING PRIOR DISCLOSURES BY THE INVENTOR OR A JOINT INVENTOR\nNone.")
        result = self.run_checker(overrides={"description": text})
        self.assertIn("sections out of the 1.77(b) order", " ".join(f["finding"] for f in result["findings"] if f["check"] == "M1"))

    def test_no_drawings_section_needed_without_figures(self):
        text = "TECHNICAL FIELD\nWidgets.\nSUMMARY\nA widget.\nDETAILED DESCRIPTION\nThe widget turns."
        result = self.run_checker(overrides={"description": text})
        self.assertNotIn("no drawings description section", {f["finding"] for f in result["findings"]})
        text = text.replace("The widget turns.", "FIG. 1 shows the widget.")
        result = self.run_checker(overrides={"description": text})
        self.assertIn("no drawings description section", {f["finding"] for f in result["findings"]})

    def test_capitalized_claim_reference_is_dependent(self):
        result = self.run_checker(overrides={"claims": "1. A device. 2. The device of Claim 1, wherein a gear. 3. The device of Claim 4."})
        self.assertEqual(result["read"]["independent"], 1)
        m5 = [f["data"] for f in result["findings"] if f["check"] == "M5"]
        self.assertEqual(m5, [{"claim": 3, "ref": "4"}])

    def test_copied_package_is_independent(self):
        with tempfile.TemporaryDirectory() as td:
            folder = Path(td) / "installed"
            shutil.copytree(ROOT / "skills/application-draft-review", folder)
            proc = subprocess.run(["node", str(folder / "scripts/application_check.cjs")], input=(ROOT / "evals/fixtures/draft.json").read_text(encoding="utf-8"), cwd=td, capture_output=True, text=True)
            self.assertEqual(proc.returncode, 0, proc.stderr)
            self.assertIn("findings", json.loads(proc.stdout))


if __name__ == "__main__":
    unittest.main()
