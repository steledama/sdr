---
cycle: runtime
summary: How TUIOS colours its sessions, whether the colour can be declared, and what keeps it.
---

# TUIOS session colours

Opened on 2026-12-06 at the custodian's request, forwarded by the `nixos`
session.

## Why

The custodian wants every repository to have an accent colour, set by the
group's coordinator (a proposal forwarded to `method`), and used both for
the views and for the multiplexer. TUIOS, chosen in
[0012](../kb/0012-terminal-tuios.md), can colour a session. The colour is
the `ACCENT` of each repository's `o3/view/project.py`, which already tells
the views apart (sdr: `#a21caf`).

## What is known

- On deck the colours are set by hand, one session at a time:
  `tuios set-session-accent -s <session> <#hex>`, which takes hexadecimal
  values (**measured**).
- TUIOS says the colour survives a detach and a reattach (**declared**).
- Not measured: whether it survives a restart of the daemon, a session
  that is closed and made again, or `tuios resurrect`.

## Questions

1. Is there a configuration key for a session's colour, by session name
   or by folder, or only the command?
2. Where does TUIOS store the colour?
3. Can a daemon hook (`after-new-window`, `session-created`) apply it from
   an external source, such as the repository's `ACCENT`?
4. How do `appearance.session_colors` and the automatic colours interact
   with a colour set by hand?
5. What keeps the colour: a reattach, a daemon restart, a session made
   again, `tuios resurrect` (measure each)?

## Outcome

A short answer to each question, with its provenance marker, and the way
to apply the colours that follows from it: a key in the common file
[`tuios-common.toml`](../o3/tuios-common.toml), a hook, or the command run
by the coordinators. Who applies it: the home nixos on deck (then on
luna) and the work nixos on svezia. A lasting choice goes into
[0012](../kb/0012-terminal-tuios.md); then this file and its plan row go.
