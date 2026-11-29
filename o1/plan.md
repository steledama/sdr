---
ciclo: runtime
---

# Plan

## Direction

The records are in place and the setup is in daily use: the work left is
the open points that the records name, each to settle by evaluation or
measurement. Two of them wait for upstream projects to mature.

## Tasks

| Cycle   | Obj. | Task                                          | Dep. |
| ------- | ---- | --------------------------------------------- | ---- |
| runtime | 1    | Evaluate larger or curved ultrawides, 38"–49" | —    |
| runtime | 1    | Verify pole A's GPU on the children's games   | —    |
| runtime | 1    | Evaluate the CHUWI MiniBook X U300            | —    |
| runtime | 1    | Declare COSMIC's settings in Nix              | w1   |
| runtime | 1    | Evaluate TUIOS as an alternative to herdr     | w2   |

- Larger ultrawides: [0001](../decisions/0001-ultrawide-34-monitor.md).
- Pole A's GPU: [0002](../decisions/0002-desktop-compute.md).
- CHUWI MiniBook: [watchlist](../hardware/watchlist.md).
- COSMIC in Nix: [0005](../decisions/0005-cosmic.md).
- TUIOS: [0006](../decisions/0006-terminal.md).

Waits:

- **w1** — COSMIC's settings cannot yet be declared reliably in Nix.
  arrival: a COSMIC or Home Manager release that supports them, seen in a
  session. by: 2027-05.
- **w2** — TUIOS must prove that its bigger scope does not cost
  reliability. arrival: a TUIOS release that the custodian finds worth a
  try. by: 2027-05.
