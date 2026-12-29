# Hosts

A host is the music program that opens the plugin. Hosts differ in the plugin formats they load and in how much of a
song a plugin can see.

## What we know

This list is from 2026-12-29. Nobody has tested our plugin in any host yet.

- **LMMS.** It cannot open our plugin. Requests for [VST3 support](https://github.com/LMMS/lmms/issues/4715) and [CLAP support](https://github.com/LMMS/lmms/pull/7199) are still open. The [1.3 alpha release](https://github.com/LMMS/lmms/releases/tag/v1.3.0-alpha.2)
  blocks LV2 plugins that need their own window. Use the app and import the exported files.
- **Logic, Pro Tools, Studio One, Cubase, Nuendo, and Reaper.** Published pages and forum posts say that they support
  ARA.
- **FL Studio and Ableton Live.** We found no confirmation of ARA support.

## Formats

1. The app comes first, because it works beside every host.
2. VST3 and Audio Unit come next.
3. ARA follows, in the hosts that support it.

Pro Tools needs its own format, AAX. We have not studied its terms, so it is an [open question](../decisions/open-questions.md).

## How a song gets in

A normal plugin hears audio only while the host plays it. It cannot read the whole song up front. The person drops a
song file onto the plugin instead.

[Audio Random Access](https://en.wikipedia.org/wiki/Audio_Random_Access), or ARA, lets a plugin read a whole clip from the host's track. Phase 8 adds it.

## How layers get out

- **Export.** Writes a WAV file for each layer.
- **Drag out.** The person drags a layer or a selection onto a track. The host receives a WAV file, so another tool can
  retune or stretch it. A later fix needs a new drag.
- **Live outputs.** Each layer plays through its own mixer channel, in time with the host. A fix is heard at once. Phase
  8 adds this way out.
