# Plan

The work runs in ten phases plus one prototype round. Do not start one until the one before it passes its check. Go up
to [docs](../README.md).

Each phase is a folder. Each step is a file in that folder, and each task in a step is one commit.

## Folders

1. [Phase 0: cleanup test](phase-0-cleanup-test/README.md) proves that stray sounds can be removed.
2. [Prototype round](prototype-round/README.md) chooses the interface with throwaway pages.
3. [Phase 1: engine](phase-1-engine/README.md) builds the core, the worker, and the command-line tool.
4. [Phase 2: viewer](phase-2-viewer/README.md) builds the app window that shows and plays the layers.
5. [Phase 3: points and corrections](phase-3-corrections/README.md) lets a person fix a miss.
6. [Phase 4: remix and samples](phase-4-remix-and-samples/README.md) puts the clean layers to use.
7. [Phase 5: teach and repeat](phase-5-teach-and-repeat/README.md) reduces hand work.
8. [Phase 6: release the app](phase-6-app-release/README.md) makes installers for other people.
9. [Phase 7: plugin](phase-7-plugin/README.md) puts the interface inside other music programs.
10. [Phase 8: host integration](phase-8-host-integration/README.md) adds ARA and live outputs.
11. [Phase 9: split the synths](phase-9-synths/README.md) is research on the "other" layer.

## Order

Phases 0 to 3 make a usable app for Cameron. Phase 4 covers the remaining capabilities. Later steps are more likely to
change, so review them when each phase ends.

The prototype round may overlap phase 1. The app comes before the plugin for the reasons in [decision 0004](../decisions/0004-app-first-then-plugin.md).
