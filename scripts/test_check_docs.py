"""Prove that every rule fires, and that docs/rules names the same rules as the scripts.

Usage: python -m unittest discover scripts
"""

import re
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

import check_commit
from check_docs import check
from doc_rules import limits, links, plan, prose, structure

REPOSITORY = Path(__file__).resolve().parent.parent
ALL_RULES = {rule for m in (structure, limits, links, plan, prose) for rule in m.RULES}

GOOD = {
    "README.md": "# Sample\n\nRead the [docs](docs/README.md).\n",
    "docs/README.md": "# Docs\n\nStart at this page.\n\n## Folders\n\n"
                      "- [Plan](plan/README.md)\n- [Decisions](decisions/README.md)\n",
    "docs/decisions/README.md": "# Decisions\n\nGo up to [docs](../README.md).\n\n"
                                "## Files\n\n- [First](0001-first.md)\n",
    "docs/decisions/0001-first.md": "# First\n\nWe chose one option.\n",
    "docs/plan/README.md": "# Plan\n\nGo up to [docs](../README.md).\n\n"
                           "## Folders\n\n- [Phase 0](phase-0/README.md)\n",
    "docs/plan/phase-0/README.md": "# Phase 0\n\nGo up to the [plan](../README.md).\n\n## Steps\n\n"
                                   "1. [One](01-one.md)\n2. [Two](02-two.md)\n\n## Done when\n\nIt works.\n",
    "docs/plan/phase-0/01-one.md": "# One\n\nDo one thing.\n\n## Tasks\n\n1. [ ] Add it.\n\n## Done when\n\nIt runs.\n",
    "docs/plan/phase-0/02-two.md": "# Two\n\nDo the next thing.\n\n## Tasks\n\n1. [ ] Add it.\n\n## Done when\n\nIt runs.\n",
}
PAGE = "docs/decisions/0001-first.md"
STEP = "docs/plan/phase-0/01-one.md"
PHASE = "docs/plan/phase-0/README.md"


def page(body):
    return {PAGE: f"# First\n\nWe chose one option.\n\n{body}\n"}


# Each entry changes the good docs so that one rule breaks. None deletes a file.
BAD = {
    "folder-readme": {"docs/decisions/README.md": None},
    "folder-list": {"docs/decisions/extra.md": "# Extra\n\nNobody lists this page.\n"},
    "folder-parent": {"docs/decisions/README.md": "# Decisions\n\nA page.\n\n## Files\n\n- [First](0001-first.md)\n"},
    "folder-depth": {"docs/a/b/c/README.md": "# Deep\n\nGo up to [b](../README.md).\n"},
    "file-name": {"docs/decisions/Bad_Name.md": "# Bad\n\nThe name is wrong.\n"},
    "file-type": {"docs/decisions/notes.txt": "text"},
    "decision-number": {"docs/decisions/0003-third.md": "# Third\n\nThe number skips one.\n"},
    "file-characters": page("abcdefghijklmnopqrstuvwxyz.\n\n" * 450),
    "file-words": page("One two.\n\n" * 401),
    "file-lines": page("Word.\n\n" * 61),
    "line-characters": page("a" * 121),
    "link-file": page("Read the [readme](readme.md)."),
    "link-heading": page("Read the [list](README.md#missing)."),
    "link-words": page("Read [here](README.md)."),
    "link-form": page("Read https://example.com."),
    "plan-folder": {"docs/plan/loose.md": "# Loose\n\nA step without a phase.\n"},
    "phase-sections": {PHASE: GOOD[PHASE].replace("## Done when", "## End")},
    "step-name": {"docs/plan/phase-0/04-four.md": GOOD[STEP]},
    "step-order": {PHASE: GOOD[PHASE].replace("1. [One](01-one.md)\n2. [Two](02-two.md)",
                                               "1. [Two](02-two.md)\n2. [One](01-one.md)")},
    "step-sections": {STEP: GOOD[STEP].replace("## Done when", "## End")},
    "step-tasks": {STEP: GOOD[STEP].replace("1. [ ] Add it.\n", "1. [ ] Add it.\n" * 6)},
    "heading-one": page("# Second title"),
    "heading-levels": page("### Skipped"),
    "heading-case": page("## Every Word Has Capitals"),
    "opening-sentence": {PAGE: "# First\n\n- A list\n"},
    "sentence-length": page("word " * 26 + "end."),
    "sentence-openers": page("The tool runs. The tool stops."),
    "word-choice": page("The tool leverages Python."),
    "dash": page("The tool runs \u2014 then stops."),
    "punctuation": page("The tool runs; then it stops."),
    "vague-this": page("This means the tool stops."),
    "trailing-ing": page("The tool runs, ensuring quality."),
    "bold-label": page("**Speed:** the tool runs."),
    "emoji": page("The tool runs \U0001F680."),
    "code-tabs": page("```python\nif x:\n    y()\n```"),
}


def rules_found(changes, offline=True):
    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder).resolve()
        for name, text in {**GOOD, **changes}.items():
            if text is not None:
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8")
        return {rule for _, _, rule, _ in check(root, offline)}


class CheckDocsTest(unittest.TestCase):
    def test_good_docs_pass(self):
        self.assertEqual(rules_found({}), set())

    def test_every_rule_fires(self):
        self.assertEqual(set(BAD) | {"link-web"}, ALL_RULES)
        for rule, changes in BAD.items():
            with self.subTest(rule):
                self.assertIn(rule, rules_found(changes))

    def test_links_count_as_displayed_words(self):
        target = "README.md#" + "a" * 200
        self.assertNotIn("line-characters", rules_found(page(f"Read the [list]({target}).")))
        self.assertIn("line-characters", rules_found(page(f"[{'a' * 121}](README.md)")))

    def test_web_links(self):
        class Handler(BaseHTTPRequestHandler):
            def do_GET(self):
                self.send_response({"/good": 200, "/robot-test": 202}.get(self.path, 404))
                self.end_headers()

            def log_message(self, *args):
                pass

        server = HTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        base = f"http://127.0.0.1:{server.server_port}"
        try:
            self.assertEqual(rules_found(page(f"Read the [good page]({base}/good)."), False), set())
            for bad in ("bad", "robot-test"):
                self.assertEqual(rules_found(page(f"Read the [bad page]({base}/{bad})."), False), {"link-web"})
        finally:
            server.shutdown()
            server.server_close()

    def test_rules_docs_match_the_scripts(self):
        documented = set()
        for path in (REPOSITORY / "docs" / "rules").glob("*.md"):
            documented |= set(re.findall(r"^- `([a-z-]+)` [A-Z]", path.read_text(encoding="utf-8"), re.M))
        self.assertEqual(documented, ALL_RULES | set(check_commit.RULES))


if __name__ == "__main__":
    unittest.main()
