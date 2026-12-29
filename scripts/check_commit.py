"""Check one commit message against docs/rules/commits.md.

Usage: python scripts/check_commit.py MESSAGE_FILE

The commit-msg hook in .githooks runs this script. Exit code 1 means a rule failed.
"""

import re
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


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    problems = check(Path(sys.argv[1]).read_text(encoding="utf-8"))
    for rule, explanation in problems:
        print(f"{rule}: {explanation}", file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
