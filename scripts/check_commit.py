"""Check commit messages against docs/rules/commits.md.

Usage:
  python scripts/check_commit.py MESSAGE_FILE           one message, for the commit-msg hook
  python scripts/check_commit.py --range MAIN..BRANCH   every commit in a Git range
  python scripts/check_commit.py --title TEXT           a pull request title

Exit code 1 means a rule failed.
"""

import argparse
import re
import subprocess
import sys
from pathlib import Path

RULES = ("commit-type", "commit-length", "commit-ending", "commit-body")
TYPES = ("feat", "fix", "perf", "refactor", "docs", "test", "build", "ci", "chore", "revert")
MAX_TITLE = 72
TITLE = re.compile(rf"(?:{'|'.join(TYPES)})(?:\([a-z0-9]+(?:-[a-z0-9]+)*\))?!?: \S.*")
# Git writes these titles itself.
GIT_TITLES = ("Merge ", "Revert \"", "fixup! ", "squash! ", "amend! ")
SCISSORS = "# ------------------------ >8 ------------------------"


def check(message):
    """Return a list of (rule, explanation)."""
    message = message.split(SCISSORS)[0]
    lines = [line.rstrip() for line in message.splitlines() if not line.startswith("#")]
    while lines and not lines[0]:
        lines.pop(0)
    title = lines[0] if lines else ""
    if title.startswith(GIT_TITLES):
        return []
    problems = []
    if not TITLE.fullmatch(title):
        problems.append(("commit-type", f"write 'type: summary' or 'type(scope): summary', with a type from: {', '.join(TYPES)}"))
    if len(title) > MAX_TITLE:
        problems.append(("commit-length", f"the title has {len(title)} characters, and the limit is {MAX_TITLE}"))
    if title.endswith("."):
        problems.append(("commit-ending", "remove the period at the end of the title"))
    if len(lines) > 1 and lines[1]:
        problems.append(("commit-body", "leave an empty line under the title"))
    return problems


def read_range(commits, folder=None):
    """Return a list of (short commit ID, message) for a Git range."""
    # %x00 separates the commits, because a message can hold any other character.
    log = subprocess.run(["git", "log", "--reverse", "--format=%h%n%B%x00", commits, "--"],
                         cwd=folder, check=True, stdout=subprocess.PIPE).stdout.decode("utf-8")
    entries = [entry.lstrip("\n") for entry in log.split("\0")]
    return [tuple(entry.split("\n", 1)) for entry in entries if entry]


def main():
    parser = argparse.ArgumentParser(description="Check commit messages against docs/rules/commits.md.")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("file", nargs="?", help="a file that holds one message")
    source.add_argument("--range", help="a Git range, such as origin/main..HEAD")
    source.add_argument("--title", help="a pull request title")
    args = parser.parse_args()
    if args.range:
        messages = read_range(args.range)
    elif args.title is not None:
        messages = [("title", args.title)]
    else:
        messages = [("message", Path(args.file).read_text(encoding="utf-8"))]
    failed = 0
    for name, message in messages:
        problems = check(message)
        failed += bool(problems)
        for rule, explanation in problems:
            print(f"{name}: {rule}: {explanation}", file=sys.stderr)
    if args.range:
        print(f"{len(messages)} commits, {failed} with problems.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
