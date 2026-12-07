---
status: superseded
---

# 0007 — Firefox

Superseded by [0013](0013-chromium.md): Chrome Remote Desktop needs a
persistent clipboard permission that only Chromium grants, and one browser
is worth more than the split-view shortcut.

- **Area:** browser

## Context

I used Chromium until recently. The trigger for a trial was memory: I wanted
to know whether another browser would be lighter on a small laptop (see
[0002](0002-desktop-compute.md)). I ran Firefox and Chromium side by side
with the same tabs and compared them on everything else too.

## Decision

**Firefox, on every machine.**

- **Shortcuts.** In `about:keyboard`, still experimental, Firefox lets me
  bind keys to the browser's own commands, including "Add to split view"
  and "Separate split view". I bound them to the same keys that split and
  close panes in my terminal multiplexer (see [0012](0012-terminal-tuios.md)).
  Chromium only lets you bind keys to extension commands. This was the
  deciding argument.
- **Feature parity.** Native split view and DRM video (Widevine) work as
  they did in Chromium, verified with a streaming service (**measured**).
- **Simpler to configure.** Widevine downloads at runtime as a plugin, with
  no package override and no unfree exception. The desktop already names
  Firefox as the default browser (**measured**, in my NixOS configuration).
- **Better desktop integration.** It follows the GTK theme better than
  Chromium.
- **Not the dominant engine.** Firefox is mature and widespread, but it runs
  on Gecko, not on the engine that almost every other browser shares. Among
  today's options it is, for me, the least bad.

Telemetry and studies are turned off by policy. Personal preferences live
in profiles, one for home and one for work.

![Firefox split view on the 21:9 monitor, tiled: this repository on GitHub next to herdr's home page, with a tab for each piece of the setup](../screenshots/0007-firefox.png)

## Alternatives

- **Chromium and its family** (Chrome, Brave, Edge, Vivaldi, qutebrowser,
  ungoogled-chromium, Falkon): the same engine, the same memory per page and
  the same shortcut limits. Some are proprietary or lack Widevine.
- **Zen:** an attractive Firefox derivative, but not in nixpkgs, for
  technical reasons: a build that needs network access, a huge toolchain,
  and releases that lag behind Firefox's security fixes (**declared**,
  nixpkgs issues #327982 and #347222).
- **LibreWolf:** Widevine is off by default.
- **Floorp:** extra features I do not need.
- **Mullvad Browser, Tor Browser:** built for anonymity, without Widevine.
- **Ladybird:** a truly independent engine, the most interesting project in
  the field, but still pre-alpha.
- **Servo, GNOME Web, Nyxt, surf, luakit, dillo, links2:** immature, niche,
  or without customizable shortcuts and Widevine.

## Consequences

- **Memory is the cost.** With the same three tabs on my N150 laptop, the
  proportional memory of all browser processes was about 2.1 GiB for
  Firefox (15 processes, stable after 40 minutes) against about 1.5 GiB for
  Chromium (20 processes), so about 40% more (**measured**). Site isolation
  and pre-spawned processes explain it. I accepted the cost for the reasons
  above.
- `about:keyboard` is experimental. If it changes or disappears, the
  shortcut argument changes with it.

## Revisit when

- Ladybird reaches alpha. Then try it without installing it.
- Chromium lets keys be bound to its own commands, or Firefox drops
  `about:keyboard`.
- Memory becomes a real limit on the machines I use.

Connections:

- [0013 — Chromium](0013-chromium.md)
- [0002 — Desktop compute: a laptop first, a mini PC only at the two poles](0002-desktop-compute.md)
- [0012 — Terminal: foot with TUIOS](0012-terminal-tuios.md)
