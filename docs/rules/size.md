# Size

Files and lines have limits, so a reader can finish a file in one sitting.

A link counts as the words it displays. Its address does not count toward any limit.

## Checked by the script

- `file-characters` A file has at most 12,000 characters.
- `file-words` A file has at most 800 words.
- `file-lines` A file has at most 120 lines.
- `line-characters` A line has at most 120 characters. The limit includes table rows and code.

Break a long paragraph across lines. Markdown joins the lines again when it displays them. A table row cannot break, so
turn a wide table into a list or into short sections.

## Split a file that is too large

1. Find the subtopic that a reader would look up separately.
2. Move the subtopic to its own file.
3. Leave a link where the subtopic was.
4. Add the new file to the folder's `README.md`.
