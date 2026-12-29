# Commands

Every action in the tool is a named command with exact values. The interface, undo, tests, scripts, and LLMs all use the
same list. See [decision 0005](../decisions/0005-command-layer.md).

## What a command holds

A command has a name and its values, such as a layer, times in seconds, and pitches in hertz. This example is a proposal
for the format:

```json
{
	"command": "add-points",
	"layer": "guitar",
	"points": [[40.25, 330.0], [40.80, 329.4]]
}
```

The `layer` value is the ID of the layer that the command acts on. Here, the points trace a sound in the guitar layer.

- The core gives each layer an ID when it creates the layer. The ID never changes, and no two layers in a project share
  one.
- The name on the screen is separate. A person can rename a layer without breaking saved corrections or scripts.
- A read command lists the IDs and names. A command with an unknown ID fails and changes nothing.
- A command that moves sound needs two IDs: `from` and `to`.

The result says what changed, or why the command failed and what to do next.

## Kinds of command

- **Change** commands edit the project. Each one is one undo step, and the project file stores it.
- **Read** commands return facts. Examples are the list of layers, the level of a layer over time, and the result of the
  add-up check.
- **Picture** commands save part of a layer's picture as an image, with its time and pitch range.

## How an LLM uses the tool

An LLM that can run programs uses the command-line tool. It splits a song, reads the measurements, adds a correction,
and measures again.

Computer use also works for simple actions, such as opening a song or pressing solo. It is a poor fit for placing
points, because a drag on a screenshot is approximate. A screenshot also has no sound. We label every control for screen
readers, which helps people and LLMs.

An LLM can propose a fix, but measurements can miss what an ear catches. A person decides whether it sounds right.

## An MCP server

We do not build one at first. It would be a thin layer over the same commands. Two needs would justify it:

- Chat apps that cannot run programs
- Control of a window that is already open

## Safety

- A connection to an open app or plugin is off by default. Only programs on the same computer can use it.
- Each change records whether a person or a program made it.
- The person can undo every change.
