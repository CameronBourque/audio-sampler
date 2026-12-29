"""Check the parts of the unslop and technical-writing skills that a script can judge."""

import re

from .markdown import CODE, displayed

RULES = ("heading-one", "heading-levels", "heading-case", "opening-sentence", "sentence-length",
         "sentence-openers", "word-choice", "dash", "punctuation", "vague-this", "trailing-ing",
         "bold-label", "emoji", "code-tabs")
MAX_SENTENCE_WORDS = 25
MAX_INSTRUCTION_WORDS = 20

# Names that keep their capital letter inside a heading.
NAMES = {"Cameron", "Git", "GitHub", "Python", "SpectraLayers", "Windows"}

BANNED = (
    # unslop: AI vocabulary, inflated verbs, filler, metaphor nouns, and chatbot phrases
    "additionally", "crucial", "delve", "enhance", "foster", "landscape", "pivotal", "showcase",
    "testament", "underscore", "vibrant", "serves as", "stands as", "boasts", "in order to",
    "it is important to note", "it's important to note", "experts believe", "utilize", "leverage",
    "substrate", "wedge", "vector", "nexus", "primitive", "harness", "surface", "scaffolding",
    "paradigm", "ratchet", "north star", "flywheel", "i hope this helps", "let me know if",
    "not just", "not only", "seamless", "robust",
    # technical-writing: words that judge effort, and Latin abbreviations
    "please", "simply", "easy", "easily", "quickly", "etc", "e.g.", "i.e.", "via", "vs",
)
BANNED_PATTERN = re.compile(
    r"(?<![\w-])(" + "|".join(re.escape(w) for w in BANNED) + r")(?:s|d|ed|ing)?(?![\w-])", re.I)
TRAILING_ING = re.compile(
    r", (?:thereby |thus )?(?:highlight|ensur|emphasiz|reflect|allow|enabl|mak|creat|provid|"
    r"demonstrat|contribut|improv|help|giv)ing\b", re.I)
VAGUE_THIS = re.compile(
    r"^(?:This|That|These|Those) (?:is|are|was|were|will|can|may|has|have|does|makes?|means?|matters?|"
    r"explains?|depends?|decides?|gives?|keeps?|lets?|allows?|happens?|works?|shows?|postpones?|took)\b")
EMOJI = re.compile("[\U0001F000-\U0001FAFF\u2600-\u27BF]")


def plain(text):
    """Return displayed text with code replaced by a neutral word and bold marks removed."""
    return displayed(CODE.sub("code", text)).replace("**", "")


def sentences(text):
    return [s for s in re.split(r"(?<=[.!?])[\"')]*\s+", text) if s.strip()]


def check(root, docs):
    problems = []
    for doc in docs:
        def report(line, rule, message):
            problems.append((doc.name, line, rule, message))
        check_headings(doc, report)
        for block in doc.blocks:
            check_block(block, report)
        for number in sorted(doc.code_lines):
            if doc.lines[number - 1].startswith(" "):
                report(number, "code-tabs", "indent code with tabs")
    return problems


def check_headings(doc, report):
    headings = doc.headings()
    if [h.level for h in headings].count(1) != 1 or doc.blocks[0] is not headings[0]:
        report(1, "heading-one", "start with one level 1 heading, and use no other")
    for before, after in zip(headings, headings[1:]):
        if after.level > before.level + 1:
            report(after.line, "heading-levels", "a heading level is skipped")
    for heading in headings:
        words = re.findall(r"[A-Za-z][\w'-]*", plain(heading.text))
        if words and not words[0][0].isupper() and not heading.text.startswith("`"):
            report(heading.line, "heading-case", "start with a capital letter")
        for word in words[1:]:
            if word[0].isupper() and not word.isupper() and word not in NAMES:
                report(heading.line, "heading-case", f"'{word}' needs no capital letter")
    if len(doc.blocks) < 2 or doc.blocks[1].kind != "paragraph":
        report(1, "opening-sentence", "put a sentence under the title")


def check_block(block, report):
    text = plain(block.text)
    found = sentences(text)
    limit = MAX_INSTRUCTION_WORDS if block.kind == "number" else MAX_SENTENCE_WORDS
    for sentence in found:
        size = len(sentence.split())
        if size > limit:
            report(block.line, "sentence-length", f"{size} words is over {limit}: {sentence[:50]}")
        if VAGUE_THIS.match(sentence):
            report(block.line, "vague-this", f"name the thing: {sentence[:50]}")
    openers = [tuple(s.lower().split()[:2]) for s in found]
    for before, after in zip(openers, openers[1:]):
        if len(after) == 2 and before == after:
            report(block.line, "sentence-openers", f"two sentences start with '{' '.join(after)}'")
    for match in BANNED_PATTERN.finditer(text):
        report(block.line, "word-choice", f"replace '{match[0]}'")
    if re.search(r"[\u2012-\u2015]|\s--?\s", text):
        report(block.line, "dash", "use a period or a comma")
    if re.search(r"[;\u2018\u2019\u201c\u201d]|\(s\)|[A-Za-z]/[A-Za-z]", text):
        report(block.line, "punctuation", "no semicolon, curly quote, '(s)', or slash between words")
    if TRAILING_ING.search(text):
        report(block.line, "trailing-ing", "make the last clause its own sentence")
    if re.search(r"\*\*[^*]+:\*\*|\*\*[^*]+\*\*:", block.text):
        report(block.line, "bold-label", "do not use a bold label with a colon")
    if EMOJI.search(text):
        report(block.line, "emoji", "remove the emoji")
