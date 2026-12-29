# Glossary

Use these names in the docs, the code, and the interface.

| Name | Meaning |
| --- | --- |
| Song | The converted copy of the file the person loaded: 44.1 kHz stereo |
| Layer | One separated part of the song, at full song length |
| "Other" | The layer that holds everything the model has no name for |
| Split | The AI model's first separation of the song into layers |
| Miss | Sound that is in the wrong layer |
| Picture | The spectrogram of a layer: time runs across, pitch runs up, and brightness is loudness |
| Point | A position the person places on the picture |
| Curve | The points plus the path the software traces between them |
| Overtone | A higher frequency that sounds along with a note's main pitch |
| Band | The narrow range of frequencies around one overtone of a curve |
| Share | The fraction of overlapped sound that one layer receives |
| Correction | One edit by the person that moves sound between layers |
| Add-up rule | All layers added together equal the song |
| Project file | The saved points, curves, and corrections for one song |
| Command | A named action with exact values that changes or reads a project |
| Core | The C++ library that the app, the plugin, and the command-line tool share |
| Worker | The separate program that runs the AI models |
| Host | The music program that opens the plugin |
| Sample | A note, a hit, or a loop that the person cuts from a layer |
