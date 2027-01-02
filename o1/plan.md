---
cycle: runtime
---

# Plan

## Direction

The records are in place and the setup is in daily use. The desktop is
GNOME ([0019](../kb/0019-gnome.md)); the direction of its workspaces stays
an open tension, to be judged in use. The K17's measure stays on hold until there is a working power meter. New work
enters only with a real need.

## Tasks

| Cycle   | Obj. | Task                                          | Dep. |
| ------- | ---- | --------------------------------------------- | ---- |
| runtime | 1    | [Vertical workspaces in GNOME](../o2/vertical-workspaces.md) | — |
| runtime | 1    | Ctrl+Tab by recent use in Chromium: keep it or not | p2 |
| runtime | 1    | Measure the K17 on Linux                      | p1   |

- `p1`: [0009](../kb/0009-home-server-k17.md), the points marked to verify:
  idle power at the wall and noise under load on `luna`, noting that ASPM
  and the disk's low-power states are off. The meter used on 2027-01-01 was
  broken (it read 176–179 V), so its readings are not kept. The measure
  resumes when the custodian buys another meter, reliable below 10 W and
  independent of the router; then the kWh of about a week. by: 2027-06
- `p2`: some days of use, then the custodian's verdict. Chromium's option
  `browser.ctrl_tab_mru` sends Ctrl+Tab to the last tab used instead of the
  next one. It is on in the custodian's two profiles on `game`, and is to be
  extended to those on `luna` and `deck` (**declared**, the `nixos` session,
  2027-01-02). For it: it behaves as Alt+Tab does between windows, in GNOME and
  in Windows. Against it: in TUIOS the same keys walk the workspaces in order,
  so the consistency that [0008](../kb/0008-keyboard-shortcuts.md) and
  [0000](../kb/0000-human-centered-design.md) describe is lost, and it is one
  more manual setting per profile. To watch: whether the hand expects the same
  in TUIOS, and whether walking the tabs in order is missed. If it stays,
  both records, [0013](../kb/0013-chromium.md) and the two sheets change.
