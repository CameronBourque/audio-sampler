# Speed

Every interaction should feel immediate. The AI split is the one exception, and it must never block other work.

## Targets

These targets are proposals. The [prototype round](../plan/prototype-round/README.md) replaces the second one with a tested number.

| Action | Target |
| --- | --- |
| Redraw the picture during a zoom, scroll, or drag | 16 ms |
| Hear a short correction after a drag | 100 ms |
| Switch solo, mute, or before and after | 50 ms |
| Open the app, without a project | 2 seconds |

Test the targets on the [development PC](../engine/tools.md) and on a computer without a separate graphics card.

## Measurements

We timed the same work in two languages on the development PC on 2026-12-29. Each number is a median. Rust stands in for
compiled languages, and C++ is not measured.

| Work | Python and NumPy | Rust, one core |
| --- | --- | --- |
| Recalculate a 3-second stereo correction | 9.5 ms | 2.7 ms |
| Trace a 3-second curve | 8.5 ms | 0.75 ms |
| Recalculate a 3-minute stereo layer | 616 ms | 177 ms |

The test used made-up sound, a 4,096-sample window, and a 1,024-sample step. It left out drawing, playback, and file
access.

## What the numbers mean

- Short corrections are fast in both languages. Speed alone does not rule out Python.
- Work on a whole layer is slow enough to notice. Recalculate only the region that changed.
- The AI model does its work on the graphics card. The programming language should change its speed little.
