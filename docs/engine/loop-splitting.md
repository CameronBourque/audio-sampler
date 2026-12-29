# Loop splitting

Loop splitting may separate the synths that the AI model puts in "other". Treat it as research that may not work.

Electronic tracks are built from loops that enter and leave at different bars. The software lines up all the bars, finds
patterns that repeat, and suggests each pattern as a layer. The person can merge, split, or rename the suggestions.

A paper by Smith and Goto did this without training, on artificial loop-based tracks. Its title is "Nonnegative tensor
factorization for source separation of loops in audio" (ICASSP 2018). The sites that hold it do not pass our link check.
The method had to be told how many loops to find. In this tool, the person sets that number.

## What it depends on

- Correct bar lines. The person must be able to fix them by hand.
- Loops that do not always play together. Two synths that always enter and leave at the same time stay in one layer.
