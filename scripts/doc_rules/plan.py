"""Check the phase folders and step files in docs/plan."""

import re

RULES = ("plan-folder", "phase-sections", "step-name", "step-order", "step-sections", "step-tasks")
MAX_TASKS = 5


def check(root, docs):
    problems = []
    top = root / "docs" / "plan"
    by_path = {doc.path: doc for doc in docs}
    if not top.is_dir():
        return problems
    for path in sorted(top.iterdir()):
        name = path.relative_to(root).as_posix()
        if path.is_file():
            if path.name != "README.md":
                problems.append((name, 1, "plan-folder", "put each step in its phase folder"))
            continue
        steps = sorted(p.name for p in path.glob("*.md") if p.name != "README.md")
        for i, step in enumerate(steps, 1):
            doc = by_path[path / step]
            if not step.startswith(f"{i:02}-"):
                problems.append((doc.name, 1, "step-name", f"expected the number {i:02}"))
            problems += check_step(doc)
        readme = by_path.get(path / "README.md")
        if readme:
            problems += check_phase(readme, steps)
    return problems


def check_phase(readme, steps):
    problems = [(readme.name, 1, "phase-sections", f"no '{title}' section")
                for title in ("Steps", "Done when") if not readme.section(title)]
    span = readme.section("Steps")
    if span:
        order = [t for line, _, t in readme.links if span[0] <= line <= span[1]]
        if [t for t in order if t in steps] != steps:
            problems.append((readme.name, span[0], "step-order", "list every step once, in number order"))
    return problems


def check_step(doc):
    problems = [(doc.name, 1, "step-sections", f"no '{title}' section")
                for title in ("Tasks", "Done when") if not doc.section(title)]
    span = doc.section("Tasks")
    if span:
        lines = doc.lines[span[0]:span[1]]
        tasks = [line for line in lines if re.match(r"^\d+\. \[[ x]\] ", line)]
        loose = [line for line in lines if re.match(r"^\s*([-*+]|\d+\.) ", line) and line not in tasks]
        if not 1 <= len(tasks) <= MAX_TASKS or loose:
            problems.append((doc.name, span[0], "step-tasks",
                             f"write 1 to {MAX_TASKS} tasks as '1. [ ] Task'"))
    return problems
