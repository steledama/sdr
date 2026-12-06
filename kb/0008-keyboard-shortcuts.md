---
status: proposed
---

# 0008 — Keyboard shortcuts

- **Area:** workflow

## Context

This is the tip of the pyramid, and the place where human-centered design
([0000](0000-human-centered-design.md)) matters most: shortcuts are used
hundreds of times a day, at the behavioral level, without thinking. Every
record below it shapes the keys:

- the ultrawide monitor invites vertical splits ([0001](0001-ultrawide-34-monitor.md));
- COSMIC tiles windows and stacks workspaces ([0005](0005-cosmic.md));
- the multiplexer holds panes, tabs and workspaces in the terminal:
  herdr, moving to TUIOS ([0012](0012-terminal-tuios.md));
- Firefox splits the view and lets its own commands be bound to keys
  ([0007](0007-firefox.md)).

Daily work moves between three environments: COSMIC, foot with herdr, and
Firefox. Shortcuts are what turns those separate choices into one workflow.

## Decision

**Keep each program's defaults and customize only a few actions, using the
same combination wherever the meaning is the same.** Moving from the
terminal to the browser, the same gestures do the same things. Everything
else stays standard, so any default documentation still applies.

The single page to print is the [shortcuts legend](../o3/shortcuts-legend.md).

### Three kinds of shortcut

Every shortcut here is one of three kinds, from best to worst:

1. **Default.** The program ships it. There is nothing to do, it works on
   any machine, and every documentation page already describes it. Defaults
   are the best kind, and they drive the other choices: a custom shortcut
   copies a default's gesture where it can, and never takes a combination a
   default already uses.
2. **Declared.** Not a default, but written in the NixOS configuration (see
   [0004](0004-nixos.md)). It is portable, reproducible and versioned: a new
   machine gets it with the rest of the system. This is one of the great
   advantages of a declarative environment.
3. **Manual.** It cannot be declared, because the program keeps it in its
   own settings (COSMIC's panels, Firefox's `about:keyboard`). It has to be
   set by hand on each machine or profile. Thanks to this repository it is
   at least documented and versioned, so setting it is a checklist, not a
   memory exercise.

Each choice below says its kind, and the legend marks it.

### One modifier per layer

**Super** acts on windows (COSMIC), **Ctrl+Alt** on panes (herdr panes and
Firefox split view), and **Ctrl** on herdr's tabs and workspaces. The
layers stay apart because each family is free in the other programs: COSMIC
uses Super, and neither foot nor COSMIC binds Ctrl+Alt.

*Rejected:* a single modifier for everything. It would collide with the
desktop or with the shell, and the hand would no longer tell which layer it
is acting on.

### Without Shift forward, with Shift back

Every pair goes forward (or does) without Shift, and backward (or undoes)
with Shift. It is one rule to remember instead of a list.

### Tabs: Ctrl+Tab and Ctrl+Shift+Tab

*Kind:* default in Firefox, declared in herdr.

The combination is native in Firefox and added in herdr on top of its
defaults. In Firefox the two halves of a split view are tabs side by side,
so Ctrl+Tab also moves between them.

*Rejected:* COSMIC's terminal, which captures Ctrl+Tab. This is why the
terminal is foot ([0012](0012-terminal-tuios.md)).

### Vertical split: Ctrl+Alt+Enter, close with Ctrl+Alt+Shift+Enter

*Kind:* declared in herdr, manual in Firefox.

In Firefox this means "Add to split view" and "Separate split view". In
herdr it means split the pane vertically and close it. The meaning of
closing differs: Firefox keeps both tabs open, while herdr closes the pane
and ends the program running in it.

*Rejected:*
- One combination that toggles split on and off, because Firefox does not
  assign the same keys to two commands.
- Combinations with Backspace. Ctrl+Backspace deletes a word in the shell
  and in AI agents, and Ctrl+Alt+Backspace can be the X keyboard option
  that kills the session.

### Between panes: Ctrl+Alt+Left and Ctrl+Alt+Right

*Kind:* declared.

These move between herdr panes side by side, completing the Ctrl+Alt family
of panes. herdr's prefix keys (h/j/k/l, Tab) still work.

*Rejected:*
- Ctrl+Alt+Tab, more consistent by name but awkward to press.
- Ctrl+Left and Ctrl+Right alone, which jump by word in the shell, the
  editor and AI agents.

### Up and down: workspaces

*Kind:* default in COSMIC, declared in herdr.

The vertical arrows move through workspaces. In COSMIC, Super+Up and
Super+Down move the focus between windows and, at the edge, continue to the
workspace above or below. Super+Ctrl+Up and Super+Ctrl+Down go there
directly. In herdr the same gesture is Ctrl+Up and Ctrl+Down. The gesture
can be read on the screen: COSMIC's panel stands vertically on the left
edge with the workspace widget in the middle, so the stack the arrows walk
is visible in the same direction.

