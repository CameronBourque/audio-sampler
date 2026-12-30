# Overview

One C++ core does the work. The app, the plugin, and the command-line tool are thin programs around it. The reasons are
in [decision 0003](../decisions/0003-cpp-and-juce.md) and [decision 0004](../decisions/0004-app-first-then-plugin.md).

## Parts

- **Core.** A C++ library for tracing, sharing, corrections, pictures, and project files. It has no window and knows
  nothing about the host.
- **Interface.** JUCE screens that the app and the plugin share. The graphics card draws the picture.
- **App.** The interface in its own window, for Windows, macOS, and Linux.
- **Plugin.** The interface inside a host. See [hosts](hosts.md).
- **Command-line tool.** Runs any [command](commands.md) on a project, without a window.
- **Worker.** A separate program that runs the AI models with ONNX Runtime.

## Rules between the parts

- Only the core changes a project. Every change goes through a command.
- The core never waits for the worker. It shows progress and stays usable.
- The audio thread never reads files, waits, allocates memory, or runs a command.
- If the worker crashes, the app or host keeps running, and the person can start the split again.

## Why the worker is separate

A plugin shares its process with the host. A crash in a model or a graphics driver would close the person's music
project. A separate program also returns its memory when the split ends.

## Models are files

The app finds each model through a small description file. That file names the parts, the sample rate, and the piece
length. A faster model can then replace the current one without a change to the core, if it takes the same kind of
input.

## Where Python fits

Python runs the phase 0 experiments and the docs checks. No released program needs it.
