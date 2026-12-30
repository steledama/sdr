---
cycle: runtime
---

# Customizations

The shopping list: every non-default setting that a record motivates,
grouped by program. Host-local preferences stay out: COSMIC's beyond the
lines below (tiling, theme, clock, panel size and applets, keyboard
layout, wallpaper), and the terminal's font or scrollback. Each line is a cost
that every machine pays, so a new customization has to be worth it (see
[0008](../kb/0008-keyboard-shortcuts.md) for the three kinds).

- **Manual (M):** a checklist to redo by hand on every machine or profile.
- **Declared (D):** a check that the NixOS configuration still matches.

Defaults are not listed, even those a record keeps on purpose, such as
COSMIC's vertical workspaces ([0005](../kb/0005-cosmic.md)): they cost
nothing.

## COSMIC — 1 manual, 6 declared

| Customization                                                          | Kind | Where                             | Record                                   |
| ---------------------------------------------------------------------- | ---- | --------------------------------- | ---------------------------------------- |
| Panel on the left, as a guideline, with the workspace widget           | M    | COSMIC Settings, panel            | [0005](../kb/0005-cosmic.md)             |
| `Super + Enter` opens foot                                             | D    | Home Manager, `share/cosmic`      | [0008](../kb/0008-keyboard-shortcuts.md) |
| `Super + Shift + O` turns the screen off                               | D    | Home Manager, `share/cosmic`      | [0008](../kb/0008-keyboard-shortcuts.md) |
| Application library: graphical apps only; terminal entries and entries without their program are hidden, and foot's Client and Server are removed from the system path | D | Home Manager, `~/.local/share/applications` | [0005](../kb/0005-cosmic.md) |
| Media Player reads AC3 audio and XviD video: a launcher adds `gst-libav` | D | Home Manager, `cosmic-player` | [0005](../kb/0005-cosmic.md) |
| PDF opens in Document Reader; TIFF, WebP and AVIF in Viewer | D | Home Manager, `mimeapps.list` | [0005](../kb/0005-cosmic.md) |
| COSMIC's terminal left out of the system packages | D | NixOS configuration | [0005](../kb/0005-cosmic.md) |

The two shortcuts are COSMIC defaults in the Home Manager profile, next
to copies of COSMIC's own default files; Settings can still override them.
The screen-off command needs `wlopm`, declared with them. Tiling, look,
clock and the panel's fixed places left the sheet on 2026-12-16, with
their declaration in `nixos` ([0005](../kb/0005-cosmic.md),
Alternatives).

## TUIOS — 5, all declared

All in the common file [`tuios-common.toml`](tuios-common.toml), which the
flakes install read-only in `~/.config/tuios/config.d/`; `config.toml`
stays mutable for host-local settings and wins. herdr's theme and six
declared keys left with herdr ([0006](../kb/0006-terminal.md)); its keys
live on here.

| Customization                                                 | Kind | Record                                          |
| ------------------------------------------------------------- | ---- | ----------------------------------------------- |
| Tiled daemon at startup, sidebar on the left (sessions, git of the active pane's repository, agents; active row as a pill; no marquee), window buttons on the right, notifications for 6 s | D | [0012](../kb/0012-terminal-tuios.md) |
| Fixed pane names, `<dir>@<host>` (such as `sdr@luna`), from an `after-new-window` hook; the agents' start hint no longer asks them to name their pane (`agents.name_hint = "off"`) | D | [0012](../kb/0012-terminal-tuios.md) |
| `Ctrl + Tab` / `Ctrl + Shift + Tab` for workspaces            | D    | [0008](../kb/0008-keyboard-shortcuts.md)        |
| `Ctrl + ↑ / ↓` between sessions                               | D    | [0008](../kb/0008-keyboard-shortcuts.md)        |
| `Ctrl + Shift + ↑ / ↓` between hosts                          | D    | [0008](../kb/0008-keyboard-shortcuts.md)        |

## Shell — 4, all declared

bash ([0017](../kb/0017-shell.md)); fzf, zoxide and direnv keep their own
integrations, not listed.

| Customization                                                | Kind | Where                       | Record                                   |
| ------------------------------------------------------------ | ---- | --------------------------- | ---------------------------------------- |
| Prompt: `PS1` with `[nix-shell] user@host dir`, Catppuccin colours, `PROMPT_DIRTRIM=2`, and git's `git-prompt.sh` (dirty, stash, untracked, upstream, colour hints) | D | Home Manager | [0017](../kb/0017-shell.md) |
| NixOS's default aliases (`l`, `ll`, `ls`) emptied            | D    | NixOS configuration         | [0017](../kb/0017-shell.md)              |
| `ngc`, the only alias: deletes every past generation of home and system, rollback included, and rewrites the boot menu | D | Home Manager | [0017](../kb/0017-shell.md) |
| Flow control off (`stty -ixon`): `Ctrl + S` and `Ctrl + Q` reach the programs | D | Home Manager | [0017](../kb/0017-shell.md) |

## Keyboard — 1, declared

| Customization                                                | Kind | Where                       | Record                                   |
| ------------------------------------------------------------ | ---- | --------------------------- | ---------------------------------------- |
| Caps Lock: alone sends `Ctrl + B`, the multiplexers' prefix; held acts as `Ctrl` | D | keyd, on every machine | [0008](../kb/0008-keyboard-shortcuts.md) |

## Vim — 2, declared

The `vimrc` lines are in the common file [`vim-common.vim`](vim-common.vim),
which the flakes put at the start of `~/.vimrc`. It also loads
`defaults.vim`, which a `vimrc` would skip: that is Vim's default, mouse
included, so it is not listed.

| Customization                                                | Kind | Where                       | Record                                   |
| ------------------------------------------------------------ | ---- | --------------------------- | ---------------------------------------- |
| Clipboard over OSC 52, forced: `osc52_force_avail`, `osc52_disable_paste`, `packadd! osc52`, `clipmethod=osc52`, `clipboard=unnamedplus` | D | `vim-common.vim` | [0016](../kb/0016-terminal-editor.md) |
| `EDITOR` and `VISUAL` are `vim`                              | D    | Home Manager                | [0016](../kb/0016-terminal-editor.md)    |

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

## WireGuard — 1, declared

| Customization                                                       | Kind | Where                     | Record                                          |
| ------------------------------------------------------------------- | ---- | ------------------------- | ----------------------------------------------- |
| A preshared key per peer, on top of X25519; its value in the vault  | D    | NixOS configuration       | [0015](../kb/0015-vpn-preshared-key.md)         |

## Totals

4 manual, 21 declared.
