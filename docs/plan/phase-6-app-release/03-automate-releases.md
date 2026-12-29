# Automate releases

Make a release by merging one pull request. The reasons are in [decision 0008](../../decisions/0008-commits-and-releases.md).

This step belongs to [phase 6: release the app](README.md).

## Tasks

1. [ ] Keep the version in `version.txt`, and read it from CMake.
2. [ ] Add the release-please workflow, signed in as the release GitHub App, starting at version 0.1.0.
3. [ ] Build the three packages in that workflow after it creates a release.
4. [ ] Attach the packages and their checksums to the release.

## Done when

A merged release pull request creates a GitHub release with three packages. Each installed app shows that version.
