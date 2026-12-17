---
cycle: runtime
---

# Plan

## Direction

The records are in place and the setup is in daily use. The one ready
row is the custodian's: measuring the K17, on the desk as `luna`. The
rest waits for the World, one point for a TUIOS release, one for a
restart of TUIOS's daemon, one for hardware to reach the desk. New work
enters only with a real need.

## Tasks

| Cycle   | Obj. | Task                                          | Dep. |
| ------- | ---- | --------------------------------------------- | ---- |
| runtime | 1    | Measure the K17 on Linux                      | —    |
| runtime | 1    | Measure pole A on the children's games        | p2   |
| runtime | 1    | Measure TUIOS's host disconnect on deck       | w2   |
| runtime | 1    | Measure the session colours from the hook     | w3   |

- Pole A on the games: [0002](../kb/0002-desktop-compute.md), the check
  in its Consequences.
- K17: [0009](../kb/0009-home-server-k17.md), the points marked to verify.
  The custodian measures idle power at the wall and the noise under load
  on `luna`; the I226-V is read from the watch in the `nixos` task
  («Server di casa su un mini PC al posto di neve»).
- TUIOS host disconnect: [0012](../kb/0012-terminal-tuios.md), Current
  limits.
- Session colours: [0012](../kb/0012-terminal-tuios.md), Consequences.

Waits and pauses:

- **p2** — the custodian wants to replace the gaming tower with a pole-A
  box, and none is bought yet. arrival: a pole-A box is on the desk. Then
  measure average and 1% low fps in Fortnite with the children's
  settings on their 144 Hz screen, within the return window. by: 2027-06.
- **w2** — `tuios hosts disconnect|connect` is merged upstream
  (tuios#3093, 2026-12-11) but not released; the three hosts
  run 0.13.3. arrival: a TUIOS release with the PR enters the
  `nixos` pin (its `ia` branch of maintenance). Then disconnect and
  connect svezia from deck, check that it survives a daemon restart,
  and drop the limit from 0012. by: 2027-03.
- **w3** — the `after-new-window` hook that colours the sessions is
  declared in the home `nixos` (6be01b5), but the daemon reads its hooks
  only when it starts, and it has not restarted since. arrival: TUIOS's
  daemon restarts on the host that holds the group's sessions. Then open
  a window in each session and check that every member of the group has
  its accent and every other session, such as `arte`, the grey
  `outsideAccent`; mark the hook **measured** in 0012. by: 2027-01.
