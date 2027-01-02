---
cycle: runtime
---

# 🔮 The Nostradamus corner

A half-serious register of bets on where the tools of this desk are going.
It keeps the readings honest: a bet written before the facts is not
rewritten after them. Every bet has a **check** fixed in advance and an
**outcome**, and says who made it. Wrong bets stay, with what they
taught.

House rule: a bet on the future does not move a choice by itself. Choices
move through records, against the criteria of [0000](../kb/0000-human-centered-design.md)
and the layers below. One ring of the stack does not pull the others with
it: nobody leaves Linux ([0003](../kb/0003-linux.md)) for macOS to get
one app, least of all a closed one.

`eval interpret` reviews this register at every round, even without new
signals. A bet whose check date has passed without decisive evidence stays
open until the evidence arrives.

## The trajectory so far

The terminal layer of this desk moved in one direction (**declared**, from
the records and the `nixos` history):

1. **The emulator stayed small.** WezTerm, Alacritty and Ghostty were tried
   and set aside; foot draws the terminal and nothing else
   ([0006](../kb/0006-terminal.md)).
2. **The multiplexer grew a brain.** tmux, then Zellij, then herdr: Zellij
   was already gone when the `nixos` configuration started (`25b3907`,
   2026-11-21, «herdr has replaced zellij»), and TUIOS replaced herdr on
   2026-12-05 ([0012](../kb/0012-terminal-tuios.md)). Each step gave the
   multiplexer more knowledge of the agents in its panes and more ways
   for them to talk.

So far the two layers have been chosen apart, and the emulator has been
the replaceable one. The market is starting to bet the other way: one app
that is both the terminal and the agentic multiplexer. Rex
([i1](../i1/rex.md)) is the first clear case.

**Reading.** Merging makes sense where the emulator holds information the
multiplexer lacks (rendering, input, notifications, images). Keeping the
layers apart makes sense where each one can be swapped without the other.
On this desk the multiplexer is the layer that changes (three in a year);
the emulator has not. A merged stack would tie the stable layer to the
moving one.

## Open bets

The two sides, in one line each:

- **The custodian** bets that everyone moves toward the single stack Rex
  is heading to: foot grows agent features, TUIOS takes on a terminal of
  its own, an open single stack appears on Linux, and Rex comes out
  closed and stays closed.
- **The agent** bets that the layers stay apart where they are already
  good: foot stays an emulator, TUIOS stays inside any terminal, and the
  single stack arrives from someone else, Rex closed, an open one on
  Linux.

So bets 1 and 4 are shared, and bets 2 and 3 split the two sides. Bet 3 is
closed, for the custodian.

### 1 — «Rex comes to Linux, closed» (OPEN ⏳)

**Made on 2026-12-05, by the agent and the custodian.** Rex ships a Linux client in 2027, and it is not
open source.

**Check**: 2027-12-31. Right if a Linux client is released and its source
is closed; wrong if no client ships, or if it ships open.

### 2 — «foot stays foot» (OPEN ⏳)

**Made on 2026-12-05, by the agent; the custodian bets against it.**
foot gains no agent-specific feature (agent
states, an agent socket, an agent sidebar) through 2027. Its project has
held to drawing the terminal and nothing more.

**Check**: foot's release notes up to 2027-12-31. Right if none of the
features above appears.

### 4 — «An open single stack on Linux» (OPEN ⏳)

**Made on 2026-12-05, by the agent and the custodian.** By the end of 2027, an open-source app on Linux
joins a graphical terminal and an agentic multiplexer (agent states,
messages between agents), whether a new app or an existing emulator that
grows one.

**Check**: 2027-12-31. Right if such an app reaches a stable release.

## Closed bets

### 3 — «TUIOS does not become a window» (WRONG ❌, 2027-01-02)

**Made on 2026-12-05, by the agent; the custodian bet against it, and won.**
TUIOS stays a program that runs inside any
terminal, locally and over SSH, and does not ship its own graphical
emulator through 2027.

**Check**: TUIOS releases up to 2027-12-31. Wrong if TUIOS ships a
graphical terminal of its own, even as an option.

**Outcome**: TUIOS 0.14.0 (2026-12-30) comes with an app for the phone that
opens any session in «the full terminal», an early alpha with an APK for
Android (**declared**, the
[release notes](https://github.com/Gaurav-Gosain/tuios/releases/tag/v0.14.0)).
By the letter of the check it is a graphical terminal of its own, and the
custodian ruled so. It lasted less than a month.

**What it taught**: the agent looked for the window on the desk, and it came
from the phone, where no terminal was there to run inside. On the desk TUIOS
still runs in foot.
