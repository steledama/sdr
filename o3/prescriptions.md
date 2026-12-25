# Prescriptions

What the records ask of the machines and of the desk. Both sheets are
derived from the records and kept in sync with them in the same commit
(`CLAUDE.md`).

- [Customizations](customizations.md) — every non-default setting, grouped
  by program, with its kind: manual (a checklist to redo by hand) or
  declared (a check that the NixOS configuration still matches).
- [Shortcuts legend](shortcuts-legend.md) — every shortcut on one page,
  released as a PDF.
- [TUIOS common configuration](tuios-common.toml) — the part of TUIOS's
  configuration that is the same at home and at work, only what differs
  from the defaults; the flakes take it as an input and install it
  read-only in `~/.config/tuios/config.d/`.
- [Vim common configuration](vim-common.vim) — the part of the `vimrc`
  that is the same at home and at work; the flakes take it as an input
  and put it at the start of `~/.vimrc`.
