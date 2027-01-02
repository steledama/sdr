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

The custodian chose `game` on 2027-01-02: it has the 21:9
([0001](../kb/0001-ultrawide-34-monitor.md)), where the difference is
greatest, and Windows beside it to compare. Asked of `nixos` the same day.

Read in the code of V-Shell 125, which nixpkgs carries and which supports
GNOME 51 (**measured**, its sources):

- **Installing it is not enough**: its default keeps the workspaces
  horizontal. The direction comes from the position of the thumbnails in the
  overview, `ws-thumbnails-position`: 0 is left and vertical, 6, the default,
  is bottom and horizontal.
- **It writes in the user's own keys.** With `enable-page-shortcuts`, on by
  default, it saves the whole lists of the workspace keys in the user's
  dconf, where they hide the defaults `nixos` declares, also after the
  extension is gone. It is turned off for the trial.
- **It changes much more than the direction**: dash, search, application
  grid, notifications, panel. Each part is a module that can be turned off.

GNOME already binds Ctrl+Alt+Up and Down to the workspace above and below,
and with Shift to sending the window there (**measured**, the active keys on
`luna`, 2027-01-02).

**In use on `game` since 2027-01-02** (`nixos` 675725a, the package in the
home, no rebuild). The workspaces are vertical, Ctrl+Super+Up and Down change
them, the animation moves vertically, and bar, dash, search and notifications
are as before (**measured**, the custodian). The keys declared by `nixos` are intact, and the session's
journal shows no error of the extension (**measured**, read over SSH the same
day). Two limits (**declared**, the `nixos` session, read in the code): parts
of the overview have no module to turn off, so its look can change beyond the
direction; and Ctrl+Super+Left and Right, the gesture of Windows, should no
longer change workspace.

## The custodian's notes

None yet: they are gathered here as they come.

## Setup

Only on `game`, and undone without a trace. By the third rule of
[0004](../kb/0004-nixos.md) a preference is tried first and declared later, so
the settings are the user's, set by hand, and only the package is declared.

- `ws-thumbnails-position` 0: vertical, with the thumbnails on the left, the
  side of TUIOS's sidebar.
- `enable-page-shortcuts` off.
- Modules on: workspace, workspace animation, workspace switcher popup, swipe
  tracker. All the others off, unless one proves necessary.
- Ctrl+Super+Up and Down beside GNOME's Ctrl+Alt+Up and Down, so that the
  gesture is the one of today, turned.

## Steps

1. Some days of work, with the custodian's notes on: how the switch reads on
   the wide screen, the keys, the hand's mistakes when it goes back to
   Windows, and anything the extension breaks or slows down.
2. The verdict in 0019, by the custodian. If horizontal stays, `nixos`
   removes the package and resets the keys set for the trial; the procedure is
   in its `kb/gnome-desktop.md`.

## Completion criterion

0019 settles the tension. If vertical wins, [0008](../kb/0008-keyboard-shortcuts.md)
and both sheets gain the extension and the keys. If horizontal stays, 0019
says that V-Shell was tried and why it was dropped.
