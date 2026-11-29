# Setup Decision Records

Every nerd is chasing the holy grail: the perfect setup. The best of the
best in every corner of the hardware and software mix, productivity through
the roof, and a desk so beautiful that the audience applauds in admiration.

The truth is that the perfect setup does not exist. The beauty is in the
search.

This repository is my search, written down. It records the operating
system, distribution, desktop, hardware, apps and shortcuts I use, each
with the reasons why it is, for now, the best choice.

![The setup: COSMIC's vertical panel, foot with herdr, agents in four states, Helix and a remote shell side by side on a 21:9 monitor](screenshots/0006-herdr.png)

## The person in the chair

A workstation is where I spend most of my waking hours. So the first
criterion is not power or looks but **human-centered design**, in Donald
Norman's sense. That means natural mapping between gestures and effects,
feedback that keeps you oriented, one consistent model across layers,
constraints that make mistakes cheap, and knowledge that is in the world and
not only in your head. Record [0000](decisions/0000-human-centered-design.md)
explains how, and every other record applies it.

## Decisions, not a list

Most "what I use" pages list tools. This repository records **decisions**,
in the spirit of
[Architecture Decision Records](https://adr.github.io/): the context, the
alternatives considered, the choice, its consequences, and what would make
me change my mind. Every choice here came out of years of trying things.
None of them is meant to last forever. A record is refined in place as the
choice matures, and what was tried and dropped stays in it, with the
reason, so it is not tried again. When a better option replaces the choice
itself, a new record supersedes the old one, and the old one stays as
history.

It is also the single source of truth for my own machines. My NixOS
configurations, at home and at work, follow these records. Each
configuration declares where and why it diverges. Finding those
divergences is part of the point: an inconsistency between two machines is
exactly what breaks muscle memory and makes work frustrating.

## How to read a record

Each record in [`decisions/`](decisions/) has a status at the top
(`proposed`, `accepted` or `superseded`, with the record that supersedes
it). It also follows a fixed shape: context, decision, alternatives,
consequences, and *revisit when*, then the records it connects to.

Claims carry their provenance, because a choice is only as good as its
evidence:

- **measured**: I tested it on my own hardware;
- **declared**: a vendor, reviewer or upstream project says so;
- **derived**: computed from the two above.

## Records

- [0000 — Human-centered design as the criterion](decisions/0000-human-centered-design.md) (proposed)
- [0001 — A 34" 21:9 monitor at 2560×1080](decisions/0001-ultrawide-34-monitor.md) (proposed)
- [0002 — Desktop compute: a laptop first, a mini PC only at the two poles](decisions/0002-desktop-compute.md) (proposed)
- [0003 — Linux](decisions/0003-linux.md) (proposed)
- [0004 — NixOS, with flakes and Home Manager](decisions/0004-nixos.md) (proposed)
- [0005 — COSMIC desktop](decisions/0005-cosmic.md) (proposed)
- [0006 — Terminal: foot with herdr](decisions/0006-terminal.md) (proposed)
- [0007 — Firefox](decisions/0007-firefox.md) (proposed)
- [0008 — Keyboard shortcuts](decisions/0008-keyboard-shortcuts.md) (proposed)

The [shortcuts legend](sheets/shortcuts-legend.md) is the one-page sheet to
print. Each [release](https://github.com/steledama/sdr/releases) of this
repository is that sheet as a PDF:
[download the latest](https://github.com/steledama/sdr/releases/latest/download/shortcuts-legend.pdf).

The [customizations](sheets/customizations.md) are the shopping list:
everything that differs from the defaults, grouped by program. Every line
is a cost that each machine pays, so a choice weighs it.

The [plan](o1/plan.md) is the open work: the points the records leave
to evaluate or measure.

The [hardware watchlist](hardware/watchlist.md) tracks the current
candidates against the criteria of 0002.

## Method

This repository follows a shared method, **cognitive artifact design**:
a project is kept as a knowledge base, a cycle that evaluates and acts,
and a membrane towards the world it is about. The method lives in
[steledama/method](https://github.com/steledama/method), and on my
machines a `method/` symlink exposes its nodes, with
[`method/cognitive-artifact-design.md`](method/cognitive-artifact-design.md)
as the entry point. Its canon is in Italian for now; this repository stays
in English.

Here the records in `decisions/` are the knowledge base. The two poles of
the cycle are the registers [`goal.md`](goal.md), what this repository is
for, and [`world.md`](world.md), the workstation it is about.

## License

The text is licensed under [CC BY 4.0](LICENSE): you may share and adapt it,
with attribution.
