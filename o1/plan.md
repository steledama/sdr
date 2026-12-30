---
cycle: runtime
---

# Plan

## Direction

The records are in place and the setup is in daily use. What is left are
two measures the records still owe: the K17's, the custodian's to take at
the desk, and a check at the next boot of `luna`. New work enters only
with a real need.

## Tasks

| Cycle   | Obj. | Task                                          | Dep. |
| ------- | ---- | --------------------------------------------- | ---- |
| runtime | 1    | Measure the K17 on Linux                      | —    |
| runtime | 1    | Check `EDITOR` in luna's panes after a boot   | w1   |

- K17: [0009](../kb/0009-home-server-k17.md), the points marked to verify.
  The custodian measures idle power at the wall and the noise under load
  on `luna`, and notes that ASPM and the disk's low-power states are off.
- `w1`: [0016](../kb/0016-terminal-editor.md), Consequences. The fix of
  2026-12-29 has been seen after a switch, not after a boot. arrival: the
  first boot of `luna` after 2026-12-29, seen with `uptime -s` in a session
  there; then `EDITOR` and `VISUAL` must be `vim` in a pane; by: 2027-02
