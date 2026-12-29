# First test results

The AI model gave the cleanest result in both test mixes. These results come from the original build plan, dated
2026-12-29.

## Scores

The test mixed the solo piano from the start of fade.wav over two other songs, so the right answer was known. Scores are
in dB, and higher is cleaner.

| Method | Over Eternal | Over enterprise | What it needs |
| --- | --- | --- | --- |
| Curved bands only | 5.4 | 9.5 | 36 placed notes |
| Curved bands and overlap sharing | About 8 | About 10 | 36 placed notes |
| Learned from a solo passage | About 11 | About 13 | A few seconds of the instrument alone |
| BS-Roformer-SW | 15.1 | 17.0 | Nothing from the person |

The solo passage score is flattering. That part repeats nearly the same chords as the tested part.

## The fade.wav guitar

A listener said the AI guitar layer "almost sounds perfect". Stray sounds remain at about 0:40 to 0:42.

In that stretch, the guitar layer drops from about -30 dB to -70 dB while the rest of the song plays on. The leftovers
sit mostly between 300 and 1,200 Hz, where the pads and the guitar's echo overlap. Nobody has proven which instrument
leaked.

## Other findings

- Snapping pulled points that were about 21% of a semitone off to within 4%.
- The model knows vocals, drums, bass, guitar, piano, and "other". On STRATOSPHERE, every synth landed in "other".
- A second free model separated STRATOSPHERE's kick, snare, and hi-hats.
