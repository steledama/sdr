---
status: accepted
---

# 0008 — Keyboard shortcuts

- **Area:** workflow

## Context

This is the tip of the pyramid, and the place where human-centered design
([0000](0000-human-centered-design.md)) matters most: shortcuts are used
hundreds of times a day, at the behavioral level, without thinking. Every
record below it shapes the keys:

- the ultrawide monitor invites vertical splits
  ([0001](0001-ultrawide-34-monitor.md));
- GNOME places windows in halves and lines the workspaces up in a row, with
  the keys of Windows for most of it ([0019](0019-gnome.md));
- the multiplexer holds panes, workspaces, sessions and hosts in the
  terminal: TUIOS ([0012](0012-terminal-tuios.md)), after herdr;
- the browser is Chromium ([0013](0013-chromium.md)), which keeps its
  defaults: it binds keys only to extension commands, not to its own.

Daily work moves between three environments: GNOME, foot with TUIOS, and
Chromium. Shortcuts are what turns those separate choices into one workflow.
And work, like life in general, often leads back to a Windows machine, which
has keys of its own.

## Decision

**Keep each program's defaults and customize only a few actions, using the
same combination wherever the meaning is the same.** One gesture departs from
it on purpose: Ctrl+Tab means one thing in the browser and another in TUIOS
(see below). Everything else stays standard, so any default documentation
still applies. **On the desktop, where GNOME and Windows 11 differ, the key of Windows is added or
preferred if it costs little**: the hand then finds the same keys on both
(the custodian, 2027-01-02).

The single page to print is the [shortcuts legend](../o3/shortcuts-legend.md).

### Three kinds of shortcut

Every shortcut here is one of three kinds, from best to worst:

1. **Default.** The program ships it. There is nothing to do, it works on
   any machine, and every documentation page already describes it. Defaults
   are the best kind, and they drive the other choices: a custom shortcut
   copies a default's gesture where it can, and does not take a combination
   a default already uses. Three exceptions take a default's keys, each with
   its reason below: Alt+Tab in GNOME, Ctrl+Tab in Chromium, and Ctrl+Up and
   Ctrl+Down in TUIOS.
2. **Declared.** Not a default, but written in the NixOS configuration (see
   [0004](0004-nixos.md)), or in a file of this repository that the
   configuration installs, such as TUIOS's common file
   ([`tuios-common.toml`](../o3/tuios-common.toml)). It is portable,
   reproducible and versioned: a new
   machine gets it with the rest of the system. This is one of the great
   advantages of a declarative environment.
3. **Manual.** It cannot be declared, because the program keeps it in its
   own settings. Only Chromium's Ctrl+Tab is of this kind. It has to be
   set by hand on each machine or profile. Thanks to this repository it is
   at least documented and versioned, so setting it is a checklist, not a
   memory exercise.

Each choice below says its kind, and the legend marks it.

### One modifier per layer

