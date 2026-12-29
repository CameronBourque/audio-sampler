# 0008: Commits and releases

On 2026-12-29 we chose Conventional Commits for messages. We chose [release-please](https://github.com/googleapis/release-please) for releases, starting in phase 6.

Release-please reads the commit types on `main` and keeps one release pull request up to date. That pull request holds
the next version number and the release notes. A merge of it creates the tag and the GitHub release.

## Options

- **Release-please.** Chosen. A person decides when to release, by merging the pull request. It supports a plain version
  file, so C++ projects work.
- **Semantic-release.** Rejected. It releases as soon as a fitting commit reaches `main`, with no pull request to review
  first.
- **Tags and notes by hand.** Rejected. It needs no setup, but someone has to choose each version number and write the
  notes.

## How we use it

- Merge pull requests with a rebase merge, because each task is one commit. In a test on 2026-12-29, release-please lost
  the commits of a squash merge. It also listed the pull request title of a merge commit as an extra change.
- Versions start at 0.1.0. Before 1.0.0, a breaking change raises the minor number.
- Release-please does not build installers. The same workflow builds them after it creates a release.

## Costs we accept

- A wrong commit type gives a wrong version or a missing release note.
- The workflow signs in as a GitHub App. Cameron has to install the app on this repository, and add its client ID and
  private key. In return, the other workflows also run on release pull requests.

## When to change it

Review this decision if the release notes need so much editing that writing them by hand is faster.
