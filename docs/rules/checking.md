# Check the docs

Run both commands from the repository root before you commit a change to the docs. They need Python 3.7 or later and no
packages.

1. Check the docs:

```powershell
python scripts/check_docs.py
```

2. If you changed a rule or a script, run the tests:

```powershell
python -m unittest discover scripts
```

The first command prints one line for each problem, with the file, the line, and the rule name. Search this folder for
the rule name to find what it asks for.

## On GitHub

The [docs workflow](../../.github/workflows/docs.yml) runs both commands on each pull request and on `main`. It skips itself while the repository is
private, and it starts to run when the repository is public. Until then, only a local run finds a problem. [AGENTS.md](../../AGENTS.md)
tells agents to do that run after every change.

## Work without a network

Add `--offline` to skip web pages. The script then says that it did not check them. Run it again with a network before
you commit.

## Change a rule

1. Change the rule in this folder.
2. Change the check in [the doc_rules package](../../scripts/doc_rules/__init__.py).
3. Add an example that breaks the rule to [test_check_docs.py](../../scripts/test_check_docs.py).
4. Run both commands.

## What the scripts cannot prove

A script finds banned words and long sentences. It cannot tell whether a sentence is true, clear, or useful. Read [facts](facts.md)
and the review list in [wording](wording.md) for the rest.

A web page can also disappear after a check passes. Run the script again before you rely on an old result.
