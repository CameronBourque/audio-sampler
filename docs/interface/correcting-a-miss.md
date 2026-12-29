# Correcting a miss

This doc compares three ways to fix the fade.wav guitar, where stray sounds remain under a fading note. The options
differ in how much the person draws and how much the software decides.

## Option A: points and handles

The person places points along the guitar note. The software traces the curve. A handle at the end sets where the note
stops, and a second handle sets how long it fades.

- Gain: the person controls the result exactly and can adjust it later.
- Cost: it takes the most actions, and a chord needs one curve per note.

## Option B: paint over the stray sound

The person brushes over the area that sounds wrong. The software moves whatever in that area does not follow the
guitar's overtones and fade-out.

- Gain: one stroke can cover many stray sounds, and the person does not need to know the notes.
- Cost: it can take real echo with it. The person sees less of why the software kept or moved a sound.

## Option C: click and accept

The person clicks a stray sound. The software outlines what it thinks belongs together and proposes a destination layer.
The person accepts, adjusts, or cancels.

- Gain: it takes the fewest actions when the guess is right.
- Cost: a wrong guess leads back to option A, so option A must exist anyway.

## How they may combine

Options B and C can create the same points and handles that option A edits. If the prototypes support it, the person
starts with a stroke or a click and adjusts with handles. One saved format then covers all three.

## Details to get right

- Show the snapped position while the person drags, not after.
- Let the person hold a key to turn snapping off, because distorted sounds pull points to the wrong line.
- Name the destination layer on the screen before the sound moves.
- Mark the changed area on both layers.
- Say so when the software finds no clear curve. Do not draw a guess as if it were certain.
- Undo one action at a time, and restore the view as well as the sound.
