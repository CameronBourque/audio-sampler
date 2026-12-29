"""Check README.md, AGENTS.md, and docs/ against the rules in docs/rules.

Usage: python scripts/check_docs.py [--offline]

--offline skips the web link check. Exit code 1 means a rule failed.
"""

import argparse
import sys
from pathlib import Path

from doc_rules import limits, links, plan, prose, structure
from doc_rules.markdown import load_docs


def check(root, offline=False):
    """Return a sorted list of (path, line, rule, message)."""
    docs = load_docs(root)
    problems = []
    for module in (structure, limits, links, plan, prose):
        problems += module.check(root, docs)
    if not offline:
        problems += links.check_web(docs)
    return sorted(problems)


def main():
    parser = argparse.ArgumentParser(description="Check the docs against docs/rules.")
    parser.add_argument("--offline", action="store_true", help="skip the web link check")
    args = parser.parse_args()
    root = Path(__file__).resolve().parent.parent
    problems = check(root, args.offline)
    for path, line, rule, message in problems:
        print(f"{path}:{line}: {rule}: {message}")
    skipped = " Web links were not checked." if args.offline else ""
    print(f"{len(load_docs(root))} files, {len(problems)} problems.{skipped}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
