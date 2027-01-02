---
status: accepted
---

# 0000 — Human-centered design as the criterion

- **Area:** principles

## Context

A workstation is where I spend most of my waking hours, every day, for
years. A small friction repeated thousands of times a day is not small. A
wrong mapping between a gesture and its effect costs attention every single
time. The usual way to choose a setup asks "which tool is the most
powerful?" or "which one looks best?". Neither question is about the person
in the chair.

Donald Norman's work answers a better question: *how does this fit the way
people perceive, think and act?* His principles were written for doors,
stoves and cockpits, and they apply word for word to a desktop, a keyboard
and a terminal.

## Decision

**Every record in this repository is judged first by human-centered design,
in Norman's sense.** Power, price and looks come after. In practice that
means these principles:

- **Mapping.** The relation between a control and its effect should be
  natural, ideally spatial. TUIOS's sidebar stacks the sessions, and the
  arrows that walk them are up and down
  ([0008](0008-keyboard-shortcuts.md)). COSMIC did the same with the
  workspaces: widget, arrows and animation all vertical
  ([0005](0005-cosmic.md)).
- **Feedback.** Every action needs an immediate, informative response.
  Animations are not decoration: a workspace sliding in from above tells you
  where you came from and where you are, and builds the spatial model in
  your head. That is also why animations should be short and travel the
  shortest path ([0019](0019-gnome.md)).
- **Consistency and conceptual model.** The same gesture means the same thing
  everywhere: Super+Left and Super+Right place a window on a half, on Linux
  and on Windows, and Ctrl+Tab in the browser goes back to the last tab as
  Alt+Tab goes back to the last window. One conceptual model
  across layers makes the user's model match the system's
  ([0008](0008-keyboard-shortcuts.md)). It reaches the machines I do not
  choose, too: Windows is met everywhere, so a gesture that holds on both
  systems is worth more than one that holds only at home
  ([0019](0019-gnome.md)).
- **Constraints.** Good design makes the wrong action hard. A detach that
  keeps the session alive turns an accidental key press into nothing
  ([0008](0008-keyboard-shortcuts.md)). An atomic rollback turns a broken
  upgrade into one command, as long as an earlier generation is kept
  ([0004](0004-nixos.md)).
- **Knowledge in the head and in the world.** Shortcuts become muscle memory,
  which is knowledge in the head: fast, but fragile when machines differ. So
  they are also put in the world: a one-page [legend](../o3/shortcuts-legend.md)
  to print, and a repository that makes the machines agree. A divergence
  between home and work is not a matter of taste. It breaks knowledge in the
  head.
- **The three levels of processing.** Norman distinguishes a *visceral*
  level (immediate reaction to how things look), a *behavioral* level
  (learned, efficient, often automatic use) and a *reflective* level
  (conscious thought and self-image). Shortcuts and layouts live at the
  behavioral level, and that is where most hours are spent. Looks and pride
  count, but they come after.
- **The setup as a cognitive artifact.** In Norman's terms, a workstation is
  an artifact that changes how we think, not just a tool that executes. The
  21:9 monitor as a "cognitive monitor" ([0001](0001-ultrawide-34-monitor.md))
  is this idea applied to hardware.

### When usability and minimalism pull apart

Minimalism is the other objective ([goal](../goal.md)): a small setup, close
to its defaults. Most of the time the two agree, because a default is already
documented, already the same everywhere, and nothing to remember. When they do
not, **a customization is kept if it gives back more than it costs to set, to
repeat on every machine and to maintain; in doubt, the default wins** (the
custodian, 2027-01-02). Usability stays the first criterion, but a small gain
does not justify a cost that grows.

Two cases decided on the same day show both outcomes:

- **Dropped: vertical workspaces in GNOME.** A better mapping, but an
  extension to bend, whose every fix called for another, on every host
  ([0019](0019-gnome.md)).
- **Kept: Ctrl+Tab to the last tab used in Chromium.** One switch for each
  profile, and a gain at every use ([0008](0008-keyboard-shortcuts.md)).

## Consequences

- A choice that wins on power or looks but loses on mapping, feedback or
  consistency loses. A strong chip held back in a box that cannot cool it
  ([0002](0002-desktop-compute.md)) is an example.
- The principles can pull against each other, and then the record says so
  instead of hiding it. On a wide screen mapping and feedback ask for
  vertical workspaces, consistency with Windows for horizontal ones. The
  vertical ones were tried and dropped, because the customization they asked
  for cost more than the better mapping gave ([0019](0019-gnome.md)).
- Records state the human-centered argument explicitly, next to the
  technical one.
- Screenshots belong in the repository, because a layout is judged by
  looking at it.

## Sources

- Donald Norman, *The Design of Everyday Things*, Revised and Expanded
  Edition (Basic Books, 2013). Chapter 1 covers affordances, signifiers,
  mapping, feedback and conceptual models. Chapter 2 covers the seven stages
  of action. Chapter 3 covers knowledge in the head and in the world.
  Chapter 4 covers constraints, discoverability and feedback.
- Donald Norman, *Emotional Design: Why We Love (or Hate) Everyday Things*
  (Basic Books, 2004): the visceral, behavioral and reflective levels.
- Donald Norman, *Things That Make Us Smart: Defending Human Attributes in
  the Age of the Machine* (Addison-Wesley, 1993). Chapter 3 is about
  representation and cognitive artifacts.
- Donald Norman, "Signifiers, not affordances", *Interactions* 15(6), 2008
  ([author's text](https://jnd.org/signifiers-not-affordances/)).

Connections:

- [0008 — Keyboard shortcuts](0008-keyboard-shortcuts.md)
- [0019 — GNOME desktop](0019-gnome.md)
- [0005 — COSMIC desktop](0005-cosmic.md)
- [0004 — NixOS, with flakes and Home Manager](0004-nixos.md)
- [Shortcuts legend](../o3/shortcuts-legend.md)
- [0001 — A 34" 21:9 monitor at 2560×1080](0001-ultrawide-34-monitor.md)
- [0002 — Desktop compute: a laptop first, a mini PC only at the two poles](0002-desktop-compute.md)
