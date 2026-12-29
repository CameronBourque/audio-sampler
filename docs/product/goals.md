# Goals and scope

The layer splitter takes a finished song and separates it into layers that are clean enough to remix. A free AI model
makes the first split. A person then fixes mistakes on a picture of the sound.

The tool is an app first and a plugin later. It is free and open source, for Windows, macOS, and Linux.

## Goals

- Split a song without any setup by the person beyond choosing the file.
- Make a small mistake quick to find and quick to fix. Listening and fixing small spots is most of the work.
- Keep every edit reversible. The [add-up rule](../engine/layer-math.md) makes this possible.
- Make every interaction fast. See the [speed targets](../architecture/speed.md).
- Run on many kinds of computer, with or without a separate graphics card.
- Keep all audio on the computer.

## Capabilities

1. Split a song into layers.
2. Fix the mistakes.
3. Remix the layers by volume and mute.
4. Cut samples, such as a note, a hit, or a loop.
5. Export layers, samples, and mixes.

## What we leave out

- We do not train an AI model. The existing model runs on a normal computer, and the correction tools are signal math.
- We do not change notes. The person drags a selection to another tool for that. See [decision 0006](../decisions/0006-capabilities.md).
- We do not recover the exact studio recordings. Mixing and MP3 compression discard information.
- The first version does not target classical or acoustic groups. See [risks](risks.md).
- Drawing a whole layer by hand is a backup, not the main workflow.

## Why hand correction matters

The AI model gave the best scores in our [first tests](../quality/first-test-results.md), but two gaps remain:

- The model leaves stray sounds. The known case is the fade.wav guitar at 0:40 to 0:42.
- The model has a fixed list of parts. Every synth in STRATOSPHERE landed in "other".

## The similar product

SpectraLayers Pro 12 costs $349.99, according to the original build plan. It has AI unmixing, harmonic selection, and
layer transfer. Its [help index](https://download.steinberg.net/downloads_software/SpectraLayers_12/help/Pro/index.html) lists no tool for dragging points along a pitch curve. We build our own tool anyway. See
the [decision](../decisions/0002-build-our-own.md).
