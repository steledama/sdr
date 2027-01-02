---
status: accepted
---

# 0019 — GNOME desktop

- **Area:** desktop environment

## Context

[0005](0005-cosmic.md) chose COSMIC and dropped GNOME, my long-time
favorite, for two reasons: it felt «elephantine underneath», an impression
never measured, and its tiling needs extensions. On 2027-01-01 I put both to
the test, with GNOME alone on the three home machines.

A third matter came up during the trial. Work, and life in general, often
lead back to a Windows machine, and the hands bring their habits along.

## Decision

**GNOME, on every machine with a screen, as close to its defaults as
possible** (the custodian, 2027-01-02).

- **Continuity with Windows.** Half screen, maximize, close, show the
  desktop, switch window, open the first applications of the bar: the same
  keys do the same things on both systems, most of them by default. Muscle
  memory holds on the machines I do not choose, too
  ([0000](0000-human-centered-design.md)). The keys are in
  [0008](0008-keyboard-shortcuts.md).
- **It is not elephantine.** On disk and in memory it takes less than COSMIC
  (see below).
- **The missing tiling weighs little.** I used COSMIC's only to put two
  windows side by side on the 21:9 ([0001](0001-ultrawide-34-monitor.md)),
  which Super+Left and Super+Right do well. The rest of the work goes
  through workspaces, and TUIOS tiles its own panes
  ([0012](0012-terminal-tuios.md)).
- **Almost everything by default.** No extension, no setting to redo by hand
  on each machine, and few declared keys.
- **It takes customizations away.** On `luna` the two HDMI monitors share one
  sound card, and COSMIC listed only the active one: since 2026-12-26 a
  declared audio rule had kept both outputs in the list, also when unplugged.
  GNOME lists by itself what is connected, and switches when I choose. The
  rule is gone (`nixos` 031dc57), and after a new login the outputs are all
  there (**measured** on `luna`, the custodian and the `nixos` session,
  2027-01-02). One limit: a single HDMI output is active at a time, and GNOME
  changes it when I choose (**derived**, the `nixos` session). It is the rule
  of [0000](0000-human-centered-design.md) at work: the best customization is
  the one that is not needed.
- **It feels more finished**, in this and in many other details
  (**declared**, the custodian, 2027-01-02).
- **A designed experience, taken as it is.** GNOME is thought out as a whole,
  with few options on purpose, where KDE makes a value of configurability.
  It is *opinionated*, and its opinions put first the two things this
  repository puts first, usability and minimalism ([goal](../goal.md)).
  That suits me, and it is one of the reasons I choose it. To customize it
  heavily is to betray its design: it can be done, but knowingly (the
  custodian, 2027-01-02).

### The measures

On `luna`, 2027-01-01. **Disk** (**measured**, `nixos` 66ae505, variants of
its system built and not activated), space added to the same system and home
without a desktop:

| Variant                                | Added    | Without OCR and voice data |
| -------------------------------------- | -------- | -------------------------- |
| COSMIC 1.12, as configured             | 3238 MiB | 1579 MiB                   |
| GNOME 51, equivalent apps and services | 1910 MiB | 1265 MiB                   |
| GNOME 51, as NixOS installs it         | 2087 MiB | 1442 MiB                   |

The data left out are the Tesseract languages that come with COSMIC's
Document Reader (1015 MiB) and the MBROLA voices that come with both
(645 MiB). The installed systems agree: 18050 MiB with COSMIC alone, 16698
with GNOME alone (**measured**).

**Memory** (**measured**, PSS of the session with portals and audio, no
application open, the terminal counted apart):

| Session  | Session memory | After the login | Graphics memory |
| -------- | -------------- | --------------- | --------------- |
| COSMIC   | 832 MiB        | 47 min          | 311 MiB         |
| GNOME 51 | 471 MiB        | 17 min          | 176 MiB         |

One reading per desktop, so the spread between boots is not known, and GDM
is not counted. The figure is indicative, and memory is not what decides.
The script that took it is in the history of this repository
(`o2/session-memory.py`, until commit 807d139).

### Horizontal workspaces, at a known cost

