---
status: accepted
---

# 0016 — Terminal text editor: Vim

- **Area:** terminal text editor

## Context

The editor was Helix, named in passing in [0006](0006-terminal.md) and
never decided in a record of its own. On `luna` it was the only editor
installed besides nano: `EDITOR`/`VISUAL=hx`, in the home and in the
system packages as a rescue editor, with `clipboard-provider =
"termcode"`, that is OSC 52 (**measured** by the home `nixos` session,
2026-12-24).

Two things changed:

- With the agents doing most of the work, the editor is opened less and
  less, only now and then.
- Helix's development looks stalled: no release since 25.07.1
  (2025-07-18), seventeen months (**declared**, upstream tags).

The criteria, in order:

1. **Copy and paste that flows** in the environment the other records
   fix: foot with TUIOS ([0012](0012-terminal-tuios.md)), sessions
   reached over SSH and over TUIOS links, OSC 52, COSMIC on Wayland
   ([0005](0005-cosmic.md)).
2. **Regular development**, measured.
3. A modal editor stays possible, not excluded up front.

One trap applies to every candidate. The TUIOS pane sees a Wayland proxy,
as Pi did in 0012: an editor that picks its clipboard by itself prefers
`wl-copy` when it finds it, and the copied text stays on the host instead
of reaching the client. Helix does exactly this, and falls back to OSC 52
only last (**declared**, `helix-view/src/clipboard.rs`). So whatever wins
has OSC 52 forced in its configuration. Pasting goes through the
terminal's own paste (bracketed paste) everywhere: reading the clipboard
over OSC 52 is refused or off by default for safety.

## Measurements

Counted on 2026-12-24 from the upstream repositories, default branch,
over the last twelve months (`git log --since=2025-12-24`; open PRs and
issues from GitHub): **measured** for the counts, **declared** for the
release dates, which are the upstream tags.

| Editor | Recent releases | Commits | Authors · who merges | Open PRs / issues |
|---|---|---|---|---|
| Helix | 25.07.1, 2025-07-18; none since | 717; none in Aug and Oct 2026, 5 in Sep | 185 · 2 | 683 / 1145 |
| Neovim | 0.13.0, 2026-12-09; 0.12.x patches in Jun, Jul, Aug, Oct, Dec | 4342 | 303 · 6 or more | 348 / 1690 |
| Vim | 9.2, 2026-02-14; a patch tag every day | 2510 | 345 · 1 (2506 of 2510) | 196 / 1626 |
| Kakoune | 2026.04.12, 2026.05.21; before them 2025.06.03 | 252 | 50 · 1 | 165 / 765 |
| micro | 2.0.15, 2025-12-31, 16 months after 2.0.14; then nightlies | 118 | 35 · a few | 203 / 710 |
| nano | 8.7.1, 9.0, 9.1, 9.2, 9.3, 9.4 (2026-12-17): about every two months | 386 | 5 · 1 | Savannah, not counted |
| Microsoft Edit | 2.0.0, 2026-04-28; 2.1.0, 2026-12-23 | 149 | 58 · 1 main | 27 / 127 |
| Fresh | 0.5.x, one every one or two weeks (161 tags in a year) | 7264, 5078 of them authored by an agent | 89 · 1 (6792 of 7264) | 78 / 316 |

How each handles the clipboard (**declared**, upstream documentation and
source):

| Editor | OSC 52 | What it needs |
|---|---|---|
| Helix | built in, copy only | `clipboard-provider = "termcode"` |
| Neovim | built in since 0.10; detection may fail in a multiplexer | `vim.g.clipboard = 'osc52'`, `clipboard=unnamedplus` |
| Vim | the bundled `osc52` package (9.2); it turns on only if the terminal's DA1 answer names OSC 52 | `g:osc52_force_avail` and `g:osc52_disable_paste`, `packadd! osc52`, `clipmethod=osc52` on `VimEnter`, `clipboard=unnamedplus` |
| micro | built in | `"clipboard": "terminal"` |
| Microsoft Edit | built in, on by default, copy only | nothing |
| Fresh | built in, on by default, beside the system clipboard | nothing; `use_system_clipboard: false` if the Wayland trap bites |
| nano | none; an example binding pipes the marked region to `printf` | a hand-written binding |
| Kakoune | none, no clipboard integration | hand-written hooks to the client's terminal |