**Super** acts on the desktop (GNOME), **Alt** on panes (TUIOS's default), and
**Ctrl** on TUIOS's workspaces and sessions, with **Ctrl+Shift** on the
vertical arrows for its hosts. The layers stay apart because each family is
free in the other programs: neither foot nor GNOME binds Alt or Ctrl alone
with the arrows (**measured**, GNOME's active keys on `luna`, 2027-01-02).
GNOME, like Windows, also takes a few keys with Alt: Alt+Tab, Alt+F4, and
Alt+Esc, which meets TUIOS (see below). Alt with the arrows is TUIOS's own
default, and in the pane it takes nothing the shell cannot do otherwise:
bash's readline binds Alt+Left and Alt+Right to the jump by word, and
Ctrl+Left and Ctrl+Right do the same (**measured** on `luna`, bash 5.3,
2026-12-29; [0017](0017-shell.md)). Until 2026-12-25 the shell was fish, where
they walked the directory history, a default's cost then accepted. Vim, the
editor ([0016](0016-terminal-editor.md)), uses none of these families; an
editor without modes would, which is one reason it was dropped.

*Rejected:* a single modifier for everything. It would collide with the
desktop or with the shell, and the hand would no longer tell which layer it
is acting on.

### Without Shift forward, with Shift back

Every pair goes forward (or does) without Shift, and backward (or undoes)
with Shift. It is one rule to remember instead of a list.

One exception, on the vertical arrows: there the arrow already gives the
direction, so Shift climbs a level instead, from TUIOS's sessions
(Ctrl+Up and Ctrl+Down) to its hosts (Ctrl+Shift+Up and Ctrl+Shift+Down).

### Ctrl+Tab: the last tab in the browser, the next workspace in TUIOS

*Kind:* manual in Chromium, declared in TUIOS.

In Chromium Ctrl+Tab goes to the last tab used, not to the next one (the
custodian, 2027-01-02, after a trial on the home hosts): in my flow I go back
and forth between two tabs far more often than I walk them in order. It is an
option of Chromium's, "Switch between two most recently used tabs with
Ctrl+Tab", set in each profile ([0013](0013-chromium.md)). It is the gesture
of Alt+Tab between windows, in GNOME and in Windows. The tabs in order are on
Chromium's defaults, Ctrl+PageDown and Ctrl+PageUp.

In TUIOS the keys are added on top of its defaults, and Ctrl+Tab moves to the
next workspace that has panes, in order; with Shift, to the previous one.

Until 2027-01-02 the two meant the same, the next unit in order, and that
consistency is the price. It is paid because the gesture gained is used more.

*Rejected:* COSMIC's terminal, which captures Ctrl+Tab. This is why the
terminal is foot ([0012](0012-terminal-tuios.md)).

### Split and close: the prefix

*Kind:* default.

In TUIOS the prefix then `|` (or `\`) splits the pane vertically, the
prefix then `-` horizontally, and the prefix then `x` closes the pane.

*Dropped:* Ctrl+Alt+Enter to split vertically and Ctrl+Alt+Shift+Enter to
close, declared in TUIOS until 2026-12-25. They were born to mirror the
browser's split view, which left with Chromium
([0013](0013-chromium.md)), so in the end they stood for the terminal
alone. The custodian dropped them: the defaults do the job without
trouble, and every custom key is a cost and one more possible collision.
Rejected before them:
- The same keys for the browser's split view. With Firefox they were a
  manual pair in `about:keyboard`, "Add to split view" and "Separate split
  view" ([0007](0007-firefox.md)). Chromium binds no keys to its own
  commands, and the clipboard of Chrome Remote Desktop weighed more than
  the shortcut ([0013](0013-chromium.md)).
- One combination that toggles split on and off, because Firefox did not
  assign the same keys to two commands.
- Combinations with Backspace. Ctrl+Backspace deletes a word in the shell
  and in AI agents, and Ctrl+Alt+Backspace can be the X keyboard option
  that kills the session.

### Between panes: Alt+arrows

*Kind:* default.

Alt with any arrow focuses the TUIOS pane in that direction, whether
beside, above or below the current pane; the prefix then the arrows does
the same.

*Dropped:* Ctrl+Alt with the arrows, declared in TUIOS until 2026-12-25
(left and right first, all four from 2026-12-23). The custodian dropped
it with the split keys and for the same reason: TUIOS's default is just
as easy to press. Rejected before it:
- Ctrl+Alt+Tab, more consistent by name but awkward to press.
- Ctrl+Left and Ctrl+Right alone, which jump by word in the shell, the
  editor and AI agents.

### The desktop: the keys of Windows

*Kind:* default, except those marked declared.

| Action                              | GNOME                            | Kind     | Windows 11       |
| ----------------------------------- | -------------------------------- | -------- | ---------------- |
| Window on the left / right half     | Super+Left / Right               | default  | the same         |
| Maximize / restore                  | Super+Up / Down                  | default  | the same         |
| Window to the other monitor         | Super+Shift+arrows               | default  | the same, left and right |
| Close the window                    | Alt+F4                           | default  | the same         |
| Lock the screen                     | Super+L                          | default  | the same         |
| Switch window                       | Alt+Tab                          | declared | the same         |
| Workspace on the left / right       | Ctrl+Super+Left / Right          | declared | the same         |
| Show the desktop                    | Super+D                          | declared | the same         |
| File manager                        | Super+E                          | declared | the same         |
| Settings                            | Super+I                          | declared | the same         |
| The first applications of the bar   | Super+1, 2, 3                    | default, on a declared order | the same gesture |

The declared ones work (**measured**, the custodian's test on `luna`,
2027-01-02).

- **Alt+Tab goes by window.** GNOME's default goes by application, so two
  windows of the browser are one entry. Super+Tab stays on the applications.
- **Super+1, 2 and 3** open the file manager, the browser and the terminal,
  in the order declared for the dash. Super+E stays beside Super+1, because it
  works on any Windows, whatever the order of its bar.
- **Ctrl+Super+arrows** are added beside GNOME's own keys for the
  workspaces, Super+Alt and Ctrl+Alt with the arrows, which stay.
- **A new window** needs no key of ours: Ctrl+N does it in the browser and in
  the file manager.

*Dropped* with the move to GNOME, each one a custom key less:

- **Super+Enter for foot** ([COSMIC](0005-cosmic.md), 2026-12-16 to
  2027-01-01, and for a day in GNOME) and **Super+B for the browser** (one
  day): the numbers open both. They went at once, so that the hand learns the numbers.
- **Super+Shift+O to turn the screen off**, with `wlopm` (until 2027-01-02):
  Super+L locks and also turns the monitor off (**measured** on `luna`). The
  difference is that coming back asks for the password.
- **Super+Shift+P for the power dialog**, tried on COSMIC and dropped there:
  the dialog only offered shutting down (**measured**), and a custom key is
  one more thing to keep on every machine.

### Workspaces left and right, sessions and hosts up and down

*Kind:* default in GNOME with one declared pair, declared in TUIOS.

In GNOME the workspaces are a row, and Ctrl+Super+Left and Right walk it;
with Shift, Ctrl+Alt+Shift+Left and Right take the window along. In TUIOS
Ctrl+Up and Ctrl+Down walk the sessions, the stack its sidebar shows on the
left; in herdr the same gesture walked the workspaces. Ctrl+Shift+Up and
Ctrl+Shift+Down, new with TUIOS, walk the hosts, the machines a TUIOS link
reaches.

**The two levels no longer share a direction**, and it is a loss. Until
2027-01-01 COSMIC's workspaces were a vertical stack too, so the up and down
arrows meant the same at both levels, and left and right were kept for
windows and panes. This record had rejected horizontal workspaces for those
reasons, and for the longer animation on a wide screen. The reasons still
hold, but the same gesture on Linux and on Windows weighs more, and
TUIOS keeps the vertical arrows because its sidebar is vertical. Vertical
workspaces were tried in GNOME and dropped for the customization they cost
([0019](0019-gnome.md)).

Two defaults of TUIOS meet its declared keys (**measured** on `luna`, `tuios
keybinds explain`, 2026-12-30). In window mode Ctrl+Up and Ctrl+Down also
swap the pane up and down: the swap stays on `K` and `J`. And the sessions
already have default keys, Alt+Shift+P and Alt+Shift+N. The custom pair is
kept (the custodian, 2026-12-30) because it follows the stack the sidebar
shows, while the letters say nothing about direction.

### Leaving: Alt+F4 closes, the prefix then `d` detaches

*Kind:* default.

In GNOME, as in Windows, Alt+F4 closes the window. In TUIOS, the prefix then `d`
detaches the client, TUIOS's default: the session stays alive in the
daemon and comes back with `tuios`.

*Dropped:* Super+Q to close the window, COSMIC's default until 2027-01-01. It
is more comfortable and natural than Alt+F4, and I miss it. In GNOME it would
be a custom key, and a habit that Windows betrays.

*Dropped:* Ctrl+Q to detach, declared in TUIOS from the move to it until
2026-12-24. The reasoning was that Ctrl+Q is free in the shell, the
editor and AI agents, and that the terminal flow control that would use
it (XON/XOFF) is already off (**measured**, `stty -a` shows `-ixon`). The
editor trial of [0016](0016-terminal-editor.md) proved it not free: micro
and Fresh quit with Ctrl+Q, and TUIOS took it first, detaching the client
with micro still open (**measured**). The custodian dropped it whatever
editor wins: a default to get used to costs less than a custom key, and
each custom key is one more potential collision; this was the first one
found.

### New and close pane stay TUIOS's defaults

*Kind:* default.

New pane is prefix then `c`, close pane is prefix then `x`, and the help is
prefix then `?`. They do not mirror the browser's Ctrl+T and Ctrl+W.

The workspaces keep TUIOS's defaults too, beside Ctrl+Tab: Alt+1 to Alt+9
jump to the workspace with that number (confirmed on deck), prefix then
`W` lists the session's workspaces, and prefix then `w r` renames the
current one. Pressing the prefix a second time closes its menu.

TUIOS has two modes. In terminal mode the keys go to the program in the
pane; in window mode they drive TUIOS. Alt+Esc, or prefix then `Esc`,
enters window mode, and Enter or `i` goes back to the terminal. Alt+number
leaves TUIOS in window mode, so typing in the pane starts with Enter or
`i`. Plain Esc acts on TUIOS only in window mode: in terminal mode it
belongs to the program, which the editor needs.

Under GNOME, window mode is entered with the prefix then `Esc`. Alt+Esc is
also GNOME's default to go through the windows, as it is in Windows, and the
desktop takes it: it does not reach TUIOS (**measured**, the custodian's
test, 2027-01-02). TUIOS's other default is enough, and nothing is changed.

Ctrl+Shift+V pastes the host's clipboard into the pane, whatever program
runs in it: TUIOS does it, not foot nor the program
([0016](0016-terminal-editor.md)).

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
holds in the desktop, in the terminal and on the console. It applies to every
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

## Consequences

- The declared keys live in three places. TUIOS's are declared in its
  common file, [`tuios-common.toml`](../o3/tuios-common.toml), which the
  flakes of the home nixos and the work nixos take as an input and
  install read-only in `~/.config/tuios/config.d/`, while `config.toml` stays
  mutable and
  wins. Caps Lock as the prefix (keyd) is declared in the NixOS
  configuration. GNOME's are defaults in the system module that installs
  it, and Settings can override them ([0019](0019-gnome.md)). The browser
  declares none: its one custom key, Ctrl+Tab, is set by hand in each profile
  ([0013](0013-chromium.md)).
- A configuration that follows this record should declare every declared
  key exactly as written here, and list its manual keys as a checklist.
  Divergences are what this repository exists to catch: a different prefix
  on one machine is the kind of inconsistency that breaks muscle memory at
  work.
- The multiplexer is now TUIOS ([0012](0012-terminal-tuios.md)), and its
  keys carry herdr's gestures, with one change of meaning: Ctrl+Up and
  Ctrl+Down walk sessions, not workspaces. herdr's declared keys left with
  herdr, retired on 2026-12-10.
- Changing a shortcut means changing this record and the legend together.
  Any configuration that follows this repository updates in turn.

## Revisit when

- Any record below this one changes: a different desktop, terminal or
  browser means new free combinations and new collisions.
- Chromium lets keys be bound to its own commands: the split view could
  then get a key again.
- GNOME or Windows changes one of the keys they share.

Connections:

- [0013 — Chromium](0013-chromium.md)
- [0019 — GNOME desktop](0019-gnome.md)
- [0012 — Terminal: foot with TUIOS](0012-terminal-tuios.md)
- [0016 — Terminal text editor: Vim](0016-terminal-editor.md)
- [TUIOS common configuration](../o3/tuios-common.toml)
- [0000 — Human-centered design as the criterion](0000-human-centered-design.md)
- [0001 — A 34" 21:9 monitor at 2560×1080](0001-ultrawide-34-monitor.md)
- [0005 — COSMIC desktop](0005-cosmic.md)
- [0007 — Firefox](0007-firefox.md)
- [Shortcuts legend](../o3/shortcuts-legend.md)
- [0004 — NixOS, with flakes and Home Manager](0004-nixos.md)
- [0017 — Shell: bash](0017-shell.md)
