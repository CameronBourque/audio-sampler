# Workspace layout

This doc compares three ways to show the layers. We expect option A to win because fixing needs a large picture, but the
[prototype round](../plan/prototype-round/README.md) decides.

## Option A: one large picture

A list of layers sits at the side. The selected layer fills the screen.

- Gain: each pitch has the most space, so points need less precision.
- Cost: the person cannot see where a sound came from or went without switching layers.

## Option B: stacked rows

Every layer has its own row, on one shared time line.

- Gain: a sound that appears in two layers at once is visible in both rows. The layout also matches other music
  programs.
- Cost: with six layers plus drum pieces, each row is too short for precise points. The person has to enlarge a row to
  edit it.

## Option C: one combined picture

One picture shows the whole song. Each layer has its own color.

- Gain: the overlap between layers is visible directly.
- Cost: colors mix where layers overlap, which is where misses happen. Color alone also fails for color-blind people, so
  this option needs a second cue.

## Needed in every option

- Solo and mute for each layer
- A playhead that follows the sound
- A loop over a chosen region
- An instant switch between before and after
- Zoom that keeps the time and pitch under the pointer in place

## What to look for

Watch how often the person switches layers in option A. If it happens on every fix, try option A with a faint image of
the destination layer behind the selected one.
