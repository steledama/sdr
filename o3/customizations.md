---
cycle: runtime
---

# Customizations

The shopping list: every non-default setting that a record motivates,
grouped by program. Host-local preferences (tiling gaps, active hint,
density, dock, terminal font or scrollback) stay out. Each line is a cost
that every machine pays, so a new customization has to be worth it (see
[0008](../kb/0008-keyboard-shortcuts.md) for the three kinds).

- **Manual (M):** a checklist to redo by hand on every machine or profile.
- **Declared (D):** a check that the NixOS configuration still matches.

Defaults are not listed, even those a record keeps on purpose, such as
COSMIC's vertical workspaces ([0005](../kb/0005-cosmic.md)): they cost
nothing.

## COSMIC — 3, all manual

| Customization                                        | Kind | Where                             | Record                                         |
| ---------------------------------------------------- | ---- | --------------------------------- | ---------------------------------------------- |
| Panel vertical on the left, workspaces in the middle | M    | COSMIC Settings, panel           | [0005](../kb/0005-cosmic.md)                   |
| foot as the default terminal                         | M    | COSMIC Settings, default apps    | [0005](../kb/0005-cosmic.md)                   |
| `Super + Shift + O` turns the screen off             | M    | COSMIC Settings, custom shortcut | [0008](../kb/0008-keyboard-shortcuts.md)        |

The screen-off command needs `wlopm`, which is declared.

## herdr — 6, all declared

herdr stays while a collaborator still uses it
([0012](../kb/0012-terminal-tuios.md)); its keys have moved to TUIOS, and
these lines go when herdr does.

| Customization                                                 | Kind | Record                                          |
| ------------------------------------------------------------- | ---- | ----------------------------------------------- |
| Theme `terminal` with three overrides (selection, active tab, inactive tabs) | D | [0006](../kb/0006-terminal.md)        |
| `Ctrl + Tab` / `Ctrl + Shift + Tab` for tabs                  | D    | [0008](../kb/0008-keyboard-shortcuts.md)        |
| `Ctrl + Alt + Enter` / `Ctrl + Alt + Shift + Enter` split and close | D | [0008](../kb/0008-keyboard-shortcuts.md)        |
| `Ctrl + Alt + ← / →` between panes                            | D    | [0008](../kb/0008-keyboard-shortcuts.md)        |
| `Ctrl + ↑ / ↓` between workspaces                             | D    | [0008](../kb/0008-keyboard-shortcuts.md)        |
| `Ctrl + Q` detaches                                           | D    | [0008](../kb/0008-keyboard-shortcuts.md)        |

## TUIOS — 7, all declared

All in the common file [`tuios-common.toml`](tuios-common.toml), which the
flakes install read-only in `~/.config/tuios/config.d/`; `config.toml`
stays mutable for host-local settings and wins.

| Customization                                                 | Kind | Record                                          |
| ------------------------------------------------------------- | ---- | ----------------------------------------------- |
| Tiled daemon at startup, sidebar on the left (sessions, git of the active pane's repository, agents; active row as a pill; no marquee), window buttons on the right, notifications for 6 s | D | [0012](../kb/0012-terminal-tuios.md) |
| `Ctrl + Tab` / `Ctrl + Shift + Tab` for workspaces            | D    | [0008](../kb/0008-keyboard-shortcuts.md)        |
| `Ctrl + Alt + Enter` / `Ctrl + Alt + Shift + Enter` split and close | D | [0008](../kb/0008-keyboard-shortcuts.md)        |
| `Ctrl + Alt + ← / →` between panes                            | D    | [0008](../kb/0008-keyboard-shortcuts.md)        |
| `Ctrl + ↑ / ↓` between sessions                               | D    | [0008](../kb/0008-keyboard-shortcuts.md)        |
| `Ctrl + Shift + ↑ / ↓` between hosts                          | D    | [0008](../kb/0008-keyboard-shortcuts.md)        |
| `Ctrl + Q` detaches                                           | D    | [0008](../kb/0008-keyboard-shortcuts.md)        |

## Keyboard — 1, declared

| Customization                                                | Kind | Where                       | Record                                   |
| ------------------------------------------------------------ | ---- | --------------------------- | ---------------------------------------- |
| Caps Lock: alone sends `Ctrl + B`, the multiplexers' prefix; held acts as `Ctrl` | D | keyd, on every machine | [0008](../kb/0008-keyboard-shortcuts.md) |

## Chromium — 3 manual, 2 declared

| Customization                                                       | Kind | Where                     | Record                                          |
| ------------------------------------------------------------------- | ---- | ------------------------- | ----------------------------------------------- |
| Widevine: package override and unfree exception                     | D    | NixOS configuration       | [0013](../kb/0013-chromium.md)                  |
| Chromium as the default browser                                     | D    | NixOS configuration       | [0013](../kb/0013-chromium.md)                  |
| Telemetry off, checked                                              | M    | Chromium settings, per profile | [0013](../kb/0013-chromium.md)             |
| Bitwarden extension, signed in to the home or work vault            | M    | Extension, per profile    | [0010](../kb/0010-secrets-bitwarden.md)         |
| Floccus syncs the bookmarks through Google Drive; browser sync off  | M    | Extension, per profile    | [0014](../kb/0014-bookmarks-floccus.md)         |

Chromium's keys stay at their defaults. Firefox's two manual keys for split
view and its declared telemetry policy left with Firefox
([0007](../kb/0007-firefox.md)).

## Totals

6 manual, 16 declared.
