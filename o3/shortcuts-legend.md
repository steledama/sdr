---
cycle: runtime
---

# Shortcuts legend

The one-page sheet for [0008](../kb/0008-keyboard-shortcuts.md), which
gives the choices and their reasons.

Rule: **without Shift** forward or do, **with Shift** back or undo.
**Super** = desktop (GNOME, with the keys of Windows), **Alt** = panes (TUIOS),
**Ctrl** = TUIOS workspaces and sessions, **Ctrl+Shift+↑ / ↓** = TUIOS hosts.

Kind: unmarked = default, **(D)** = declared (NixOS, and TUIOS's common file
[`tuios-common.toml`](tuios-common.toml) that the flakes install), **(M)** = manual, set by hand.

## GNOME: windows, workspaces, monitors

| Action                                                          | Shortcut                                       |
| --------------------------------------------------------------- | ---------------------------------------------- |
| Window on the left / right half                                 | `Super + ← / →`                                |
| Maximize / restore                                              | `Super + ↑ / ↓`                                |
| Switch window / application                                     | `Alt + Tab` (D) / `Super + Tab`                |
| Close the window                                                | `Alt + F4`                                     |
| Send the window to the other monitor                            | `Super + Shift + arrows`                       |
| Workspace on the left / right                                   | `Ctrl + Super + ← / →` (D)                     |
| Send the window to the workspace on the left / right            | `Ctrl + Alt + Shift + ← / →`                   |
| File manager / browser / terminal (foot)                        | `Super + 1` / `2` / `3` (order of the dash: D) |
| File manager / settings                                         | `Super + E` / `Super + I` (D)                  |
| Show the desktop                                                | `Super + D` (D)                                |
| Overview and search / all applications                          | `Super` / `Super + A`                          |
| Notifications / quick settings                                  | `Super + V` / `Super + S`                      |
| Screenshot                                                      | `Print`                                        |
| Lock and turn the screen off / log out                          | `Super + L` / `Ctrl + Alt + Delete`            |

## TUIOS (in the terminal)

| Action                                                       | Shortcut                                            |
| ------------------------------------------------------------ | --------------------------------------------------- |
| Next / previous workspace                                    | `Ctrl + Tab` / `Ctrl + Shift + Tab` (D) |
| Focus the pane left / right / above / below                   | `Alt + arrows`, or prefix then arrows |
| Session above / below                                        | `Ctrl + ↑ / ↓` (D) |
| Host above / below                                           | `Ctrl + Shift + ↑ / ↓` (D) |
| Paste the clipboard into the pane                            | `Ctrl + Shift + V` |
| Workspace _n_ (stays in window mode)                         | `Alt + 1..9` |
| Window mode (keys drive TUIOS) / back to terminal mode       | Prefix `Esc` / `Enter` or `i` |
| Prefix, then: split `\` or `-`, new pane `c`, close pane `x`, detach `d`, help `?` | `Ctrl + B`, or `Caps Lock` alone (D) |
| Prefix, then: workspace list `W`, rename workspace `w r`; prefix again closes the menu | `Ctrl + B`, or `Caps Lock` alone (D) |

## Chromium

| Action                                                       | Shortcut                                            |
| ------------------------------------------------------------ | --------------------------------------------------- |
| Last tab used / tabs in order                                | `Ctrl + Tab` (M) / `Ctrl + PageDown`, `Ctrl + PageUp` |
| New tab / close tab                                          | `Ctrl + T` / `Ctrl + W`                             |
