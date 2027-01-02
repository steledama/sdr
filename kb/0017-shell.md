---
status: accepted
---

# 0017 — Shell: bash

- **Area:** shell

## Context

The shell sits under the terminal and the multiplexer
([0012](0012-terminal-tuios.md)) and under most of the keys
([0008](0008-keyboard-shortcuts.md)), and it was never decided in a
record. It has a history, rebuilt after the fact from the custodian's
memory (**declared**) and from the configuration as it stands
(**measured**, the home `nixos`, 2026-12-25):

1. **bash**, the starting point.
2. **zsh**, with starship for the prompt, as the comment that survives in
   the home's `shell.nix` says ("switch to zsh.nix + starship.nix if
   needed").
3. **fish**, chosen because it put the prompt's customization in one
   package with the shell: autosuggestions, syntax highlighting and
   completions with no plugins, and a prompt written as a fish function.

Until 2026-12-25 bash was the login shell, for POSIX and SSH, and its
interactive start launched fish (`modules/system/shell.nix`). fish carried
`foreign-env` for NixOS's environment, a few abbreviations (`gs`, `gp`,
`gl`, `nrs`, `hms`, `ngc`), a git prompt with Catppuccin colours, and its
man-page completions were off because fish 4.8 broke them in Home
Manager. fzf, zoxide and direnv were set apart, for any shell.

What changed is use (**declared**, the custodian, 2026-12-25):

- abbreviations and autosuggestions are used less and less, as the agents
  do more of the typing;
- the incompatibility weighs: scripts, pasted commands and documentation
  speak bash, and the custodian often moves from one shell to the other
  to get something done, the Bitwarden CLI ([0010](0010-secrets-bitwarden.md))
  among them;
- the extra configuration (the bridge, `foreign-env`, the fish prompt) is
  a cost paid on every host.

The criteria, in order: one language for the shell and the scripts; the
least configuration; the prompt kept as it reads today.

## Decision

**bash, with a very basic configuration and the prompt kept.** Proposed
by the custodian on 2026-12-25 and confirmed the same day, after the
first look at the trial on `luna`, as Vim was
([0016](0016-terminal-editor.md)): no way back.

- **The prompt stays, without a program for it.** It reads
  `[nix-shell] user@host directory <git status>> `, in the same
  Catppuccin colours. In bash it is `PS1` with `PROMPT_DIRTRIM` for the
  short directory, and `git-prompt.sh`, the prompt script that ships with
  git: fish's own git prompt was born as its translation, with the same
  options (dirty, staged, stash, untracked, upstream, colour hints). Its
  symbols differ (`*` `+` `$` `%` `<` `>` instead of `✗` `✓` `⚑` `?`
  `↑` `↓`), which the custodian accepts.
- **The tools around the shell stay:** fzf (`Ctrl + R`, `Ctrl + T`,
  `Alt + C`), zoxide and direnv with nix-direnv work in bash as they do
  in fish.
- **What fish adds goes:** the bridge from bash, `foreign-env`, the fish
  prompt and its colours.
- **One alias, `ngc`.** NixOS's default aliases (`l`, `ll`,
  `ls --color=tty`, from `environment.shellAliases`) are emptied, and
  fish's abbreviations do not become aliases: the custodian does not miss
  them (**declared**, 2026-12-25). One comes back only if it is missed;
  `ls` without colour is the one to watch. `ngc` was missed after two
  days and is back as it was (**declared**, the custodian, 2026-12-27):
  `nix-collect-garbage -d && sudo nix-collect-garbage -d && sudo
  /run/current-system/bin/switch-to-configuration boot`. It deletes every
  past generation of home and system and rewrites the boot menu. The
  custodian prefers the radical cleanup, knowing that it gives up the
  rollback.
- **Flow control off** (`stty -ixon`), which fish did on its own, so that
  `Ctrl + S` and `Ctrl + Q` reach the programs instead of freezing the
  terminal.
