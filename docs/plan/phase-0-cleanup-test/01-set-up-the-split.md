# Set up the split

Get the AI model to split fade.wav on the development PC.

This step belongs to [phase 0: cleanup test](README.md).

## Tasks

1. [ ] Add a Python project in `experiments/cleanup` with pinned package versions.
2. [ ] Add `.gitignore` entries that keep audio and model files out of Git.
3. [ ] Add a script that splits a song and saves its six layers.
4. [ ] Record the split time, graphics memory use, and Python version in [tools](../../engine/tools.md).

## Done when

The script saves six layers of fade.wav, and the three measurements are in the docs.