*Kind:* none: horizontal workspaces are GNOME's default.

GNOME's workspaces are horizontal, as the virtual desktops of Windows are.
Two principles of [0000](0000-human-centered-design.md) pull in opposite
directions here, and this record does not pretend otherwise.

**For vertical workspaces**, and I still hold these reasons strong:

- **The shortest path.** On a 2560×1080 screen a horizontal switch travels
  2560 pixels and a vertical one 1080, about 2.4 times less (**derived**).
  With the same duration the horizontal motion is 2.4 times faster and harder
  to follow; with the same speed it takes 2.4 times longer. The animation is
  feedback, and the vertical one is the clearer.
- **A separate axis.** Left and right already belong to windows and panes.
  Up and down for the workspaces keeps the two movements apart.
- **One direction at both levels.** TUIOS's sidebar stacks the sessions, and
  Ctrl+Up and Ctrl+Down walk them. With COSMIC the workspaces followed the
  same axis; now they do not.

**For horizontal workspaces:**

- **Consistency with Windows**, which lays its desktops out the same way and
  cannot be changed. A vertical stack at home would betray the hand there.
- **No customization.** It is GNOME's default, and no setting of Mutter's
  was found to change it.
- **GNOME's design.** The row of workspaces is part of the experience chosen
  above, and an extension that turns it works against that design.
- The mapping is not broken in itself: the keys, the animation and the
  overview all move left and right. What 0005 called a nightmare was a
  vertical widget with a horizontal movement.

**Horizontal stays** (the custodian, 2027-01-02). Vertical workspaces were
tried the same day on `game`, on the 21:9, with the extension V-Shell 125. It
worked: keys and animation were vertical, and bar, dash, search and
notifications as before (**measured**, the custodian). It was dropped for its
cost:

- **The workspace dots in GNOME's bar stay horizontal**, always in view. The
  widget says left and right while the screen moves up and down: the broken
  mapping that 0005 warned against, now the other way round. Turning them too
  would be one more customization.
- **Each fix calls for the next.** To change the direction alone the
  extension needed thirteen modules turned off, one option turned off to keep it
  from writing in the user's keys, and two keys added, on every host and to be
  checked at every GNOME release.
- **Windows stays horizontal** whatever is done here.

The reasons for vertical workspaces above still hold, and what is lost with
them is real. It is accepted: a somewhat worse mapping costs less than a
customization that grows and has to be kept and repeated on every machine.

### How its defaults are declared

*Kind:* declared, in the system module that installs the desktop
(`o3/modules/system/gnome.nix` in the home `nixos`).

A dconf database sits under the user's own: Settings stays free, and the
user's choice wins. It follows the criterion of [0004](0004-nixos.md). It
holds the keys of [0008](0008-keyboard-shortcuts.md), the order of the first
three applications in the dash (file manager, browser, terminal), and
«Log Out» always shown in the menu, which GNOME hides with a single user.
Keyboard layout, suspend timings and the services left out are the
configuration's own matter. Everything
else is set freely on each host, and recorded nowhere.

The login is GDM: GNOME 51 locks the screen only if GDM answers (read in its
code). Super+L locks it and turns the monitor off (**measured** on `luna`,
the custodian).

### GNOME's own applications

*Kind:* declared: a chosen few instead of the whole set.

Files, Text Editor, Loupe (images), Showtime (video), Papers (PDF) and System
Monitor, with Settings and the built-in screenshot: one for each job COSMIC's
applications did. GNOME's terminal is left out: it ignores OSC 52 and keeps
Ctrl+Tab for itself, so the terminal stays foot
([0012](0012-terminal-tuios.md), Alternatives). Showtime comes with
`gst-libav` (**measured**, its references in the store, 2027-01-02), the
plugin that had to be added to COSMIC's player.

Nothing is declared about which application opens a file. With no choice
saved, PDF opens in Papers, PNG, WebP and TIFF in Loupe, HTML and https in
Chromium (**measured** by the `nixos` session on `luna` and `deck`,
2027-01-02). One limit is accepted for now: in TUIOS panes
`XDG_CURRENT_DESKTOP` is empty, so GNOME's list is not read, and PDF, PNG,
JPEG and WebP go to Chromium and TIFF to NAPS2 (**measured** on `luna`, same
session). A default in the system module could remedy it.

