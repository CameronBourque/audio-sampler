# Risks and limits

Each risk below has a plan. Loss of real echo can end the project, so phase 0 tests it first.

## Cleanup removes real echo

The guitar would sound cut off. [Phase 0](../plan/phase-0-cleanup-test/README.md) tests three approaches, and the fade-out length stays adjustable.

## Two sounds always play together

Two synths on the same notes at the same times may never separate cleanly. Offer them as one layer.

## Distortion, chords, and heavy effects

Pitch is hard to trace in these sounds, so points snap to the wrong line. Rely on the AI split, and use points only on
clear notes.

## Too much hand work

Drawing every note of a song takes far too long. Use points for fixes, and copy a fix to repeated bars.

## Classical and acoustic groups

[One study of ensemble recordings](https://arxiv.org/html/2505.17823v1) scored under 1 dB on real recordings of small ensembles. Leave these groups out of the
first version.

## Slow split on the processor

A 3-minute song would take about 13 minutes. Use the graphics card, run the split once per song, and save the result.
[Tools](../engine/tools.md) has the speed measurements.

## The ONNX model sounds worse

The released tool needs a model that runs without Python. That version works in shorter pieces, which may lower the
quality. Phase 0 compares it with the version we tested.

## Hosts behave differently

A plugin can work in one host and fail in another. Phase 0 opens a tiny test plugin in several hosts, and the app works
without any host. See [hosts](../architecture/hosts.md).

## Unclear model license

The license could block sharing. Settle it in [phase 6](../plan/phase-6-app-release/README.md), before anyone else receives the tool.
