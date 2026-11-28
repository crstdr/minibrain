"""Distribution checks for the optional plugins."""

from html import unescape
from html.parser import HTMLParser
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
PLUGINS = ROOT / "plugins"
APP = PLUGINS / "app"
SAMPLE = APP / "sample/collection.roadmap"


class ResourceReferences(HTMLParser):
    def __init__(self):
        super().__init__()
        self.references = []

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name in {"src", "srcset", "href", "xlink:href", "poster"}:
                if not (name == "href" and value and value.startswith("#")):
                    self.references.append((tag, name, value))


class PluginTests(unittest.TestCase):
    def test_plugin_entrypoints_exist(self):
        for path in ("README.md", "app/SETUP.md", "app/TASKS.md",
                     "app/agents_map.py", "app/tasks.py", "app/web/roadmap.html"):
            with self.subTest(path=path):
                self.assertTrue((PLUGINS / path).is_file())

    def test_plugin_setup_has_no_unresolved_placeholders(self):
        for path in PLUGINS.rglob("SETUP.md"):
            with self.subTest(path=path.relative_to(ROOT)):
                self.assertNotIn("TODO", path.read_text(encoding="utf-8"))

    def test_plugin_folders_match_their_manifests(self):
        for folder in (APP,):
            listed = {}
            for line in (folder / "MANIFEST.sha256").read_text(encoding="utf-8").splitlines():
                digest, name = line.split(None, 1)
                listed[name.lstrip("*").removeprefix("./")] = digest
            present = {path.relative_to(folder).as_posix() for path in folder.rglob("*")
                       if path.is_file() and path.name != "MANIFEST.sha256"}
            with self.subTest(folder=folder.name):
                self.assertEqual(set(listed), present)
                for name, digest in listed.items():
                    self.assertEqual(hashlib.sha256((folder / name).read_bytes()).hexdigest(), digest, name)

    def test_roadmap_pages_have_no_external_loads(self):
        for folder in (APP,):
            for path in sorted((folder / "web").glob("*.html")) + sorted((folder / "web").glob("*.css")):
                with self.subTest(path=path.relative_to(ROOT)):
                    text = path.read_text(encoding="utf-8")
                    if path.suffix == ".html":
                        parser = ResourceReferences()
                        parser.feed(text)
                        self.assertFalse([ref for ref in parser.references if re.match(r"(?i)[a-z]+:|//", ref[2] or "")])
                    self.assertNotRegex(text, r"(?i)https?://|@import\b")

    def roadmap(self, *args, collection=SAMPLE):
        return subprocess.run([sys.executable, "-B", str(APP / "tasks.py"), "--collection", str(collection), *args],
                              text=True, capture_output=True, timeout=30)

    def test_check_collections_exit_status(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            registry = root / "registry.json"

            def check(*args):
                return subprocess.run(
                    [sys.executable, "-B", str(APP / "agents_map.py"), "--check-collections", *args],
                    text=True, capture_output=True, timeout=30, env={**os.environ, "HOME": tmp})

            def with_registry():
                return check("--demo", "--collections", str(registry))

            # Explicit missing path is a setup error; the not-yet-configured default is not.
            self.assertNotEqual(with_registry().returncode, 0)
            (root / "windowSessions.json").write_text('{"windows":[]}')
            empty = check("--app-support", tmp, "--state-dir", tmp)
            self.assertEqual(empty.returncode, 0, empty.stderr)
            self.assertIn("No collections registered", empty.stdout)

            # A directory simulates a read error even when the suite runs as root.
            registry.mkdir()
            self.assertNotEqual(with_registry().returncode, 0)
            registry.rmdir()
            for invalid in ("{", "null", '{"version":1,"collections":{}}'):
                with self.subTest(registry=invalid):
                    registry.write_text(invalid)
                    result = with_registry()
                    self.assertNotEqual(result.returncode, 0)
                    self.assertTrue(result.stderr.strip())
            registry.write_text('{"version":1,"collections":[]}')
            self.assertEqual(with_registry().returncode, 0)

            # A recoverable skipped entry and an unassigned notice both keep the check usable.
            inbox = root / "collection.awaiting-acknowledgment"
            inbox.mkdir()
            (inbox / "notice.md").write_text("# Notice\n- state: awaiting-user\n")
            registry.write_text(json.dumps([{}, {"id": "notices", "collection": str(inbox)}]))
            routed = with_registry()
            self.assertEqual(routed.returncode, 0, routed.stderr)
            self.assertIn("1 -> top-bar Attention", routed.stdout)
            self.assertIn("warning:", routed.stdout)

    def test_sample_roadmap_passes_both_checks(self):
        result = self.roadmap("check")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
        with tempfile.TemporaryDirectory() as tmp:
            brain = Path(tmp)
            shutil.copytree(ROOT / "starter", brain, dirs_exist_ok=True)
            shutil.copytree(SAMPLE, brain / "collection.roadmap")
            for command in (["init", "-q"], ["add", "-A"],
                            ["-c", "user.name=test", "-c", "user.email=test@example.invalid", "commit", "-qm", "init"]):
                subprocess.run(["git", *command], cwd=brain, env=env, check=True, capture_output=True)
            result = subprocess.run([sys.executable, "-B", "tools/minibrain.py", "check"],
                                    cwd=brain, env=env, text=True, capture_output=True, timeout=60)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertNotIn("PROBLEM", result.stdout)

    def test_roadmap_check_reports_a_dependency_cycle(self):
        with tempfile.TemporaryDirectory() as tmp:
            copy = Path(tmp) / "collection.roadmap"
            shutil.copytree(SAMPLE, copy)
            record = copy / "pick-cover.md"
            lines = record.read_text(encoding="utf-8").splitlines()
            last = max(index for index, line in enumerate(lines) if line.startswith("- "))
            lines.insert(last + 1, "- needs: layout-pages")
            record.write_text("\n".join(lines) + "\n", encoding="utf-8")
            result = self.roadmap("check", collection=copy)
        self.assertEqual(result.returncode, 1)
        self.assertIn("cycle", result.stdout + result.stderr)

    def edited_sample(self, tmp, record, change):
        copy = Path(tmp) / "collection.roadmap"
        shutil.copytree(SAMPLE, copy)
        path = copy / record
        path.write_text(change(path.read_text(encoding="utf-8")), encoding="utf-8")
        return copy

    def test_roadmap_check_reports_a_bad_due_date(self):
        with tempfile.TemporaryDirectory() as tmp:
            copy = self.edited_sample(tmp, "gallery-preview.md", lambda text: text.replace("- due: 2026-12-30", "- due: next week"))
            result = self.roadmap("check", collection=copy)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        self.assertIn("gallery-preview", result.stdout + result.stderr)

    def test_roadmap_check_reports_a_cycle_through_serves(self):
        def needs_its_priority(text):
            lines = text.splitlines()
            last = max(index for index, line in enumerate(lines) if line.startswith("- "))
            lines.insert(last + 1, "- needs: accounts")
            return "\n".join(lines) + "\n"
        with tempfile.TemporaryDirectory() as tmp:
            copy = self.edited_sample(tmp, "approve-estimate.md", needs_its_priority)
            result = self.roadmap("check", collection=copy)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("cycle", result.stdout + result.stderr)

    def test_plugin_copy_has_no_local_paths_or_banned_wording(self):
        sources = {
            path.relative_to(ROOT): path.read_text(encoding="utf-8")
            for path in PLUGINS.rglob("*") if path.is_file() and path.suffix != ".png"  # icons are binary
        }
        for filename, heading in (("README.md", "Plugins"), ("SETUP.md", "Optional plugins")):
            match = re.search(
                rf"^## {heading} \(beta\)\n(.*?)(?=^## |\Z)",
                (ROOT / filename).read_text(encoding="utf-8"), re.MULTILINE | re.DOTALL,
            )
            self.assertIsNotNone(match)
            sources[filename] = match[0]
        for path, source in sources.items():
            with self.subTest(path=path):
                source = unescape(source)
                self.assertNotIn("/" + "Users/", source)
                self.assertNotIn("LE" + "GO", source)
                self.assertNotIn("\u2014", source)


if __name__ == "__main__":
    unittest.main()
