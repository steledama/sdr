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
| runtime | 3    | Hand GNOME over to the work configuration     | —    |
| runtime | 1    | Reread 0012 and the common file on TUIOS 0.14 | w1   |
| runtime | 1    | Measure the K17 on Linux                      | p1   |

- **Hand GNOME over to the work configuration**: a message to the work NixOS
  session on `svezia`, so that the switch from COSMIC is prepared from home and
  only refined at the desk on Monday 2027-01-04 (the custodian, 2027-01-02). It
  points to [0019](../kb/0019-gnome.md), [0008](../kb/0008-keyboard-shortcuts.md),
  [0012](../kb/0012-terminal-tuios.md), [0013](../kb/0013-chromium.md) and the
  [customizations](../o3/customizations.md), and to what the home `nixos`
  learned. Done when that session has taken it in; the switch itself is its
  work.
- `w1`: TUIOS 0.14.0 in use on the home hosts. Then the defaults of the common
  file [`tuios-common.toml`](../o3/tuios-common.toml), its pane-name hook, the
  keys of [0008](../kb/0008-keyboard-shortcuts.md) and the limits in
  [0012](../kb/0012-terminal-tuios.md) are checked on it. arrival: the home
  `nixos` session, by message; by: 2027-02
- `p1`: [0009](../kb/0009-home-server-k17.md), the points marked to verify:
  idle power at the wall and noise under load on `luna`, noting that ASPM
  and the disk's low-power states are off. The meter used on 2027-01-01 was
  broken (it read 176–179 V), so its readings are not kept. The measure
  resumes when the custodian buys another meter, reliable below 10 W and
  independent of the router; then the kWh of about a week. by: 2027-06
