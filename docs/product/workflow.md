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
| 7. Use | Person | Exports the layers, mixes them, cuts samples, or drags sound into a host |

If step 6 still reveals a leak, the person returns to step 3. If the layer sounds right, the person moves on to step 7.

## What each step owes the person

- **Load.** The person can cancel, and progress is visible. The split runs once per song, and the software saves the
  result.
- **Find.** The playhead follows the sound, so the person can look at what they hear.
- **Mark.** The picture shows where a point snapped, so a wrong snap is visible before the person listens.
- **Listen.** Before and after switch instantly at the same moment in the song.
- **Use.** A dragged layer lands in the host as a WAV file, so other tools can change it. The project file keeps every
  edit, so the person can reopen the song later.

## Who decides what is a guitar

The AI model does, at first. It has six fixed outputs, and one of them is trained to hold guitar. The software names
that layer "guitar" and does not check the label.

A selection has no instrument of its own. Its points say which sound to act on, and its layer says where that sound is
now. If a piano note is in the guitar layer, the person moves it to the piano layer. The person's ear has the final say,
because judging from the picture alone mistook a piano for a guitar in the first tests.
