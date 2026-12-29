# Layer math

All layers always add up to the song. The engine moves sound between layers and never deletes it.

## How a move keeps the rule

A correction takes some fraction `M` of one layer, between 0 and 1 at each time and frequency. It subtracts that sound
from the source layer and adds the same sound to the destination layer. The sum does not change.

Three design choices follow from this rule:

- **The split stays read-only.** The engine saves the split and stores corrections as a list on top of it. Undo removes
  an entry from the list.
- **A small edit stays cheap.** The engine recalculates only the region that a changed correction covers.
- **The check is automatic.** Every run compares the sum with the song. See [checks](../quality/checks.md).

"The song" here means the converted 44.1 kHz stereo copy, not the MP3 file.

## How layers share overlapped sound

Two layers often hold sound at the same frequency at the same time. A plain band would give all of it to one layer.
Instead, each layer gets a share based on `P`, the energy the engine estimates that layer has there:

```math
\text{share}_i(t, f) = \frac{P_i(t, f)}{\sum_j P_j(t, f)}
```

The shares add up to 1, so sharing keeps the add-up rule too. Where every `P` is zero, the engine leaves the sound where
it is.

The estimate has three possible sources:

1. The AI model's split
2. A solo passage that the person highlights
3. The overtone pattern, measured where the curve is not overlapped

## Problem to solve: which source wins

The build plan uses the sources in the order above, "when available". The AI split is always available for its own
layers, so the other two would never apply. A person also makes a correction exactly where the split is wrong.

We propose this rule for phase 3:

- Outside a correction, use the AI split.
- Inside a correction, use the solo passage if there is one, and the overtone pattern otherwise.

Test the rule on the known-answer mixes before you rely on it. It is listed in [open questions](../decisions/open-questions.md).
