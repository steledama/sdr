---
cycle: runtime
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
| runtime | 1    | Measure the K17 on Linux                      | p1   |
| runtime | 1    | Decide switch or card for `game`, new record  | w3   |

- Larger ultrawides: [0001](../kb/0001-ultrawide-34-monitor.md).
- Pole A's GPU: [0002](../kb/0002-desktop-compute.md).
- CHUWI MiniBook: [watchlist](../i2/watchlist.md).
- COSMIC in Nix: [0005](../kb/0005-cosmic.md).
- TUIOS: [0006](../kb/0006-terminal.md).
- K17: [0009](../kb/0009-home-server-k17.md), the points marked to verify.
- Home switch: requirements forwarded by `nixos` (8 ports, 2.5G for luna
  and game, unmanaged); the record waits for w3.

Waits and pauses:

- **w1** — COSMIC's settings cannot yet be declared reliably in Nix.
  arrival: a COSMIC or Home Manager release that supports them, seen in a
  session. Execution: the `nixos` task «COSMIC dichiarato in Nix» (its
  w4); when it closes, this row goes and the three COSMIC lines in
  `o3/customizations.md` become declared. by: 2027-05.
- **w2** — TUIOS must prove that its bigger scope does not cost
  reliability. arrival: a TUIOS release that the custodian finds worth a
  try. by: 2027-05.
- **p1** — the K17 was bought on 2026-12-01 and is not yet shipped.
  arrival: it is on the desk. Then measure idle power at the wall, noise
  and the I226-V under Linux; the I226-V check, run by the `nixos` task,
  closes within the return window (probably 14 days from delivery, to
  confirm). Close this row together with `w5` in the `nixos` plan
  («Server di casa su un mini PC al posto di neve»). by: 2027-01.
- **w3** — whether `game`'s I225-V drops its link because of the card or
  of the switch: `nixos` counts the drops with the current switch, then
  with a D-Link DGS-1005D in front of `game` (its `o2/switch-di-casa.md`,
  commit b762c79). arrival: the outcome, forwarded from `nixos`. Traffic
  between luna and `game` is light (the custodian, 2026-12-02), so speed
  alone does not justify a new switch: if the drops stay with the D-Link,
  the cause is the card, the current switch stays, and the remedy is a
  network card for `game` outside `igc` (PCIe RTL8125B on `r8169`, or the
  USB RTL8156B on `r8152` that 0009 names as luna's spare), bought and
  fitted by `nixos`; a new record (0010 is now Bitwarden) records that
  choice instead of a switch.
  by: 2027-01.
