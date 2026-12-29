# Finding a miss

This doc compares three ways to get from "something sounded wrong" to the right place on the picture. We expect to start
with option A and add option B only if its suggestions prove reliable.

## Option A: mark it while listening

The person solos a layer and presses a key when something sounds wrong. The software drops a marker, loops the seconds
before it, and zooms there.

- Gain: it relies on the ear, which found the fade.wav miss in the first place.
- Cost: the person must listen to every layer in full.
- Detail to test: people press late. Try placing the loop start one, two, and three seconds before the key press.

## Option B: a list of suspect moments

The software lists moments that look wrong, such as sound that stays loud under a fading note. The person steps through
the list.

- Gain: the person skips the clean parts of the song.
- Cost: false alarms waste time, and a missing entry gives false confidence.
- Unknown: the [quiet-moment check](../quality/checks.md) scores against known answers. A real song has none, so this option needs a different
  signal. The fade-out measurement in [note edges](../engine/note-edges.md) is the first candidate.

## Option C: look for it

The person scans the picture. A toggle highlights where the selected layer and another layer hold the same frequency at
the same time.

- Gain: it needs no playback, and it shows the size of the miss.
- Cost: overlap is often correct, so the highlight marks many good sounds. A new user cannot read the picture yet.

## What to look for

Phase 2 ends when a stray sound heard by ear can be found on the picture in under a minute. Time each option against
that number.
