# Checks

Scores catch a result that gets worse. Ears decide whether a result is good. We need both, because a layer can score
well and still have an audible leak in a quiet moment.

| Check | Who runs it | What it does |
| --- | --- | --- |
| Add-up | Automatic, every run | Subtracts the song from the sum of the layers. The rest must be below about -80 dB. |
| Known answer | Automatic | Mixes separate recordings, splits the mix, and compares the layers with the recordings. |
| Quiet moment | Automatic | Scores each half second of a known-answer mix and reports the worst ones. |
| Listening | Person | Plays versions in random order without labels. The person notes the time of anything wrong. |
| Fixed problem list | Automatic where possible | Repeats every miss that anyone has reported. |

## Test songs

Use songs whose individual parts are available, such as exported project files. Cover several genres. For solo passages,
include songs whose solo part does not repeat the chords of the tested part.

## Fixed problem list

A miss stays on this list after it is fixed.

| Song | Layer | Time | Problem |
| --- | --- | --- | --- |
| fade.wav | Guitar | 0:40 to 0:42 | Stray sounds under the fade-out |
