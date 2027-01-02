---
summary: "V-Shell is tried to judge vertical workspaces in GNOME against the horizontal ones that match Windows, and 0019 settles the tension either way."
cycle: runtime
---

# Vertical workspaces in GNOME

## Origin

[0019](../kb/0019-gnome.md) keeps GNOME's horizontal workspaces, because
consistency with Windows weighs more for now, and states the tension with the
reasons for vertical ones, which the custodian still holds strong. The
custodian wants to judge it in use (2027-01-02).

## Question

Is the gain of vertical workspaces (a shorter switch on the 21:9, an axis of
their own, the same direction as TUIOS's sessions) worth an extension and a
habit that Windows betrays?

## Current state

- V-Shell is in nixpkgs for GNOME 49 to 51 (**declared**).
- GNOME already binds Ctrl+Alt+Up and Down to the workspace above and below,
  and with Shift to sending the window there (**measured**, the active keys
  on `luna`, 2027-01-02). Whether they work as they are with V-Shell is to be
  tried.

## Steps

1. V-Shell on one host, which the custodian chooses. The difference is
   greatest on the 21:9, which is on `norvegia` at work and on `game` at home
   ([0001](../kb/0001-ultrawide-34-monitor.md)); `game` has Windows beside it
   to compare. Of the extension, only the direction of the workspaces is
   used.
2. Some days of work, with the custodian's notes on: how the switch reads on
   the wide screen, the keys, the hand's mistakes when it goes back to
   Windows, and anything the extension breaks or slows down.
3. The verdict in 0019, by the custodian.

## Completion criterion

0019 settles the tension. If vertical wins, [0008](../kb/0008-keyboard-shortcuts.md)
and both sheets gain the extension and the keys. If horizontal stays, 0019
says that V-Shell was tried and why it was dropped.
