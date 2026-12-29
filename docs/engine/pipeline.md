# Pipeline

The core has eight stages. The stage numbers stay fixed, because the plan refers to them.

1. **Load and prepare** (phase 1). Reads MP3, WAV, or FLAC, and converts it to 44.1 kHz stereo. Keeps the original file
   untouched. Phase 5 adds the tempo and bar lines.
2. **First split** (phase 1). Runs the six-part AI model on the song, then the drum model on the drums layer. Saves the
   results.
3. **Picture** (phase 1). Turns each layer into a spectrogram.
4. **Curve tracing** (phase 3). Turns points into a curve. See [curve tracing](curve-tracing.md).
5. **Sharing** (phase 3). Divides overlapped sound between layers. See [layer math](layer-math.md).
6. **Note edges** (phases 0 and 3). Cleans up attacks and fade-outs. See [note edges](note-edges.md).
7. **Loop splitting** (phase 9). Suggests layers inside "other". See [loop splitting](loop-splitting.md).
8. **Export** (phase 1). Writes one WAV file per layer and saves the project file.

## First split

The split is the slow stage, so it runs once per song, in the [worker](../architecture/overview.md). The parts from the model may not add up to the
song exactly. The core puts the difference into "other", which keeps the [add-up rule](layer-math.md) true.

The drum model needs the same treatment. Whatever the drum pieces miss stays in a remainder piece, so the pieces still
add up to the drums layer.

## Picture

One spectrogram cannot show both pitch and timing clearly, so the core makes two versions:

- A window of about 90 ms shows pitch clearly.
- A window of about 10 ms shows pick and drum hits clearly.

## Export

Each file has the full length of the song, so the layers line up in any music program. We propose 32-bit float WAV,
because rounding and clipping then cannot break the add-up rule.