What each costs on `luna` (**measured** by the home `nixos` session on
2026-12-24, home `nixos` `d300249`). Disk is from `nix path-info`; the
marginal cost is the closure minus what the system already holds, so it
may differ on deck and game. Memory is the PSS summed over the process
tree, in a 200×50 pty with the configuration installed and the file
open and unmodified, three runs each, spread under 5%: at rest, with no
large file and no long editing.

| Editor | Package / closure / marginal | Text file, 12 KB, after 5 s | `.nix` file, after 15 s |
|---|---|---|---|
| nano 9.3 | 2.6 / 53 / 0 MB (NixOS base) | 3.2 MB | 8.5 MB |
| Vim 9.2.1252 | 43.8 / 96 / 43.8 MB (runtime, docs, syntax) | 7.0 MB | 7.0 MB |
| micro 2.0.15 | 13.5 / 53 / 13.5 MB (one Go binary) | 18.2 MB | 18.2 MB |
| Fresh 0.5.11 | 45.3 / 259 / 45.3 MB | 70–73 MB | 70 MB |
| Helix 25.07.1 | 30 / 263 MB; about 215 MB alone, 184 MB of it grammars | 18.0 MB | 27 MB, with the `nil` language server it starts by itself |

Fresh's wrapper puts Python 3.14 (137 MB) on the `PATH`: already on
`luna`, not on a minimal host.

## Decision

**Vim, with OSC 52 forced; nano stays as the rescue editor.** Decided by
the custodian on 2026-12-25, after the trial of copy and paste on `luna`
and before the trial of use that was planned between Vim and micro: the
most minimal choice from several sides.

- **No key in common with TUIOS.** Vim works with letters, so none of
  the keys TUIOS takes from the pane, its defaults or ours, reaches into
  it (`:q` quits, Esc reaches the pane). The keys of
  [0008](0008-keyboard-shortcuts.md) stay as they are.
- **Light and everywhere.** 7 MB at rest (**measured**, in Measurements), present
  on most remote machines that are not NixOS, thirty years of a stable
  interface, a release line that moves every day.
- **Copy and paste passed** on `luna` from deck over the TUIOS link,
  once the `osc52` package was forced (see Consequences).
- **The cost is known:** a modal grammar for an editor opened now and
  then, and one person who merges upstream (see Revisit when).

The configuration is the common file
[`vim-common.vim`](../o3/vim-common.vim), the same at home and at work:
the flakes take it as an input and put it at the start of `~/.vimrc`,
host-local lines after it. Two parts:

- **Vim's defaults, `defaults.vim` loaded.** With a `~/.vimrc` Vim skips
  it, so the file loads it by hand (`unlet! skip_defaults_vim`, `source
  $VIMRUNTIME/defaults.vim`): Vim behaves as it does with no `vimrc`,
  syntax and filetype on, and the mouse is Vim's (`mouse=a`) while Vim
  runs. Decided by the custodian on 2026-12-25 after a trial (see
  Consequences); the mouse left to TUIOS is in Alternatives.
- **OSC 52, forced**, before anything else that touches the clipboard:

```vim
let g:osc52_force_avail = 1
let g:osc52_disable_paste = 1
packadd! osc52
autocmd VimEnter * ++once set clipmethod=osc52
set clipboard=unnamedplus
```

`EDITOR` and `VISUAL` are `vim`; nano, in the NixOS base, is the rescue
editor.

## Alternatives

- **Helix:** the editor until 2026-12-24. Dropped on development: no
  release in seventeen months, two people who merge, the largest backlog
  of the list. Its copy over OSC 52 worked here.
