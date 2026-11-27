# Setup Decision Records

The operating system, distribution, desktop, hardware, apps and shortcuts
I use, each with the reasons why it is, for now, the best choice.

Most "what I use" pages list tools. This repository records **decisions**,
in the spirit of
[Architecture Decision Records](https://adr.github.io/): the context, the
alternatives considered, the choice, its consequences, and what would make
me change my mind. Every choice here came out of years of trying things.
None of them is meant to last forever: when a better option shows up, a new
record supersedes the old one, and the old one stays as history.

It is also the single source of truth for my own machines. My NixOS
configurations, at home and at work, follow these records. Each
configuration declares where and why it diverges, for example because of
an employer's constraints.

## How to read a record

Each record in [`decisions/`](decisions/) has a status (`proposed`,
`accepted` or `superseded by NNNN`). It also follows a fixed shape:
context, decision, alternatives, consequences, and *revisit when*.

Claims carry their provenance, because a choice is only as good as its
evidence:

- **measured**: I tested it on my own hardware;
- **declared**: a vendor, reviewer or upstream project says so;
- **derived**: computed from the two above.

## Records

- [0001 — A 34" 21:9 monitor at 3440×1440](decisions/0001-ultrawide-34-monitor.md) (proposed)
- [0002 — Desktop compute: a laptop first, a mini PC only at the two poles](decisions/0002-desktop-compute.md) (proposed)
- [0003 — Linux](decisions/0003-linux.md) (proposed)
- [0004 — NixOS, with flakes and Home Manager](decisions/0004-nixos.md) (proposed)
- [0005 — COSMIC desktop](decisions/0005-cosmic.md) (proposed)
- [0006 — Terminal: foot with herdr](decisions/0006-terminal.md) (proposed)
- [0007 — Firefox](decisions/0007-firefox.md) (proposed)
- [0008 — Keyboard shortcuts](decisions/0008-keyboard-shortcuts.md) (proposed)

The [shortcuts legend](sheets/shortcuts-legend.md) is the one-page sheet to
print.

The [hardware watchlist](hardware/watchlist.md) tracks the current
candidates against the criteria of 0002.

## License

The text is licensed under [CC BY 4.0](LICENSE): you may share and adapt it,
with attribution.
