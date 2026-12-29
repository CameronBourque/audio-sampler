# Corrections

A person can correct a layer in five ways. The first three come in [phase 3](../plan/phase-3-corrections/README.md) because together they cover the known
fade.wav miss.

- **Follow a sound** (phase 3). The person places a few points along a line. The software traces the exact curve and its
  overtones.
- **Move a sound** (phase 3). The person sends everything under a curve to another layer. An example is a guitar slide
  that ended up in the piano.
- **Trim an ending** (phase 3). The person sets where a note stops and how long it fades.
- **Teach by example** (phase 5). The person highlights a few seconds where the instrument plays alone.
- **Repeat a fix** (phase 5). The software applies one correction to every bar that plays the same part.

"Repeat a fix" waits for phase 5 because it needs working corrections and correct bar lines. It is the plan's answer to
too much hand work.

## Rules for every correction

- A correction moves sound between layers. It never deletes sound.
- Each correction is a [command](../architecture/commands.md), so the person can undo it.
- The person can hear it alone, before and after.
- The project file stores it, so the person can change it later.

[Correcting a miss](../interface/correcting-a-miss.md) compares ways to put these corrections on the screen.