*Rejected:* horizontal workspaces. They would compete with the left and
right arrows already used for windows and panes, break the mapping with the
vertical widget, and make every switch animation longer on a wide screen
(see [0005](0005-cosmic.md)).

### Leaving: Super+Q closes, Ctrl+Q detaches

*Kind:* default in COSMIC, declared in herdr.

In COSMIC, Super+Q closes the window. In herdr, Ctrl+Q detaches the client:
the session stays alive and comes back with `herdr`, so an accidental
press costs nothing. Ctrl+Q is free in the shell, the editor and AI agents.
The terminal flow control that would use it (XON/XOFF) is already off by
default, with or without herdr, and nothing in the configuration turns it
off (**measured**, `stty -a` shows `-ixon`).

### New and close tab stay herdr's defaults

*Kind:* default.

New tab is prefix then `c`, and close tab is prefix then `Shift+X`. They do
not mirror the browser's Ctrl+T and Ctrl+W.

*Rejected:* Ctrl+T and Ctrl+W in herdr. herdr catches its direct keys
before the pane, so Ctrl+T would take file search away from the shell, and
Ctrl+W would take word deletion away from the shell and AI agents, and the
window mode away from the editor.

### The prefix: Ctrl+B, on Caps Lock

*Kind:* default in the multiplexers; Caps Lock is declared, on every machine.

Each multiplexer keeps its own default prefix. For tmux, herdr and TUIOS it
is the same, Ctrl+B, so one gesture works in all of them and every
documentation page already describes it.

Caps Lock makes it a single key: pressed alone it sends Ctrl+B, held with
another key it acts as Ctrl. keyd does it, declared in NixOS
(`overload(control, C-b)`), and since it works below the keyboard layout it
holds in COSMIC, in the terminal and on the console. It applies to every
machine, at home and at work, not only to deck where it was first tried:
the same key everywhere is what keeps the gesture in the hands. The cost
goes with it: Caps Lock as a caps lock is gone, on every machine and for
anyone who uses one, and capitals are typed with Shift. A machine where
keyd is not in place yet presses Ctrl+B by hand, and the prefix is the
same.

*Rejected:*
- F12, the previous prefix. It had to be declared in every multiplexer,
  no documentation page mentions it, and it sits far from the home row,
  while Caps Lock is under the little finger. The custodian prefers Caps
  Lock.
- The key left of 1, which is a dead key on a US international layout and
  would reach the multiplexer only on the second press.

### One desktop addition

*Kind:* manual, in COSMIC's settings. The screen-off tool it calls is declared.

Super+Shift+O turns the screen off. It fires after one second, because the
compositor wakes the screens on the first input, key release included, and
the screen turns back on from the keyboard or the mouse.

Two other additions were tried and dropped, because each manual key is one
more thing to redo on every machine and minimalism weighs more than a small
gain:

- **Super+Enter for the terminal.** The default Super+T already does it.
- **Super+Shift+P for the power dialog.** COSMIC binds its power action
  (`cosmic-osd shutdown`) only to the physical power button, and the
  settings app does not offer it in its list, so the key had to be written
  by hand in the `custom` shortcuts file. It works, but the dialog it opens
  only offers shutting down, without restart or suspend (**measured**). The
  panel's power applet remains the place for those choices.

## Consequences

- The custom keys live in three places. herdr's, and Caps Lock as the
  prefix (keyd), are declared in the NixOS configuration. COSMIC's are manual desktop settings outside the
  declaration ([0005](0005-cosmic.md)). Firefox's are manual, per profile in
  `about:keyboard`, set once per profile, at home and at work.
- A configuration that follows this record should declare every declared
  key exactly as written here, and list its manual keys as a checklist.
  Divergences are what this repository exists to catch: a different prefix
  on one machine is the kind of inconsistency that breaks muscle memory at
  work.
- The multiplexer is moving from herdr to TUIOS
  ([0012](0012-terminal-tuios.md)). herdr's keys hold while herdr is in
  use; TUIOS's are to be designed with the same gestures.
- `about:keyboard` is experimental. If it changes, the browser half of the
  scheme changes with it.
- Changing a shortcut means changing this record and the legend together.
  Any configuration that follows this repository updates in turn.

## Revisit when

- Any record below this one changes: a different desktop, terminal or
  browser means new free combinations and new collisions.
- COSMIC's shortcuts become declarable, or Firefox stabilizes or drops
  `about:keyboard`.

Connections:

- [0005 — COSMIC desktop](0005-cosmic.md)
- [0012 — Terminal: foot with TUIOS](0012-terminal-tuios.md)
- [0000 — Human-centered design as the criterion](0000-human-centered-design.md)
- [0001 — A 34" 21:9 monitor at 2560×1080](0001-ultrawide-34-monitor.md)
- [0007 — Firefox](0007-firefox.md)
- [Shortcuts legend](../o3/shortcuts-legend.md)
- [0004 — NixOS, with flakes and Home Manager](0004-nixos.md)
