# Phase 0: cleanup test

Remove the stray sounds from the fade.wav guitar without hurting the guitar. This phase also tests the two parts of the
architecture that could fail.

Go up to the [plan](../README.md).

You need fade.wav, which is not in this repository. The three cleanup approaches are in [note edges](../../engine/note-edges.md).

## Steps

1. [Set up the split](01-set-up-the-split.md)
2. [Compare the ONNX model](02-compare-the-onnx-model.md)
3. [Prepare the test clip](03-prepare-the-test-clip.md)
4. [Try the expected fade-out](04-try-the-expected-fade-out.md)
5. [Try a share limit](05-try-a-share-limit.md)
6. [Try the echo pattern](06-try-the-echo-pattern.md)
7. [Compare by ear](07-compare-by-ear.md)
8. [Open a test plugin](08-open-a-test-plugin.md)

## Done when

- Cameron hears no stray sounds from 0:40 to 0:42.
- The guitar sounds unchanged elsewhere.
- The layers add up to the song.
- A decision record names the AI model.
- The test plugin has been opened in at least two hosts.

## Stop if

Stop if all three approaches damage the guitar's echo. The correction tools depend on this cleanup.
