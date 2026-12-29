"""Check that every link opens and says where it goes."""

import os
import re
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from .markdown import CODE, LINK, displayed, parse

RULES = ("link-file", "link-heading", "link-web", "link-words", "link-form")
VAGUE = {"", "here", "click here", "link", "this", "this link", "this page", "read more", "more"}
AGENT = "Mozilla/5.0 (compatible; docs-link-check)"


def is_web(target):
    return target.startswith(("http://", "https://"))


def slug(heading):
    """Return the anchor that GitHub gives a heading."""
    text = re.sub(r"[^\w\- ]", "", displayed(heading).replace("`", "").lower())
    return text.replace(" ", "-")


def exists_exactly(root, path):
    """Compare names with case, because GitHub does and Windows does not."""
    current = root
    for part in path.relative_to(root).parts:
        if not current.is_dir() or part not in {p.name for p in current.iterdir()}:
            return False
        current = current / part
    return True


def check(root, docs):
    problems = []
    for doc in docs:
        for line, words, target in doc.links:
            if words.strip().lower() in VAGUE or words.startswith("http"):
                problems.append((doc.name, line, "link-words", f"'{words}' does not say where it goes"))
            if not is_web(target):
                problems += check_local(root, doc, line, target)
        for number, line in enumerate(doc.lines, 1):
            rest = LINK.sub("", CODE.sub("", line))
            if number not in doc.code_lines and re.search(r"https?://|\]\[|\]\(|^\s*\[[^\]]+\]:|<a\s", rest):
                problems.append((doc.name, number, "link-form", "write links as [words](target)"))
    return problems


def check_local(root, doc, line, target):
    file_part, _, anchor = target.partition("#")
    # normpath keeps the case of the link. On Windows, resolve() would correct it.
    path = Path(os.path.normpath(doc.path.parent / file_part)) if file_part else doc.path
    if root not in path.parents or not exists_exactly(root, path):
        return [(doc.name, line, "link-file", f"{target} does not exist in this repository")]
    if anchor:
        found = path.suffix == ".md" and anchor in {slug(h.text) for h in parse(path, "").headings()}
        if not found:
            return [(doc.name, line, "link-heading", f"{target} names no heading")]
    return []


def web_error(url):
    """Return None when the page opens, or the reason it does not."""
    request = urllib.request.Request(url.partition("#")[0], headers={"User-Agent": AGENT})
    reason = None
    for attempt in range(2):
        try:
            with urllib.request.urlopen(request, timeout=15) as response:
                # Some sites answer 202 with a robot test instead of the page.
                if response.status == 200:
                    return None
                return f"HTTP {response.status}"
        except urllib.error.HTTPError as error:
            reason = f"HTTP {error.code}"
            if error.code != 429 and error.code < 500:
                break
        except OSError as error:
            reason = str(error)
        time.sleep(attempt)
    return reason


def check_web(docs):
    uses = [(doc.name, line, target) for doc in docs for line, _, target in doc.links if is_web(target)]
    urls = sorted({target for _, _, target in uses})
    with ThreadPoolExecutor(8) as pool:
        errors = dict(zip(urls, pool.map(web_error, urls)))
    return [(name, line, "link-web", f"{url} failed: {errors[url]}")
            for name, line, url in uses if errors[url]]
