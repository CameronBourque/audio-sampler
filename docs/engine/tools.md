# Tools

We propose a Python engine with a browser-style interface, both on the same PC. The audio models and math libraries are
in Python. A web canvas suits a zoomable picture with points that a person drags.

| Part | Proposed tool | Notes |
| --- | --- | --- |
| AI split | [audio-separator](https://github.com/nomadkaraoke/python-audio-separator) running BS-Roformer-SW | The package has an MIT license. The model file is about 700 MB. |
| Drum split | MDX23C DrumSep, through audio-separator | Gives kick, snare, toms, hi-hat, ride, and crash. |
| Signal math | NumPy and SciPy | Covers spectrograms, tracing, sharing, and fade-outs. |
| Tempo and bars | librosa | The person can correct the bar lines. |
| Interface | TypeScript with a canvas or WebGL picture | Talks to the engine through a small local FastAPI server. |
| Playback | Web Audio | Needs solo, mute, looping, and instant before and after. |
| Installer | Tauri or Electron | Choose in phase 6. |

## Development PC

Checked on 2026-12-29:

| Item | Value |
| --- | --- |
| Graphics card | NVIDIA GeForce RTX 2060 SUPER, 8 GB |
| Processor | Intel Core i7-9700K, 8 cores |
| Memory | 16 GB |
| Python | 3.13 is the default |
| Node.js | 26.12.0 |

audio-separator supports NVIDIA cards directly. Nobody has checked yet that it installs on Python 3.13, or that the
model fits in 8 GB. Check both at the start of phase 0.

## Speed

The AI split took about 4.4 times the length of the audio on a 4-core cloud computer with no graphics card. A 3-minute
song would take about 13 minutes at that rate. Speed on the RTX 2060 SUPER is not measured.

On AMD and Intel graphics cards, this type of model runs on the processor by default.

## Model license

The license of BS-Roformer-SW is unresolved. [One converted copy](https://huggingface.co/studio409/BSRoformer-SW-6Stem-GGUF) is labelled MIT, but it is
an unofficial conversion. Nobody has confirmed the original author's terms.

The open question matters little for personal use. Settle it before you share or sell the tool.
The fallback is a [four-part model](https://huggingface.co/silverdaw/bs-roformer-rhythm-onnx)
with a clearer MIT history, but it has no guitar or piano part.
