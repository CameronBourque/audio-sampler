# Tools

The released programs use C++ and JUCE. See [decision 0003](../decisions/0003-cpp-and-juce.md). Phase 0 uses Python, because its experiments are thrown away.

## Released programs

| Part | Tool | Notes |
| --- | --- | --- |
| App, plugin, and interface | JUCE | AGPLv3 for open source projects |
| Build | CMake | Builds the core, the programs, the plugin, and the tests on every system |
| AI split | [ONNX Runtime](https://onnxruntime.ai/docs/execution-providers/) | Can use different graphics cards on each system |
| Signal math | C++ with a Fourier transform library | Choose the library in phase 1. |
| Drum split | Not settled | See [open questions](../decisions/open-questions.md). |

## Phase 0 experiments

| Part | Tool | Notes |
| --- | --- | --- |
| AI split | [audio-separator](https://github.com/nomadkaraoke/python-audio-separator) with BS-Roformer-SW | MIT package, model file of about 700 MB |
| Drum split | MDX23C DrumSep, through audio-separator | Kick, snare, toms, hi-hat, ride, and crash |
| Signal math | NumPy and SciPy | Spectrograms, sharing, and fade-outs |

## The ONNX model

The [six-part ONNX model](https://huggingface.co/elicwhite/bs-roformer-sw-6stem-onnx) has the same parts as the version we tested. Its page gives these facts:

- The smaller file is 336 MB, and the full file is 669 MB.
- It works on 4-second pieces. Shorter pieces are faster but lower the quality.
- The program around it computes the spectrogram and turns the result back into sound.

## Development PC

Checked on 2026-12-29:

| Item | Value |
| --- | --- |
| Graphics card | NVIDIA GeForce RTX 2060 SUPER, 8 GB |
| Processor | Intel Core i7-9700K, 8 cores |
| Memory | 16 GB |
| Python | `python` runs 3.8, and `py -3.13` runs 3.13 |

Nobody has checked yet that audio-separator installs, or that the model fits in 8 GB. Phase 0 checks both.

## Split speed

The AI split took about 4.4 times the length of the audio on a 4-core cloud computer with no graphics card. A 3-minute
song would take about 13 minutes at that rate. Speed on the RTX 2060 SUPER is not measured.

## Model license

The rights to BS-Roformer-SW are unresolved. The ONNX page labels its files MIT, but it says that the weights were first
shared without a stated license.

Settle the rights before you share the tool. The fallback is a [four-part model](https://huggingface.co/silverdaw/bs-roformer-rhythm-onnx) with a clearer MIT history, but it has no
guitar or piano part.
