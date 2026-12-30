# Setup Decision Records

Every nerd is chasing the holy grail: the perfect setup. The best of the
best in every corner of the hardware and software mix, productivity through
the roof, and a desk so beautiful that the audience applauds in admiration.

The truth is that the perfect setup does not exist. The beauty is in the
search.

This repository is my search, written down. It records the operating
system, distribution, desktop, hardware, apps and shortcuts I use, each
with the reasons why it is, for now, the best choice.

## The person in the chair

A workstation is where I spend most of my waking hours. So the first
criterion is not power or looks but **human-centered design**, in Donald
Norman's sense. That means natural mapping between gestures and effects,
feedback that keeps you oriented, one consistent model across layers,
constraints that make mistakes cheap, and knowledge that is in the world and
not only in your head. Record [0000](kb/0000-human-centered-design.md)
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
configuration keeps its alignment with them among the verdicts (`i3/`)
of its own knowledge base, the way this repository keeps its alignment
with the method in [`i3/method-alignment.md`](i3/method-alignment.md): the last
commit of this repository it has read, and for every record that
concerns it whether it is adopted, diverges and why, or does not apply.
This repository keeps no list of them. Finding those divergences is part
of the point: an inconsistency between two machines is exactly what
breaks muscle memory and makes work frustrating.

## How to read a record

The records live in [`kb/`](kb/), and the [catalog](kb/kb.md) lists them
with their status. Each record has a status at the top (`proposed`,
`accepted` or `superseded`, with the record that supersedes it). It also
follows a fixed shape: context, decision, alternatives, consequences, and
*revisit when*, then the records it connects to.

A record is `accepted` when its choice is in use and no open check could
still overturn it; until then it is `proposed`. A measure still owed that
would only refine the record does not hold it back.

Claims carry their provenance, because a choice is only as good as its
evidence:

- **measured**: I tested it on my own hardware;
- **declared**: someone else says so: a vendor, reviewer or upstream
  project, the custodian, or another knowledge base, and the record
  names who;
- **derived**: computed from the two above.

## Where things are

- **The records**, the reasons behind every choice: [`kb/`](kb/), starting
  from the [catalog](kb/kb.md).
- **The sheets**, what the records ask of each machine and of the desk:
  the [customizations](o3/customizations.md), the shopping list of
  every non-default setting a record motivates, where every line is a cost
  that each machine pays; and the [shortcuts legend](o3/shortcuts-legend.md),
  the one-page sheet to print. Each
  [release](https://github.com/steledama/sdr/releases) of this repository
  is that sheet as a PDF:
  [download the latest](https://github.com/steledama/sdr/releases/latest/download/shortcuts-legend.pdf).
- **The market**, read against the records: the
  [hardware watchlist](i2/watchlist.md) scores the current candidates
  against the criteria of 0002.
- **The open work**: the [plan](o1/plan.md), the points the records leave
  to evaluate or measure.

## Method

This repository follows a shared method, **cognitive artifact design**:
a project is kept as a knowledge base, a cycle that evaluates and acts,
and a membrane towards the world it is about. The method is published in
[steledama/method](https://github.com/steledama/method), with
[`cognitive-artifact-design`](https://github.com/steledama/method/blob/main/kb/cognitive-artifact-design.md)
as the entry point. This repository reads it at `main`: on my development
machine a `method/` symlink exposes the canon's nodes
([`method/cognitive-artifact-design.md`](method/cognitive-artifact-design.md)),
so it follows the canon as it changes instead of a tagged version.

The folders are the method's stages, seen in this domain: the records are
the knowledge base (`kb/`), the sheets are the prescriptions that act on
the machines (`o3/`), the reports and news not yet settled are the
perceptions (`i1/`), the watchlist is an interpretation of the market
(`i2/`), the plan is the open work (`o1/`), and `i3/` holds the open
verdicts, among them the alignment with the method. The two poles of the
cycle are the registers [`goal.md`](goal.md), what this repository is for,
and [`world.md`](world.md), the workstation it is about.

## License

The text is licensed under [CC BY 4.0](LICENSE): you may share and adapt it,
with attribution.
