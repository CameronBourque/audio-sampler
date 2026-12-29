# Instructions for agents

Read [the docs README](docs/README.md) before you start. It links to the plan, the architecture, the decisions, and the rules.

## Before you change something

- Find the step you are working on in [the plan](docs/plan/README.md). Each task is one commit.
- Check [the decisions](docs/decisions/README.md) before you propose a different design.
- Ask the user about anything in [open questions](docs/decisions/open-questions.md). Do not settle it yourself.
- Follow [the docs rules](docs/rules/README.md) when you change a doc.

## After every change

Run both commands from the repository root, and fix every problem they report:

```shell
python scripts/check_docs.py
python -m unittest discover scripts
```

Tell the user if you could not run them, or if a check still fails.

## When you commit

Follow [the commit rules](docs/rules/commits.md). Run this command once in each clone to check every message:

```shell
git config core.hooksPath .githooks
```

Do not skip the hook.
Give each pull request a title in the same format.

When a task is done, check its box in the step file in the same commit.

## Keep out of Git

Do not commit songs, other audio files, or AI model files.