- **The trial and its outcome:** the home `nixos` prepared bash on `luna`
  (`nixos` commit 3e263c9), with fish still installed. In a new
  interactive bash the prompt reads `stele@luna ~/sdr (main =)> ` in a
  repository and `stele@luna /tmp> ` outside, in the Catppuccin colours;
  fzf answers on `Ctrl + R` and `Ctrl + T`, zoxide and direnv hook the
  prompt, `EDITOR`/`VISUAL` are `vim` and `COLORTERM` is `truecolor`;
  after the rebuild `/etc/bashrc` no longer launches fish (**measured**
  on `luna`, 2026-12-25). Confirmed, fish, `foreign-env`, the bridge and
  NixOS's aliases left the home `nixos` (commit 27eafc8, with
  `environment.shellAliases = mkForce {}`): after the rebuild of `luna`
  a new interactive bash has no alias and no `fish` is on the path
  (**measured**, 2026-12-25); `ngc` came back later, with commit
  c93c2a3. The three home hosts are on bash (**declared**, home `nixos`,
  alignment with these records); the work `nixos` takes the same change.

## Alternatives

- **fish** (until this record): kept for its defaults, autosuggestions,
  highlighting and completions with no plugins, and the prompt in one
  package. Left because those defaults are used less and less, while
  being outside POSIX is paid every day: two languages, a bridge from
  bash, `foreign-env`, and moving between shells (**declared**, the
  custodian).
- **zsh, with or without a framework:** a middle way, POSIX-like, with
  plugins for what fish does alone. Left once for fish, because fish put
  the prompt's customization in one package with the shell (**declared**,
  the custodian); not taken back now, because the gain over bash is the
  plugins this record no longer wants.
- **ble.sh, for highlighting inside bash:** not installed. It replaces
  readline, and nixpkgs has only a development version of it
  (**declared**, the home `nixos`, 2026-12-27).
- **starship for the prompt:** one program and a TOML file, the same
  prompt in any shell, symbols included. Not taken: it is one more
  package and one more configuration, the weight this record removes,
  and `git-prompt.sh` already ships with git.
- **oh-my-posh, liquidprompt, powerline-go:** heavier or slower prompts,
  with no gain here.

## Consequences

- Scripts, pasted commands, the documentation and the interactive shell
  speak one language; the Bitwarden CLI and the NixOS scripts no longer
  need a change of shell.
- Typing loses fish's autosuggestions and highlighting; history search
  stays with fzf on `Ctrl + R`. The custodian noticed the missing
  highlighting and stays on bash all the same (**declared**, 2026-12-27).
- `ngc` leaves no earlier generation to roll back to, of home or system: the
  rollback of [0004](0004-nixos.md) holds until it is run. It stays radical
  (the custodian, 2027-01-02).
- TUIOS's Alt with the arrows costs less than it did: in fish `Alt + Left`
  and `Alt + Right` walked the directory history, while readline binds
  them to the jump by word, which `Ctrl + Left` and `Ctrl + Right` do too
  (**measured** on `luna`, bash 5.3, 2026-12-29;
  [0008](0008-keyboard-shortcuts.md)).
- The prompt, the emptied aliases, `ngc` and flow control off are declared
  lines of the
  [customizations sheet](../o3/customizations.md).

## Revisit when

- Daily use shows a cost that the prompt and fzf do not cover.
- Autosuggestions or highlighting become needed again, more than the
  absence noticed on 2026-12-27: then zsh or fish
  return to the table, in that order.
- bash's prompt needs something `git-prompt.sh` cannot give.

Connections:

- [0008 — Keyboard shortcuts](0008-keyboard-shortcuts.md)
- [0016 — Terminal text editor: Vim](0016-terminal-editor.md)
- [0012 — Terminal: foot with TUIOS](0012-terminal-tuios.md)
- [0010 — Secrets: Bitwarden](0010-secrets-bitwarden.md)
- [0004 — NixOS, with flakes and Home Manager](0004-nixos.md)
- [Customizations](../o3/customizations.md)
