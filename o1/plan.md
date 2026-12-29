---
cycle: runtime
---

# Plan

## Direction

The records are in place and the setup is in daily use. Both rows are
ready and are the custodian's: measuring the K17, on the desk as `luna`,
and trying TUIOS's host disconnect from deck. New work enters only with a
real need.

## Tasks

| Cycle   | Obj. | Task                                          | Dep. |
| ------- | ---- | --------------------------------------------- | ---- |
| runtime | 1    | Measure the K17 on Linux                      | —    |
| runtime | 1    | Measure TUIOS's host disconnect on deck       | —    |

- K17: [0009](../kb/0009-home-server-k17.md), the points marked to verify.
  The custodian measures idle power at the wall and the noise under load
  on `luna`, and notes that ASPM and the disk's low-power states are off.
- TUIOS host disconnect: [0012](../kb/0012-terminal-tuios.md), Current
  limits. The build on the home hosts has the command: disconnect and
  connect svezia from deck, and check that the state survives a daemon
  restart.
