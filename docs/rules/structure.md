# Structure

Each folder covers one topic, and its README tells a reader what is there. A folder may hold any number of files.

## Checked by the script

- `folder-readme` Put a `README.md` in every folder.
- `folder-list` List every file and direct subfolder under a "Files", "Folders", or "Steps" heading. List nothing deeper
  there.
- `folder-parent` Link each `README.md` to the `README.md` one level up.
- `folder-depth` Go at most two folders deep below `docs`.
- `file-name` Name files and folders in lowercase words joined by hyphens, such as `curve-tracing.md`.
- `file-type` Keep only Markdown files in `docs`.
- `decision-number` Number decision records in order without gaps, starting at `0001`.

## Checked by a person

- Give each folder one topic. Add a subfolder when a group of files forms a topic of its own.
- Say what each listed file holds. The file name alone is not enough.
- Keep the content out of a `README.md`. It is a map, and it may state the reading order.
- Name a file after its topic, not its date or author.
