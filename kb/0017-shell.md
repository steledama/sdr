---
status: proposed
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

Today bash is still the login shell, for POSIX and SSH, and its
interactive start launches fish (`modules/system/shell.nix`). fish carries
`foreign-env` for NixOS's environment, a few abbreviations (`gs`, `gp`,
`gl`, `nrs`, `hms`, `ngc`), a git prompt with Catppuccin colours, and its
man-page completions are off because fish 4.8 broke them in Home Manager.
fzf, zoxide and direnv are set apart, for any shell.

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
by the custodian on 2026-12-25, to pass a trial on `luna` first, as Vim
did ([0016](0016-terminal-editor.md)).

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
- **No aliases.** The trial starts from zero: none of fish's
  abbreviations becomes an alias, because the custodian does not miss
  them (**declared**, 2026-12-25). One comes back only if the trial
  shows it is missed.
- **The trial:** the home `nixos` prepares bash on `luna` with fish still
  installed, as a net. Once it passes, this record is accepted, and fish
  and the bridge leave the home and the work configurations.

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
  stays with fzf on `Ctrl + R`.
- The keys of [0008](0008-keyboard-shortcuts.md) that name fish's
  `Alt + Left` and `Alt + Right` change once the trial passes: readline
  does not bind them, so TUIOS's Alt with the arrows costs nothing in the
  pane.
- Once declared, the prompt enters the
  [customizations sheet](../o3/customizations.md) as a declared line.

## Revisit when

- The trial on `luna` shows a daily cost that the prompt and fzf do not
  cover.
- Autosuggestions or highlighting become needed again: then zsh or fish
  return to the table, in that order.
- bash's prompt needs something `git-prompt.sh` cannot give.

Connections:

- [0008 — Keyboard shortcuts](0008-keyboard-shortcuts.md)
- [0016 — Terminal text editor: Vim](0016-terminal-editor.md)
- [0012 — Terminal: foot with TUIOS](0012-terminal-tuios.md)
- [0010 — Secrets: Bitwarden](0010-secrets-bitwarden.md)
- [Customizations](../o3/customizations.md)
