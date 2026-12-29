# Curve tracing

The person places a few points, and the software finds the exact path between them.

## Trace

The software searches near the line between two points. It looks for the path where the pitch and its overtones are
strongest together, and it penalizes sudden jumps.

A curve is stored as its points plus the traced path. When the person moves one point, the software retraces only the
stretches on either side of it.

Snapping worked in the first tests. Points placed about 21% of a semitone off were pulled to within 4%.

## Overtones

Each curve `f(t)` produces a stack of bands, one for each overtone `k`:

```math
f_k(t) = k \, f(t) \, \sqrt{1 + B k^2}
```

`B` is a small stretch value. It is near zero for most sounds. The value is larger for piano and guitar strings, whose
overtones run slightly sharp. The software fits `B` for each instrument.

## Limits

Distortion, chords, and heavy effects make pitch hard to trace, and points may snap to the wrong line. The interface has
to show the snapped path and let the person turn snapping off. See [correcting a miss](../interface/correcting-a-miss.md).
