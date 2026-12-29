# 0005: Command layer

On 2026-12-29 we chose to make every action a named command in the core. LLMs, scripts, tests, and the interface use the
same [commands](../architecture/commands.md).

## Options

- **Commands and a command-line tool.** Chosen. Undo and the project file already need each edit as data, so the extra
  cost is small.
- **Computer use alone.** Rejected. Dragging points on a screenshot is approximate, each click needs another look at the
  screen, and a screenshot has no sound.
- **An MCP server from the start.** Rejected for now. It needs the same commands underneath, and LLMs that can run
  programs do not need it.

## Costs we accept

- Every new feature needs a command, a clear error, and a test.
- Command names become something that other people depend on. Changing one later can break their scripts.

## When to change it

Add an MCP server when someone needs to control an open window, or needs a chat app that cannot run programs.
