---
cycle: runtime
---

# Plan

## Direction

The records are in place and the setup is in daily use. The desktop is
GNOME at home ([0019](../kb/0019-gnome.md)), and the work machines come next.
The K17's measure stays on hold until there is a working power meter. New
work enters only with a real need.

## Tasks

| Cycle   | Obj. | Task                                          | Dep. |
| ------- | ---- | --------------------------------------------- | ---- |
| runtime | 3    | Hand GNOME over to the work configuration     | w2   |
| runtime | 1    | Measure the K17 on Linux                      | p1   |

- `w2`: the work NixOS session on `svezia` was given the handoff on 2027-01-02:
  prepare the switch from COSMIC, build it and not activate it, so that it is
  only refined at the desk on Monday 2027-01-04 (the custodian). Then what
  diverges from the records is read here, and so is the browser paste of
  [i1](../i1/cosmic-browser-paste.md) under GNOME. arrival: that session's
  answer, read through `deck` when the custodian asks; by: 2027-01-04
- `p1`: [0009](../kb/0009-home-server-k17.md), the points marked to verify:
  idle power at the wall and noise under load on `luna`, noting that ASPM
  and the disk's low-power states are off. The meter used on 2027-01-01 was
  broken (it read 176–179 V), so its readings are not kept. The measure
  resumes when the custodian buys another meter, reliable below 10 W and
  independent of the router; then the kWh of about a week. by: 2027-06
