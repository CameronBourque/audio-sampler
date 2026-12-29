"""Check the size of files and lines. A link counts as the words it displays."""

from .markdown import displayed

RULES = ("file-characters", "file-words", "file-lines", "line-characters")
MAX_FILE_CHARACTERS = 12_000
MAX_FILE_WORDS = 800
MAX_FILE_LINES = 120
MAX_LINE_CHARACTERS = 120


def check(root, docs):
    problems = []
    for doc in docs:
        text = displayed("\n".join(doc.lines))
        for rule, size, limit in (
            ("file-characters", len(text), MAX_FILE_CHARACTERS),
            ("file-words", len(text.split()), MAX_FILE_WORDS),
            ("file-lines", len(doc.lines), MAX_FILE_LINES),
        ):
            if size > limit:
                problems.append((doc.name, 1, rule, f"{size} is over the limit of {limit}"))
        for number, line in enumerate(doc.lines, 1):
            size = len(displayed(line))
            if size > MAX_LINE_CHARACTERS:
                problems.append((doc.name, number, "line-characters",
                                 f"{size} is over the limit of {MAX_LINE_CHARACTERS}"))
    return problems
