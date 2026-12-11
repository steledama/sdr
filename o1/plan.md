---
cycle: runtime
---

# Plan

## Direction

The records are in place and the setup is in daily use. Nothing is ready
to do: the work left waits for the World, one point for an upstream
project to mature, two for hardware to reach the desk and be measured.
New work enters only with a real need.

## Tasks

| Cycle   | Obj. | Task                                          | Dep. |
| ------- | ---- | --------------------------------------------- | ---- |
| runtime | 1    | Declare COSMIC's settings in Nix              | w1   |
| runtime | 1    | Measure the K17 on Linux                      | p1   |
| runtime | 1    | Measure pole A on the children's games        | p2   |

- Pole A on the games: [0002](../kb/0002-desktop-compute.md), the check
  in its Consequences.
- COSMIC in Nix: [0005](../kb/0005-cosmic.md).
- K17: [0009](../kb/0009-home-server-k17.md), the points marked to verify.

Waits and pauses:

- **w1** — COSMIC's settings cannot yet be declared reliably in Nix.
  arrival: a COSMIC or Home Manager release that supports them, seen in a
  session. Execution: the `nixos` task «COSMIC dichiarato in Nix» (its
  w4); when it closes, this row goes and the six COSMIC lines in
  `o3/customizations.md` become declared. The proposed form, declared
  defaults under the user's free layer, is in
  [0005](../kb/0005-cosmic.md), Consequences. by: 2027-05.
- **p1** — the K17 is chosen and not yet on the desk.
  arrival: it is on the desk. Then measure idle power at the wall, noise
  and the I226-V under Linux; the I226-V check, run by the `nixos` task,
  closes within the return window. Close this row together with `w5` in the `nixos` plan
  («Server di casa su un mini PC al posto di neve»). by: 2027-01.
- **p2** — the custodian wants to replace the gaming tower with a pole-A
  box, and none is bought yet. arrival: a pole-A box is on the desk. Then
  measure average and 1% low fps in Fortnite with the children's
  settings on their 144 Hz screen, within the return window. by: 2027-06.
