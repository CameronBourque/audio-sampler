# Workflow

A person loads a song, listens for a miss, fixes it, and listens again. The loop in steps 3 to 6 is the center of the
product, so a feature that does not help that loop waits.

| Step | Who acts | What happens |
| --- | --- | --- |
| 1. Load | Person | Chooses an MP3, WAV, or FLAC file |
| 2. Split | Software | Makes six layers, then splits the drums into pieces |
| 3. Find | Person | Solos a layer and finds a miss by ear and on the picture |
| 4. Mark | Person | Places or drags points along the sound to fix |
| 5. Trace | Software | Snaps the points, traces the curve, and moves the sound |
| 6. Listen | Person | Compares before and after |
| 7. Export | Software | Writes one full-length WAV file per layer |

If step 6 still reveals a leak, the person returns to step 3. If the layer sounds right, the person exports.

## What each step owes the person

- **Load.** The person can cancel, and progress is visible. The split runs once per song, and the software saves the
  result.
- **Find.** The playhead follows the sound, so the person can look at what they hear.
- **Mark.** The picture shows where a point snapped, so a wrong snap is visible before the person listens.
- **Listen.** Before and after switch instantly at the same moment in the song.
- **Export.** The project file keeps every edit, so the person can reopen the song later.

The software does not guess which instrument is which. The person names it. In the first tests, judging from the picture
alone mistook a piano for a guitar.
