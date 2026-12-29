# How we choose

We choose an interface by trying throwaway versions on a real miss. Dragging points on a picture of sound depends on
feel, so a written comparison cannot settle it. The [prototype round](../plan/prototype-round/README.md) has the steps.

## The test

Every option gets the same task: find and fix the stray sounds in the fade.wav guitar at 0:40 to 0:42. The pages use the
real picture and real sound. The phase 0 result stands in for the software's response.

Cameron tries the options in a different order for each question. The questions go in this order, because each answer
narrows the next one:

1. [Workspace layout](workspace-layout.md)
2. [Finding a miss](finding-a-miss.md)
3. [Correcting a miss](correcting-a-miss.md)

If two options each win on a different measure, combine them and try the combination.

## Measurements

| Measure | Target |
| --- | --- |
| Time to find the miss on the picture | Under one minute, from phase 2 |
| Time to fix the miss without help | Under five minutes, from phase 3 |
| Wrong actions before the right one | Fewer is better |
| Longest delay after a drag that still feels connected | 100 ms, proposed in [speed](../architecture/speed.md) |
| The option Cameron would use for a whole song | Preference, with the reason |

The delay measurement replaces the proposed speed target before phase 3. The original build plan says that sound updates
"shortly after" a point moves, and nobody can test that wording.

## Limit of the method

Cameron already knows where the fade.wav miss is. A second song with an unknown miss makes the test of finding fair.
