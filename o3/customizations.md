---
cycle: runtime
---

# Customizations

The shopping list: every non-default setting that a record motivates,
grouped by program. Host-local preferences stay out: GNOME's beyond the
lines below (theme, clock, keyboard layout, suspend timings, wallpaper), and the terminal's font or scrollback. Each line is a cost
that every machine pays, so a new customization has to be worth it (see
[0008](../kb/0008-keyboard-shortcuts.md) for the three kinds).

- **Manual (M):** a checklist to redo by hand on every machine or profile.
- **Declared (D):** a check that the NixOS configuration still matches.

Defaults are not listed, even those a record keeps on purpose, such as
GNOME's half-screen keys ([0008](../kb/0008-keyboard-shortcuts.md)): they
cost nothing.

## GNOME — 9, all declared

| Customization | Kind | Where | Record |
| --- | ---- | ----- | ------ |
| `Ctrl + Super + ← / →` change workspace, beside GNOME's own keys | D | system module, dconf | [0008](../kb/0008-keyboard-shortcuts.md) |
| `Alt + Tab` goes by window; `Super + Tab` stays on the applications | D | system module, dconf | [0008](../kb/0008-keyboard-shortcuts.md) |
| `Super + D` shows the desktop | D | system module, dconf | [0008](../kb/0008-keyboard-shortcuts.md) |
| `Super + E` opens the file manager | D | system module, dconf | [0008](../kb/0008-keyboard-shortcuts.md) |
| `Super + I` opens the settings | D | system module, dconf | [0008](../kb/0008-keyboard-shortcuts.md) |
| Order of the dash: file manager, browser, terminal, for `Super + 1`, `2`, `3` | D | system module, dconf | [0008](../kb/0008-keyboard-shortcuts.md) |
| «Log Out» always shown in the menu | D | system module, dconf | [0019](../kb/0019-gnome.md) |
| Only the chosen applications of GNOME, without its terminal | D | system module | [0019](../kb/0019-gnome.md) |
| Application library: graphical apps only; terminal entries and entries without their program are hidden, and foot's Client and Server are removed from the system path | D | Home Manager, `~/.local/share/applications` | [0019](../kb/0019-gnome.md) |

The keys and the dash are defaults in a dconf database under the user's own;
Settings can still override them. COSMIC's two manual and five declared
lines left with it on 2027-01-02 ([0005](../kb/0005-cosmic.md)).

## foot — 1, declared

| Customization | Kind | Where | Record |
| --- | ---- | ----- | ------ |
| Title bar in the terminal's dark background, white buttons: `[csd]` `color=ff242424`, `button-color=ffffffff` | D | Home Manager, `foot.ini` | [0012](../kb/0012-terminal-tuios.md) |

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

## Chromium — 14 manual, 1 declared

The manual lines are the checklist for a new profile, personal or work, to go
through in order on every host, at home and at work; the Italian names are
those of the interface.

| Customization | Kind | Where | Record |
| --- | ---- | ----- | ------ |
| Widevine: package override and unfree exception | D | NixOS configuration | [0013](../kb/0013-chromium.md) |
| Allow Chromium sign-in («Consenti l'accesso a Chromium»): off | M | Settings | [0013](../kb/0013-chromium.md) |
| Offer to save passwords and passkeys («Chiedi di salvare password e passkey»), Sign in automatically («Accedi automaticamente»): off; the automatic passkeys then disappear from the page | M | Settings, password manager | [0013](../kb/0013-chromium.md) |
| Save and fill addresses («Salva e compila gli indirizzi»), Save and fill payment methods («Salva e compila i metodi di pagamento»), Allow sites to check if you have payment methods saved («Consenti ai siti di controllare se hai metodi di pagamento salvati»): off | M | Settings, autofill | [0013](../kb/0013-chromium.md) |
| Improve search suggestions («Migliora i suggerimenti di ricerca»): off | M | Settings, Google services («Servizi Google») | [0013](../kb/0013-chromium.md) |
| Telemetry off, checked; Help improve security on the web for everyone («Contribuisci ad aumentare la sicurezza sul web per tutti gli utenti»): off | M | Settings, privacy | [0013](../kb/0013-chromium.md) |
| Don't allow sites to send notifications («Non consentire ai siti di inviare notifiche»), with an exception for a site that needs them | M | `chrome://settings/content/notifications` | [0013](../kb/0013-chromium.md) |
| On startup, Continue where you left off («Continua dal punto in cui avevi interrotto») | M | Settings, on startup | [0013](../kb/0013-chromium.md) |
| Ask where to save each file before downloading («Chiedi dove salvare il file prima di scaricarlo»): on | M | Settings, downloads | [0013](../kb/0013-chromium.md) |
| Bookmarks bar always shown («Mostra barra dei preferiti»), without tab groups («Mostra gruppi di schede nella barra dei preferiti») | M | Settings, appearance | [0013](../kb/0013-chromium.md) |
| Toolbar: Home, Forward and split view on; new Incognito window, History and Downloads on, in this order; the other buttons off; Bitwarden, then Floccus pinned | M | Customize your toolbar; extensions menu | [0013](../kb/0013-chromium.md) |
| Colors: grey for the personal profile, blue `#8cabe4`, the first color after the grey, for the work one; mode: Device («Dispositivo») | M | Customize panel | [0013](../kb/0013-chromium.md) |
| `Ctrl + Tab` goes to the last tab used: Switch between two most recently used tabs with Ctrl+Tab («Passa tra le due schede utilizzate più di recente con Ctrl+Tab»), on | M | Settings, appearance | [0008](../kb/0008-keyboard-shortcuts.md) |
| Bitwarden extension, signed in to the home or work vault | M | Extension | [0010](../kb/0010-secrets-bitwarden.md) |
| Floccus syncs the bookmarks through Google Drive; browser sync off | M | Extension | [0014](../kb/0014-bookmarks-floccus.md) |

Chromium's other keys stay at their defaults. Firefox's two manual keys for split view and its
declared telemetry policy left with Firefox ([0007](../kb/0007-firefox.md)).

## WireGuard — 1, declared

| Customization                                                       | Kind | Where                     | Record                                          |
| ------------------------------------------------------------------- | ---- | ------------------------- | ----------------------------------------------- |
| A preshared key per peer, on top of X25519; its value in the vault  | D    | NixOS configuration       | [0015](../kb/0015-vpn-preshared-key.md)         |

## Totals

14 manual, 24 declared.
