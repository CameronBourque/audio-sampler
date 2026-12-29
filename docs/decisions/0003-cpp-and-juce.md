# 0003: C++ and JUCE

On 2026-12-29 we chose C++ with JUCE for the core, the app, and the plugin. Python stays for the phase 0 experiments.

Cameron asked for a plugin that runs on any system, with fast interactions.

## Options

- **C++ with JUCE.** Chosen. One project can build an app and a plugin for Windows, macOS, and Linux, and JUCE supports
  ARA.
- **Python engine with a web interface.** Rejected. It was the original proposal. Plugins load inside the host, and a
  bundled Python engine fits poorly there. It also makes a larger install and a slower start.
- **Rust engine with a web interface.** Rejected. It suits an app, but [NIH-plug](https://github.com/robbert-vdh/nih-plug) exports only VST3 and CLAP and is in
  maintenance mode. We found no Audio Unit or ARA support in it or its successor.
- **Browser page.** Rejected. It cannot be a plugin, and it has the tightest memory and speed limits.

Short corrections were fast in Python too, so [speed](../architecture/speed.md) did not decide this alone.

## Costs we accept

- The sound processing takes longer to write in C++ than in Python.
- The AI model must run without Python. A [six-part ONNX version](https://huggingface.co/elicwhite/bs-roformer-sw-6stem-onnx) exists, but nobody has compared its sound with the
  version we tested.
- We have found no version of the drum model that runs without Python.

## When to change it

Review this decision if the test plugin in phase 0 fails in several hosts. A poor ONNX result changes the model or its
settings, not the language.
