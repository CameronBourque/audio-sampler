"""Read Markdown files into the pieces that the checks need."""

import re
from dataclasses import dataclass, field

LINK = re.compile(r"!?\[([^\]]*)\]\(([^)\s]+)\)")
CODE = re.compile(r"`[^`]*`")
LIST_ITEM = re.compile(r"^\s*(?:([-*+])|(\d+)\.)\s+(?:\[[ xX]\]\s+)?(.*)$")


def displayed(text):
    """Return text with each link replaced by the words a reader sees."""
    return LINK.sub(r"\1", text)


@dataclass
class Block:
    kind: str  # heading, paragraph, bullet, number, or cell
    line: int
    text: str
    level: int = 0


@dataclass
class Doc:
    path: object
    name: str
    lines: list
    blocks: list = field(default_factory=list)
    links: list = field(default_factory=list)  # (line, words, target)
    code_lines: set = field(default_factory=set)

    def headings(self):
        return [b for b in self.blocks if b.kind == "heading"]

    def section(self, title):
        """Return (first line, last line) of a level 2 section, or None."""
        start = None
        for block in self.headings():
            if start is not None and block.level <= 2:
                return start, block.line - 1
            if block.level == 2 and block.text == title:
                start = block.line
        return (start, len(self.lines)) if start is not None else None


def parse(path, name):
    doc = Doc(path, name, path.read_text(encoding="utf-8").splitlines())
    in_code = False
    current = None
    for number, line in enumerate(doc.lines, 1):
        if line.lstrip().startswith("```"):
            in_code = not in_code
            doc.code_lines.add(number)
            current = None
            continue
        if in_code:
            doc.code_lines.add(number)
            continue
        without_code = CODE.sub("", line)
        doc.links += [(number, m[1], m[2]) for m in LINK.finditer(without_code)]
        stripped = line.strip()
        heading = re.match(r"^(#{1,6})\s+(.*)$", line)
        item = LIST_ITEM.match(line)
        if not stripped:
            current = None
        elif heading:
            doc.blocks.append(Block("heading", number, heading[2].strip(), len(heading[1])))
            current = None
        elif stripped.startswith("|"):
            if not re.fullmatch(r"[|\s:-]+", stripped):
                cells = [c.strip() for c in stripped.strip("|").split("|")]
                doc.blocks += [Block("cell", number, c) for c in cells if c]
            current = None
        elif item:
            current = Block("bullet" if item[1] else "number", number, item[3])
            doc.blocks.append(current)
        elif current:
            current.text += " " + stripped
        else:
            current = Block("paragraph", number, stripped)
            doc.blocks.append(current)
    return doc


def load_docs(root):
    """Read README.md, AGENTS.md, and every Markdown file in docs/."""
    paths = [root / "README.md", root / "AGENTS.md", *sorted((root / "docs").rglob("*.md"))]
    return [parse(p, p.relative_to(root).as_posix()) for p in paths if p.exists()]
