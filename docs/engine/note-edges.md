# Note edges

Every note gets a start, an end, and a fade-out length. This stage targets the known fade.wav miss, so phase 0 tests it
before anything else is built.

## Fade-out

The software measures how fast the note's clear overtones die away. It expects the note's other overtones to follow. Two
kinds of sound then go back to where they came from:

- Sound that is louder than the expected fade-out
- Sound that is off the curve's overtones

The danger is real echo. Echo can last longer than the note and can fill the space between overtones, so this rule may
treat it as stray sound. The fade-out length stays adjustable for that reason.

## Attack

The first 10 to 30 ms of a pluck or hammer hit spreads across all frequencies. The software matches it by timing, not by
pitch bands. The 10 ms picture serves this step.

## Echo and reverb

A switch chooses whether the ring-out stays with the instrument or goes to its own layer.

## Approaches to try in phase 0

Phase 0 stops after three different approaches fail. We propose these three:

1. **Expected fade-out.** Apply the rule above directly.
2. **Sharing with a fade-out limit.** Use the [share formula](layer-math.md), and cap the guitar's estimated energy at the expected
   fade-out. Sound is divided instead of cut.
3. **Echo pattern.** Measure how the guitar's echo dies away in a clean stretch. Use that pattern as the limit
   instead of the note's own fade-out.

Compare all three by ear and with the add-up check, even if the first one passes. The gentlest one that removes the
stray sounds goes into phase 3.