- **Neovim:** the strongest on regularity, with several maintainers and
  readable releases, and OSC 52 built in. Dropped in favour of Vim for
  this use: the editor is opened now and then, so what Neovim adds (Lua,
  LSP and treesitter built in) weighs little, and Vim is lighter and
  present on more remote machines. Its edge is that it does not hang on
  one person, as Vim does.
- **micro:** a finalist to the end, without modes: Ctrl+C and Ctrl+V as
  on the desktop, one model across layers
  ([0000](0000-human-centered-design.md)), one setting for OSC 52, and
  the cleanest copy and paste of the trial, its mouse selection its own.
  Dropped on 2026-12-25 before the trial of use: the desktop's keys are
  the ones TUIOS takes (Shift+Up and Shift+Down, a default; Ctrl+Up and
  Ctrl+Down, Ctrl+Shift+Up and Ctrl+Shift+Down, ours; Alt+Up and
  Alt+Down, Ctrl+P and Ctrl+B, defaults), and each answer was one more
  customization, in micro or in TUIOS. Its releases are also slow:
  16 months between 2.0.14 and 2.0.15.
- **Fresh:** a finalist in the first trial, dropped after it on
  2026-12-24. It passed copy and paste with nothing to configure, and
  its agentic development, with a large test suite, counted in its
  favour. But inside TUIOS it loses its exit and its palette (Ctrl+Q and
  Ctrl+P) and collides with the most keys (Shift+Up and Shift+Down,
  Ctrl+Up and Ctrl+Down, Ctrl+Shift+Up and Ctrl+Shift+Down, Ctrl+Alt
  with the arrows; **declared**, its default keymap); it weighs 70 MB at
  rest, builds from source at every update, and moves at a 0.x pace
  under one human maintainer. An IDE where an editor opened now and then
  is wanted.
- **Microsoft Edit:** minimal by design («a simple editor for simple
  needs»), without modes, OSC 52 on by default with nothing to
  configure, a smaller backlog (27 / 127) and releases a little more
  regular than micro's this year, but one main maintainer (**declared**,
  upstream; counts **measured**, as above). Compared with micro on
  2026-12-24 and dropped as a finalist, not tried on `luna`:
  - its keys cannot be rebound: its settings are four (indentation,
    trailing whitespace, scrolling past the end, file associations), so
    a collision with TUIOS (Ctrl+P, its «go to file»; Shift+Up and
    Shift+Down) can only be solved in TUIOS, by adding customizations
    here; micro rebinds in `bindings.json`;
  - it does not highlight `.nix` files, among about thirty languages,
    while here most files opened are NixOS configurations; micro does;
  - nixpkgs carries 2.0.0, one release behind.
- **The mouse left to TUIOS** (skipping `defaults.vim`, with `syntax
  on` and `filetype plugin indent on` by hand, home `nixos` `252f132`):
  the configuration from 2026-12-24 to 2026-12-25, chosen so that the
  mouse behaves the same in every pane. Dropped on 2026-12-25 after the
  trial in Consequences: inside Vim the wheel did nothing, and a
  selection over several lines was TUIOS's, screen cells, with the lines
  broken by the wrap or cut at the pane's width. Leaving the mouse to
  Vim costs nothing outside Vim, because TUIOS gets it back when Vim
  quits, and it is Vim's default, so one line less to keep by hand.
- **Kakoune:** modal, regular releases this year, but one maintainer and
  no clipboard integration: OSC 52 needs hand-written hooks.
- **nano:** regular releases, but one maintainer and no OSC 52 beyond a
  hand-written binding for the marked region. Kept only as the rescue
  editor.

## Consequences

- **Vim has no entry in the application library.** Vim and GVim are
  hidden by the rule of [0005](0005-cosmic.md), graphical applications
  only: Vim opens in a TUIOS pane, and GVim does not exist in a build
  without a GUI.
