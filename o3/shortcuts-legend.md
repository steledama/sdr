---
cycle: runtime
---

# Shortcuts legend

The one-page sheet for [0008](../kb/0008-keyboard-shortcuts.md), which
gives the choices and their reasons.

Rule: **without Shift** forward or do, **with Shift** back or undo.
**Super** = windows (COSMIC), **Ctrl+Alt** = panes (TUIOS and split view),
**Ctrl** = TUIOS workspaces and sessions, **Ctrl+Shift+↑ / ↓** = TUIOS hosts.

Kind: unmarked = default, **(D)** = declared (NixOS, and TUIOS's common file
[`tuios-common.toml`](tuios-common.toml) that the flakes install), **(M)** = manual, set by hand.

## COSMIC: windows, workspaces, monitors

| Action                                                          | Shortcut                                       |
| --------------------------------------------------------------- | ---------------------------------------------- |
| Move focus between windows                                      | `Super + arrows` (or `h j k l`)                |
| Move the window                                                 | `Super + Shift + arrows`                       |
| Workspace above / below (focus at the edge changes workspace)   | `Super + ↑ / ↓`, direct `Super + Ctrl + ↑ / ↓` |
| Send the window to the workspace above / below                  | `Super + Shift + Ctrl + ↑ / ↓`                 |
| Go to workspace _n_ / send the window there                     | `Super + 1..9` / `Super + Shift + 1..9`        |
| Focus the monitor left / right / above / below                  | `Super + Alt + arrows`                         |
| Send the window to the other monitor                            | `Super + Shift + Alt + arrows`                 |
| Close the window                                                | `Super + Q`                                    |
| Maximize / full screen                                          | `Super + M` / `Super + F11`                    |
| Floating window / tiling on-off                                 | `Super + G` / `Super + Y`                      |
| Swap windows / change orientation                               | `Super + X` / `Super + O`                      |
| Resize (grow / shrink)                                          | `Super + R` / `Super + Shift + R`              |
| Launcher / workspace overview                                   | `Super` / `Super + W`                          |
| Terminal                                                        | `Super + T`                                    |
| Turn the screen off (wakes on keyboard or mouse)                | `Super + Shift + O` (M)                            |
| Lock the screen / log out                                       | `Super + Esc` / `Super + Shift + Esc`          |

## TUIOS (in the terminal)

| Action                                                       | Shortcut                                            |
| ------------------------------------------------------------ | --------------------------------------------------- |
| Next / previous workspace                                    | `Ctrl + Tab` / `Ctrl + Shift + Tab` (D) |
| Split vertically / close the pane                            | `Ctrl + Alt + Enter` / `Ctrl + Alt + Shift + Enter` (D) |
| Pane left / right                                            | `Ctrl + Alt + ← / →` (D) |
| Session above / below                                        | `Ctrl + ↑ / ↓` (D) |
| Host above / below                                           | `Ctrl + Shift + ↑ / ↓` (D) |
| Detach (the session stays alive)                             | `Ctrl + Q` (D) |
| Workspace _n_ (stays in window mode)                         | `Alt + 1..9` |
| Window mode (keys drive TUIOS) / back to terminal mode       | `Alt + Esc` or prefix `Esc` / `Enter` or `i` |
| Prefix, then: new pane `c`, close pane `x`, help `?`         | `Ctrl + B`, or `Caps Lock` alone (D) |
| Prefix, then: workspace list `W`, rename workspace `w r`; prefix again closes the menu | `Ctrl + B`, or `Caps Lock` alone (D) |

## Firefox

| Action                                                       | Shortcut                                            |
| ------------------------------------------------------------ | --------------------------------------------------- |
| Next / previous tab (also between the halves of split view)  | `Ctrl + Tab` / `Ctrl + Shift + Tab`                 |
| Split view / separate                                        | `Ctrl + Alt + Enter` / `Ctrl + Alt + Shift + Enter` (M) |
| New tab / close tab                                          | `Ctrl + T` / `Ctrl + W`                             |
