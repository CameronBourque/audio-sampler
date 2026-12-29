"""Prove that every commit rule fires.

Usage: python -m unittest discover scripts
"""

import subprocess
import tempfile
import unittest

from check_commit import RULES, check, read_range

GOOD = (
    "feat: split a song into layers",
    "fix(worker): stop when the person cancels\n\nThe worker kept running.\n",
    "feat(core)!: rename the add-points command",
    "docs: explain layer IDs\n# Git adds comment lines like this one.\n",
    "Merge pull request #1 from a/branch",
    "Revert \"feat: split a song\"",
    "chore(main): release 0.1.0",
)
BAD = {
    "commit-type": ("Add a feature", "feature: add it", "feat:add it", "feat(Core): add it", "feat: ", ""),
    "commit-length": ("feat: " + "a" * 67,),
    "commit-ending": ("feat: add it.",),
    "commit-body": ("feat: add it\nThe body starts too soon.",),
}


class CheckCommitTest(unittest.TestCase):
    def test_good_messages_pass(self):
        for message in GOOD:
            with self.subTest(message):
                self.assertEqual(check(message), [])

    def test_every_rule_fires(self):
        self.assertEqual(set(BAD), set(RULES))
        for rule, messages in BAD.items():
            for message in messages:
                with self.subTest(rule=rule, message=message):
                    self.assertIn(rule, [found for found, _ in check(message)])

    def test_a_range_returns_every_message(self):
        messages = ["feat: add one\n\nThe body has\n\ntwo parts.", "Not standard"]
        with tempfile.TemporaryDirectory() as folder:
            def git(*args):
                subprocess.run(["git", "-c", "user.name=Test", "-c", "user.email=test@example.com",
                                "-c", "commit.gpgsign=false", *args],
                               cwd=folder, check=True, stdout=subprocess.PIPE)
            git("init", "-q")
            for message in ["chore: start", *messages]:
                git("commit", "-q", "--allow-empty", "-m", message)
            found = [message.strip() for _, message in read_range("HEAD~2..HEAD", folder)]
        self.assertEqual(found, messages)


if __name__ == "__main__":
    unittest.main()
