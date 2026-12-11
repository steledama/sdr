---
cycle: runtime
summary: How TUIOS colours its sessions, whether the colour can be declared, and what keeps it.
---

# TUIOS session colours

Opened on 2026-12-06 at the custodian's request, forwarded by the `nixos`
session.

## Why

The custodian wants every repository to have an accent colour, set by the
group's coordinator (decided in `method` at `d435c1d`), and used both for
the views and for the multiplexer. TUIOS, chosen in
[0012](../kb/0012-terminal-tuios.md), can colour a session. The colour is
the accent the group's coordinator assigns to each repository, the same
that tells the views apart (method `kb/view-publishing.md`, «Accent of the
group»): on deck it is `nixos`, in `accents` of `o3/presentations.nix`
(sdr: `#a21caf`). The `ACCENT` of each `o3/view/project.py` is only the
fallback copy, kept aligned with it.

## Decided

The custodian's decision, 2026-12-06: **neutral grey is reserved for the
repositories outside the method; every repository that follows the method
has a colour of its own.** Grey means «outside the method» wherever the
colour shows, in the coordinator's home and in TUIOS's sidebar, so the two
groups can be told apart at a glance.

- The grey is `#6b7280`, the same `--muted` that the coordinator's home
  uses for the repositories outside the method, with their dashed border
  and the label «outside the method».
- So no repository of the method picks a grey, or a near-grey such as a
  slate, as its `ACCENT`. The rule concerns every repository of the group,
  so it went to `method`
  ([method#2](https://github.com/steledama/method/issues/2)), which
  accepted it at `d8fab3b`: it is now part of «Accent of the group» in
  the canon's `kb/view-publishing.md`.

## What is known

- On svezia the colours are set by hand following this rule: each
  repository of the method takes its `ACCENT`, the others the neutral grey.
  The one repository of the method that had a slate has moved to a
  stronger colour, so none uses a grey any more (**declared** by the work
  nixos session).
- On deck the rule already holds: its five sessions are all repositories
  of the method, and each carries the `ACCENT` of its `project.py`; none
  is outside the method, so no grey is needed (**measured**,
  `tuios list-sessions --json`, 2026-12-06).
- On deck the colours are set by hand, one session at a time:
  `tuios set-session-accent -s <session> <#hex>`, which takes hexadecimal
  values (**measured**).
- TUIOS says the colour survives a detach and a reattach (**declared**).
- Not measured: whether it survives a restart of the daemon, a session
  that is closed and made again, or `tuios resurrect`, neither on deck nor
  on svezia.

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
