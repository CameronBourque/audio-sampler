"""Check folders, file names, and the README.md lists."""

import re

RULES = ("folder-readme", "folder-list", "folder-parent", "folder-depth",
         "file-name", "file-type", "decision-number")
MAX_DEPTH = 2
LIST_SECTIONS = ("Folders", "Files", "Steps")


def check(root, docs):
    problems = []
    top = root / "docs"
    by_path = {doc.path: doc for doc in docs}
    folders = [top, *sorted(p for p in top.rglob("*") if p.is_dir())]
    for folder in folders:
        name = folder.relative_to(root).as_posix()
        if len(folder.relative_to(top).parts) > MAX_DEPTH:
            problems.append((name, 1, "folder-depth", f"more than {MAX_DEPTH} folders below docs"))
        readme = by_path.get(folder / "README.md")
        if readme is None:
            problems.append((name, 1, "folder-readme", "the folder has no README.md"))
            continue
        problems += check_list(folder, readme)
        if folder != top and not any(target == "../README.md" for _, _, target in readme.links):
            problems.append((readme.name, 1, "folder-parent", "no link to ../README.md"))
    for path in sorted(top.rglob("*")):
        name = path.relative_to(root).as_posix()
        if path.is_file() and path.suffix != ".md":
            problems.append((name, 1, "file-type", "docs holds only Markdown files"))
        elif path.name != "README.md" and not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*(\.md)?", path.name):
            problems.append((name, 1, "file-name", "use lowercase words joined by hyphens"))
    return problems + check_decisions(root, by_path)


def check_list(folder, readme):
    """The Folders, Files, and Steps sections must match the folder exactly."""
    expected = {p.name + ("/README.md" if p.is_dir() else "")
                for p in folder.iterdir() if p.name != "README.md"}
    spans = [s for s in map(readme.section, LIST_SECTIONS) if s]
    listed = {}
    for line, _, target in readme.links:
        if any(first <= line <= last for first, last in spans):
            listed.setdefault(target, line)
    problems = [(readme.name, 1, "folder-list", f"{item} is not listed")
                for item in sorted(expected - listed.keys())]
    problems += [(readme.name, listed[item], "folder-list", f"{item} is not at this level")
                 for item in sorted(listed.keys() - expected)]
    return problems


def check_decisions(root, by_path):
    folder = root / "docs" / "decisions"
    names = sorted(p.name for p in by_path if p.parent == folder and p.name[0].isdigit())
    return [(f"docs/decisions/{name}", 1, "decision-number", f"expected the number {i:04}")
            for i, name in enumerate(names, 1) if not name.startswith(f"{i:04}-")]