- **The home `nixos` applies the trial on `luna`** (home `nixos`
  `d300249`, home switched, **measured** by the home `nixos` session on
  2026-12-24):
  - Helix leaves the home; it leaves the system packages in the
    repository, and the system at the next rebuild of `luna`;
  - `EDITOR`/`VISUAL` point to micro, confirmed by the custodian;
  - micro 2.0.15 with `"clipboard": "terminal"`;
  - Vim 9.2.1252, the standard build, which has `+clipboard_provider`.
    Its documentation's `set clipmethod+=osc52` gives
    `wayland,x11,osc52`, the Wayland trap again: OSC 52 is set alone,
    `clipmethod=osc52`, checked headless;
  - Fresh 0.5.11 with no configuration. It is not in the binary cache
    (`cache.nixos.org` answers 404): `luna` built it from source in about
    ten minutes, tests included, a cost that comes back at every update
    and on every host.

  All three are declared until each passes the trial.
- **micro passes** (**measured** by the custodian, 2026-12-24): from
  deck over the TUIOS link to `luna`, micro in a pane of a `luna`
  session. Copy from micro reached deck's clipboard and pasted outside
  TUIOS; deck's clipboard pasted into micro with Ctrl+Shift+V, and
  micro showed «Pasted clipboard». The path is the TUIOS link, the
  one 0012 leaves untested for Pi, not SSH from norvegia.
- **Ctrl+Q collided, and TUIOS gave it up.** micro and Fresh quit with
  Ctrl+Q by default (**declared**, their default keymaps), and TUIOS took
  it first to detach the client, a gesture of
  [0008](0008-keyboard-shortcuts.md) declared in
  [`tuios-common.toml`](../o3/tuios-common.toml) (**measured** with
  micro: the client detached and micro stayed open). The custodian
  dropped TUIOS's Ctrl+Q whatever editor wins, back to TUIOS's default,
  the prefix then `d`; the reasons are in 0008.
- **Vim passes, after a fix** (**measured** by the custodian, 2026-12-24,
  the same path as micro). At first `y` did not reach deck: the `osc52`
  package turns on only if the terminal's DA1 answer names OSC 52, and
  behind TUIOS it does not, so Vim fell back to its own register without
  a word (the documentation warns of it for tmux); no OSC 52 sequence
  left Vim (**measured** in a pty by the home `nixos` session). Home
  `nixos` `52de9c5` sets `g:osc52_force_avail = 1` and
  `g:osc52_disable_paste = 1` before `packadd! osc52`: the second keeps
  `p` from waiting for an OSC 52 answer, so `p` stays internal and deck
  pastes with Ctrl+Shift+V. Then the copy reached deck. With a `~/.vimrc`
  Vim does not load `defaults.vim`, so the mouse stays off and a mouse
  selection is TUIOS's: screen cells, with lines broken by the wrap or
  cut at the pane's width. In micro the mouse is micro's.
- **Fresh passes with no configuration** (**measured** by the custodian,
  2026-12-24, the same path). Copy with Shift+arrows or the mouse and
  Ctrl+C reached deck's browser, with the defaults (`use_osc52` and
  `use_system_clipboard` both on); turning the system clipboard off was
  not needed. Ctrl+Shift+V pasted into it. Fresh has no modes by
  default (its vi mode is an experimental plugin, off). Its interface
  and command names follow the system language: the palette knows
  «Esci», not `quit`, so a command read in an English guide is not
  found. Inside TUIOS it loses both its exit, Ctrl+Q (above), and its
  palette, Ctrl+P, which is TUIOS's own command palette by default: the
  custodian met TUIOS's palette instead, and left Fresh only from the
  mouse, File then «Esci».
