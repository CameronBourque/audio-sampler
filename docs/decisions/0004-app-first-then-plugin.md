# 0004: App first, then plugin

On 2026-12-29 we chose to release a standalone app first and the plugin after it. Both use the same core and interface.

Cameron wants a plugin and uses LMMS most. LMMS cannot open our plugin today, as [hosts](../architecture/hosts.md) explains.

## Options

- **App first, then plugin.** Chosen. The app works beside every host, including LMMS, and it is faster to test.
- **Plugin first.** Rejected. Cameron could not use it in LMMS, and every test would need a host.
- **Plugin only.** Rejected for the same reasons.

## How we lower the risk

A plugin can fail in ways that an app does not show. Phase 0 opens a tiny test plugin in several hosts, long before
phase 7 builds the real one. The core and interface never assume that they own the window or the process.

## Getting layers out

Cameron chose both drag-out and live outputs. Drag-out comes in phase 4, because it works in the app too. Live outputs
come in phase 8, because hosts handle them differently.

## When to change it

Move the plugin earlier if LMMS gains VST3 or CLAP support with plugin windows.