### The application library: graphical applications only

*Kind:* declared, a common Home Manager module
(`o3/modules/home/launcher.nix` in the home `nixos`).

The rule was born with [0005](0005-cosmic.md), which tells how it was built,
and holds here unchanged. The library shows only graphical applications: a
program for the terminal is opened from foot, inside TUIOS. The module hides
every entry of the home's packages that opens a terminal or names a program
its package does not contain. foot's Client and Server entries are removed
from the system path.

## Alternatives

- **COSMIC** (until 2027-01-01): [0005](0005-cosmic.md). Native tiling,
  vertical workspaces, a panel on the side and Super+Q, more natural than
  Alt+F4. Dropped because it is the heavier of the two, its tiling was hardly
  used, and its keys are its own: Super with the arrows moves the focus,
  where Windows and GNOME place the window.
- **Vertical workspaces and Super+Q in GNOME from the start:** left out of
  the trial, to judge GNOME close to its defaults. The workspaces had a trial
  of their own and were dropped (see above). Super+Q stays out
  ([0008](0008-keyboard-shortcuts.md)).
- **Declaring the defaults from the home**, which would save the `sudo`
  (dropped on 2027-01-02). Home Manager's `dconf.settings` writes the
  declared keys again at every activation and erases the choice made in
  Settings (**declared**, read in the module by the work session). A dconf
  profile installed from the home works only under a name of its own and
  with `DCONF_PROFILE`, and GDM's entries would have to be copied
  (**declared**, tried by the `nixos` session in isolation): too much to save
  a rebuild now and then.
- **KDE Plasma, Cinnamon, Xfce, Hyprland, Niri with Noctalia:** dropped in
  [0005](0005-cosmic.md), with the reasons there.

## Consequences

- **GNOME runs at work too**, on `norvegia` in place of COSMIC since
  2027-01-02, with the home active and foot's dark title bar (**declared**,
  the work NixOS session; GDM active, no failed unit and the Italian layout
  **measured** over SSH the same day). It diverges on one point: on battery
  it suspends after two hours, which the custodian confirmed. What needs the
  graphical session is still to be tried at the desk.
- The manual settings of the desktop go to zero: the panel, the PDF reader
  and the default browser were set by hand on each COSMIC host.
- **The bar is at the top.** GNOME has no setting to move it, only
  extensions, which I do not want for this. On a 21:9 height is the scarce
  dimension ([0001](0001-ultrawide-34-monitor.md)). It is a cost accepted
  with the default. The dash shows only in the overview,
  and is not missed (the custodian).
- There is no default key to move the focus by direction: Alt+Tab goes
  through the windows instead.
- **There is no notification area.** A program that lives there has no place
  to show itself: on `game` OpenRGB's window no longer starts at the login
  (**declared**, the `nixos` session, 2027-01-02).
- No extension is in use: each one is a dependency that a GNOME release can
  break.

## Revisit when

- GNOME offers vertical workspaces by itself, dots included: the reasons for
  them are above.
- Daily use on `deck` (touch, rotation, battery) or on `game` (NVIDIA) shows
  a problem: GNOME runs on both (**measured**, 2027-01-02, session and GDM up
  and no failed unit). The only note on their use so far is that GDM shows
  `deck`'s panel upright (**measured**, the custodian).
- Tiling is missed in real work, for a layout that two halves do not cover.
- Windows leaves my days: the main reason for the horizontal workspaces, and
  for several keys, leaves with it.

Connections:

- [0005 — COSMIC desktop](0005-cosmic.md)
- [0008 — Keyboard shortcuts](0008-keyboard-shortcuts.md)
- [0000 — Human-centered design as the criterion](0000-human-centered-design.md)
- [0001 — A 34" 21:9 monitor at 2560×1080](0001-ultrawide-34-monitor.md)
- [0012 — Terminal: foot with TUIOS](0012-terminal-tuios.md)
- [0004 — NixOS, with flakes and Home Manager](0004-nixos.md)
