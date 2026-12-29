# 0001: Docs structure

On 2026-12-29 we chose one folder per topic, with a `README.md` in each folder that describes the files and folders at
its level. Cameron proposed the structure.

## Options

- **Folders by topic.** Chosen. A reader arrives with a question about a topic, and the folder names say where to look.
- **Folders by phase.** Rejected for general docs. Curve tracing matters in several phases, so its facts would repeat or
  scatter. Only the plan uses phase folders.
- **Folders by type of doc, such as guides and reference.** Rejected. A reader would have to know the type before
  finding the topic. Most docs here are explanations, so one folder would hold nearly everything.
- **One long plan.** Rejected. It is hard to scan, and every change touches the same file.

## Costs we accept

- Someone has to update a `README.md` whenever a file is added, moved, or removed. The [check script](../rules/checking.md) finds a missed
  update.
- A reader of the whole plan opens several files. [The docs README](../README.md) links the main questions directly.

## When to change it

Change the structure if people often look in the wrong folder.
