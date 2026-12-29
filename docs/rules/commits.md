# Commits

Commit messages follow [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/). The type of each commit decides the next version number and the release
notes. See [decision 0008](../decisions/0008-commits-and-releases.md).

## Turn on the check

Run this command once in each clone. Git then checks every new message:

```shell
git config core.hooksPath .githooks
```

## Check a whole branch

This command checks every commit that is not on `main` yet:

```shell
python scripts/check_commit.py --range origin/main..HEAD
```

The [commits workflow](../../.github/workflows/commits.yml) runs the same check on each pull request, and it checks the pull request title too.

## Checked by the script

- `commit-type` Write the title as `type: summary` or `type(scope): summary`, with a type from the table below.
- `commit-length` Use at most 72 characters in the title.
- `commit-ending` Do not end the title with a period.
- `commit-body` Leave an empty line between the title and the body.

## Types

| Type | Use it for | Next version |
| --- | --- | --- |
| `feat` | Something new that a person can use | Minor |
| `fix` | A repair of something that a person can use | Patch |
| `perf` | The same result, but faster | None alone |
| `refactor` | A code change with the same behavior | None alone |
| `docs` | Docs only | None alone |
| `test` | Tests only | None alone |
| `build` | CMake, libraries, or packages | None alone |
| `ci` | GitHub Actions workflows | None alone |
| `chore` | Other upkeep | None alone |
| `revert` | A commit that undoes another one | None alone |

The scope names the part that changed, such as `core`, `app`, `plugin`, `cli`, or `worker`. Leave it out when no single
part fits.

## Breaking changes

Put `!` before the colon when old files or scripts stop working, such as `feat(core)!: rename the add-points command`.
Say in the body what a person has to change. Command names and the project file format both count.

## Merge a pull request

Use **Rebase and merge**. It puts each commit on `main` once, so each `feat` and `fix` reaches the release notes once.

- A squash merge keeps only the pull request title. The other changes are missing from the release notes.
- A merge commit repeats the pull request title as an extra entry.

If a commit repairs another commit in the same pull request, fold it into that commit. A `fix` is only for a problem
that was already on `main`.

## Checked by a person

- Write the summary as an instruction, such as "add a cancel button".
- Say in the body why the change was needed, if the title does not make it clear.
- Make one change in each commit. If two types fit, split the commit.