- **What TUIOS keeps from the pane** (**measured**, `tuios keybinds
  doctor` on `luna` by the home `nixos` session), as far as the editors
  are concerned:
  - Ctrl+Q, detach, ours (dropped above); Ctrl+P, the command palette,
    Ctrl+B, the prefix, and Alt+Space, the launcher, all TUIOS's
    defaults. The doctor names Ctrl+P's known clashes: completion in Vim
    and Neovim, history back in fish;
  - Shift+Up and Shift+Down scroll TUIOS's scrollback (a default): in
    micro and Fresh a selection over several lines with them does not
    reach the editor, while Shift+Left and Shift+Right do. To be checked
    in use;
  - Ctrl+Shift+V, Super+V and the middle button are TUIOS's paste from
    the host clipboard: TUIOS pastes, not foot nor the editor, which is
    why pasting works the same in all three.

  Summing up: the copy works in all three, micro at once, Vim after the
  fix, Fresh with nothing to set; keys lost to TUIOS: micro Ctrl+Q, Fresh
  Ctrl+Q and Ctrl+P, Vim none (`:q`, and Esc reaches the pane). SSH from
  norvegia is untried. With Vim, Ctrl+P costs only its completion in
  insert mode, which Ctrl+N still offers.
- **The mouse goes to Vim** (**measured** by the custodian on
  2026-12-25, `:set mouse=a` in a Vim in a TUIOS pane on `luna`): the
  wheel scrolls the file; a drag over several lines makes a Visual
  selection that follows the text, and `y` sends it to deck's clipboard;
  in a pane as wide as the screen a click near the right edge lands
  where it is made; after `:q` TUIOS's own mouse selection works again
  in the shell. A drag with Shift held makes TUIOS select anyway, but
  across the whole screen, other panes and the sidebar included: not a
  gesture to use. The common file then gives, in a pty with
  `TERM=xterm-256color` (**measured** by the agent, Vim 9.2.1252):
  `mouse=a`, `ttymouse=sgr`, which reports clicks beyond column 223,
  `clipmethod=osc52`, `clipboard=unnamedplus`, syntax on, filetype
  `nix` on a `.nix` file. `defaults.vim` sets `mouse=a` only when the
  terminal's name contains `xterm`, `mouse=nvi` otherwise (**declared**,
  `defaults.vim`).
- **The sheets.** Vim's clipboard lines and `EDITOR`/`VISUAL` are in
  [the customizations](../o3/customizations.md), declared. Vim
  adds no shortcut: the legend does not change.
- **The home `nixos` keeps Vim and drops micro and Fresh**, with their
  configurations; `EDITOR`/`VISUAL` go from micro to vim (home `nixos`
  `f9f956e`, home switched and `luna` rebuilt, **measured** by the home
  `nixos` session on 2026-12-25). Helix is out of `luna`'s system too;
  deck and game follow at their next alignment. A TUIOS daemon started
  before the change keeps the old `EDITOR` until it restarts: fish
  shells correct it, a program started outside fish inherits it.
- **The common file.** Home `nixos` `252f132` adds syntax and filetype
  to the `~/.vimrc` it writes; on 2026-12-25 the custodian made the
  `vimrc` canonical here, then moved it to `defaults.vim` and the mouse
  to Vim, in [`vim-common.vim`](../o3/vim-common.vim),
  as TUIOS's is in [`tuios-common.toml`](../o3/tuios-common.toml). The
  home and work flakes take it from the `sdr` input.
- The work configuration follows, or declares where it diverges.

## Revisit when

- Helix releases regularly again, or more people can merge.
- Fresh reaches 1.0 or a second maintainer who merges.
- Vim's development slows, or its one committer steps back: Neovim is
  the modal editor ready behind it.
- The editor is opened often again: then a modal grammar learned by
  habit weighs less, and so does micro's ease.
- TUIOS stops passing mouse events to the pane, or a Vim selection by
  mouse stops reaching the client.
- TUIOS stops forwarding OSC 52, or a standard way to read the clipboard
  arrives.

Connections:

- [0005 — COSMIC desktop](0005-cosmic.md)
- [0008 — Keyboard shortcuts](0008-keyboard-shortcuts.md)
- [Vim common configuration](../o3/vim-common.vim)
- [TUIOS common configuration](../o3/tuios-common.toml)
- [0012 — Terminal: foot with TUIOS](0012-terminal-tuios.md)
- [0006 — Terminal: foot with herdr](0006-terminal.md)
- [0000 — Human-centered design as the criterion](0000-human-centered-design.md)
- [Customizations](../o3/customizations.md)
