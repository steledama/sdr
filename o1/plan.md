---
cycle: runtime
---

# Plan

## Direction

The records are in place and the setup is in daily use: the work left is
the open points that the records name, each to settle by evaluation or
measurement. One of them waits for an upstream project to mature.

## Tasks

| Cycle   | Obj. | Task                                          | Dep. |
| ------- | ---- | --------------------------------------------- | ---- |
| runtime | 1    | Evaluate larger or curved ultrawides, 38"–49" | —    |
| runtime | 1    | Verify pole A's GPU on the children's games   | —    |
| runtime | 1    | Evaluate the CHUWI MiniBook X U300            | —    |
| runtime | 1    | Declare COSMIC's settings in Nix              | w1   |
| runtime | 1    | Move from herdr to TUIOS                      | —    |
| runtime | 1    | Measure the K17 on Linux                      | p1   |
| runtime | 3    | TUIOS session colours                         | —    |

- Larger ultrawides: [0001](../kb/0001-ultrawide-34-monitor.md).
- Pole A's GPU: [0002](../kb/0002-desktop-compute.md).
- CHUWI MiniBook: [watchlist](../i2/watchlist.md).
- COSMIC in Nix: [0005](../kb/0005-cosmic.md).
- TUIOS: [0012](../kb/0012-terminal-tuios.md). herdr stays while a
  collaborator uses it. Configuration, keys and the method's node are
  done; the pane permissions come from the `nixos` session.
- K17: [0009](../kb/0009-home-server-k17.md), the points marked to verify.
- TUIOS session colours: [o2](../o2/tuios-session-colors.md), for the
  coordinators that apply each repository's accent.

Waits and pauses:

- **w1** — COSMIC's settings cannot yet be declared reliably in Nix.
  arrival: a COSMIC or Home Manager release that supports them, seen in a
  session. Execution: the `nixos` task «COSMIC dichiarato in Nix» (its
  w4); when it closes, this row goes and the three COSMIC lines in
  `o3/customizations.md` become declared. by: 2027-05.
- **p1** — the K17 was bought on 2026-12-01 and is not yet shipped.
  arrival: it is on the desk. Then measure idle power at the wall, noise
  and the I226-V under Linux; the I226-V check, run by the `nixos` task,
  closes within the return window (probably 14 days from delivery, to
  confirm). Close this row together with `w5` in the `nixos` plan
  («Server di casa su un mini PC al posto di neve»). by: 2027-01.
