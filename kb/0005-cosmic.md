---
status: superseded
---

# 0005 — COSMIC desktop

Superseded by [0019](0019-gnome.md): measured, GNOME is the lighter of the
two, its keys match those of Windows, and the native tiling was hardly used.
The reasons for vertical workspaces below still hold: 0019 weighs them
against the consistency with Windows, and keeps the question open.

- **Area:** desktop environment

## Context

I have always preferred GNOME. I tried KDE only briefly. I have always liked
a minimalist look, but in the end both of them feel elephantine to me.

Looking for minimalism, I tried Cinnamon and, back in the day, Xfce. Then I
fell in love with window managers, tiling window managers in particular,
and with a workflow that tries to be keyboard-driven. I tried Hyprland, and
I fell in love with Niri, with the Noctalia shell on top.

With a window manager, though, you really do everything yourself. You write
lines and lines of configuration and you still never get a homogeneous,
complete environment. Small comforts are missing too, such as changing the
monitor setup from a panel when you dock or undock the laptop (see
[0001](0001-ultrawide-34-monitor.md)).

## Decision

**COSMIC, on every machine with a screen.**

For me it is the right balance between a full desktop and a window manager:

- **Minimalist and modern.** It looks clean and it is light, without
  GNOME's or KDE's weight.
- **Floating or tiling, natively.** Traditional floating windows and tiling
  are an integrated, built-in choice, not an extension or a separate
  program. The keyboard-driven workflow of a tiling window manager is there
  when I want it (see [0008](0008-keyboard-shortcuts.md)), and floating windows
  are one toggle away.
- **Complete and homogeneous.** The compositor, panel, launcher, login
  screen, settings, display configuration and basic apps (files, images,
  video, PDF, editor, screenshots) come from the same project, look the same
  and work together. I do not assemble the desktop out of parts. The one
  exception is the terminal: I use foot, because COSMIC's terminal captures
  Ctrl+Tab, which my terminal multiplexer needs, and its shortcuts cannot be
  configured (**measured**; see [0012](0012-terminal-tuios.md)).
- **Written in Rust and actively maintained,** by a company (System76) that
  ships it on its own hardware (**declared**).

In one word: fantastic.

### The panel: on the left, as a guideline

*Kind:* manual, in COSMIC's settings (see
[0008](0008-keyboard-shortcuts.md) for the kinds); a guideline, not a
fixed layout.

As a guideline, the panel stands vertically on the left edge, and it
carries the workspace widget. On a wide screen, height is the scarce
dimension and width is abundant. A horizontal panel takes rows from every
window. A vertical one takes columns from a dimension the screen has in
excess. On a 21:9 monitor at 2560×1080, a strip of the same thickness
costs about 2.4 times less of the screen along the short side, on the
left, than along the long one, at the top or bottom (**derived**,
2560/1080). Nothing is lost in function: clock,
tray, launcher and workspaces are all still there.

It also matches the keys. The workspaces form a vertical stack, and the up
and down arrows walk it (see [0008](0008-keyboard-shortcuts.md)), so the
gesture and the widget point in the same direction. TUIOS's sidebar of
sessions sits on the left too, so the eye finds navigation on the same
side at both levels. It works well even on a 16:10 laptop screen
(**measured**), and on a 21:9 it is the natural layout.

Everything else on the panel is free and set by hand on each host: its
size, whether it reaches the edges, which applets it holds and in what
order, and the dock. The fixed places it had until 2026-12-16 are in
Alternatives.

### Workspaces: vertical, never horizontal, shown in the panel

This and the panel on the left are the two indications that hold on every
host, both for cognitive affordance; the rest of the desktop is free (see
below).

*Kind:* none: vertical workspaces are COSMIC's default, kept on purpose,
so they cost no setup (**measured**: no home machine stores the setting).
They are recorded here because the choice is what must not change.

Picture the opposite: a vertical widget while the workspaces slide
horizontally. The widget says "up and down", the screen moves left and
right, and every switch asks the brain to translate one into the other. In
Norman's terms it is a broken *mapping*, a cognitive nightmare repeated many
times a day (see [0000](0000-human-centered-design.md)).

On a 21:9 screen there is a second cost. Animations are not optional: they
are *feedback*. A workspace sliding in shows where you came from and where
you are, and keeps the spatial model in your head up to date. But a
horizontal slide on a 2560×1080 screen travels 2560 pixels, while a vertical
one travels 1080, about 2.4 times less (**derived**). With the same
duration the horizontal motion is 2.4 times faster and harder to follow.
With the same speed it takes 2.4 times longer, which is time spent waiting
on every switch. Either way it makes no sense. Vertical workspaces give the
shortest path, the clearest feedback and the same direction as the widget
and the keys.

### foot from Super+Enter

*Kind:* declared, a custom shortcut that Home Manager installs as a
COSMIC default (see [0008](0008-keyboard-shortcuts.md)).

foot, for the reason given above, opens from `Super + Enter`, a custom
shortcut that runs `foot` (decided by the custodian on 2026-12-16). It was
set by hand on every host until 2026-12-25, when the custodian chose to
declare it: Home Manager installs it in the profile's `share/cosmic`, as a
default that Settings can still override (see Alternatives for the way).
`Super + T` no longer opens the terminal, and
COSMIC's "Terminal" system action is no longer changed. The earlier way is
in Alternatives.

### COSMIC's own applications

*Kind:* default: they come with the desktop. Two adjustments are
declared: the Media Player's codecs, and COSMIC's terminal left out. One is
manual: the application that opens PDF files.

COSMIC's own applications are the desk's everyday tools: Files, Text
Editor, Viewer, Media Player, Document Reader, System Monitor and
Screenshot, with Settings (decided by the custodian on 2026-12-25). They
are young, minimal, integrated with the desktop and with each other,
light, and none duplicates another; for the custodian's needs they are
enough. They are one more reason for COSMIC: choosing the desktop also
chooses them, with nothing to install and three things to adjust, below. A
separate program for one of these jobs needs a reason in the
[applications inventory](0018-applications.md).

The first is `gst-libav` for the Media Player, since a player must read
the common video formats. As nixpkgs packages it, the player leaves the
plugin out: films with AC3 audio are silent and XviD videos have no
picture. With `gst-libav` both decode (**measured** on `luna` by the
`nixos` session, 2026-12-27), and they play in the player (**declared**,
the custodian). A Home Manager launcher, common to the three hosts, comes
before the system's `cosmic-player` in the path and adds only the plugin's
path (`nixos` commit 5eac905, `o3/modules/home/gui-apps.nix`).

The second is COSMIC's terminal, excluded from the system packages since
the terminal is foot (`o3/modules/system/cosmic.nix`).

The third is by hand. COSMIC's own list opens PDF and TIFF files with
Evince, which is not installed (**measured** on `luna`,
`cosmic-mimeapps.list`, 2026-12-30), so Document Reader is chosen for PDF
once, in the Settings of each host. The file associations were declared
until 2027-01-02 (see Alternatives).

### The application library: graphical applications only

*Kind:* declared, a common Home Manager module (`nixos` commit e15f339,
`o3/modules/home/launcher.nix`).

The application library and the launcher show only graphical
applications (decided by the custodian on 2026-12-25). A program for the
terminal is opened from foot, inside TUIOS, like every other; it has no
entry of its own, TUIOS included. The module reads every entry of the
home's packages and writes a hidden copy (`NoDisplay=true`) of each one
that opens a terminal (`Terminal=true`) or names a program its own
package does not contain (a `TryExec` with no binary, as GVim in a Vim
built without a GUI), in `~/.local/share/applications`, which comes
before the profile. The entries are hidden, not removed, so they still
open files. On `luna` it took exactly btop, lftp, Vim and GVim; none of
the system packages falls under the rule (**declared**, from the `nixos`
session). Vim, GVim, btop, lftp and TUIOS are gone from both the library
and the launcher (**measured** by the custodian on `luna`, 2026-12-25).
A new package with a terminal entry is hidden on its own.

Two system entries are removed by name: foot's Client and Server, since
foot's server mode was dropped ([0012](0012-terminal-tuios.md)), so the
library shows Foot alone. They are taken out of the system path
(`environment.extraSetup`, `nixos` commit 9800fda), not hidden, since
they open no file type; after the rebuild only `foot.desktop` is left
(**measured** on `luna`, 2026-12-25). The other system entries stay on purpose:
Print management (CUPS's web page), the NixOS Manual and the advanced
network configuration (decided by the custodian on 2026-12-25).

A headless query to `pop-launcher` still lists Vim, GVim, btop and lftp
(**measured**): it is not a check of what the library and the launcher
show, which is the custodian's look.

### Everything else: free, per host

*Kind:* none: set by hand from Settings on each host, and recorded
nowhere.

On 2026-12-16 the custodian chose direct control of the desktop, without
harnessing it. Beyond vertical workspaces with the panel's widget, the
panel on the left as a guideline, the two declared shortcuts (foot on
Super+Enter, the screen off on Super+Shift+O), the library's rule and the
three adjustments to COSMIC's applications, COSMIC's settings are free:
tiling, theme, density, gaps, clock, panel size and applets, keyboard
layout, wallpaper, and the state that apps write on their own are chosen on each host from Settings. Screen-off and
suspend timings stay a rule of the `nixos` clients.

## Alternatives

- **GNOME:** my long-time favorite and minimalist in look, but elephantine
  underneath, and tiling needs extensions that break with each release.
- **KDE Plasma:** powerful and configurable, but heavy, and too many knobs
  for my taste. I used it only briefly.
- **Cinnamon, Xfce:** lighter traditional desktops, without native tiling.
- **Hyprland:** a beautiful tiling compositor, but everything is up to you.
- **Niri with Noctalia:** I loved its scrollable tiling. Still, the
  environment around it is something you assemble yourself, line by line,
  and it never becomes fully homogeneous.
- **A fixed set of universal settings** (2026-12-11 to 2026-12-16):
  tiling on by default per workspace; dark theme, compact density, gaps 4
  instead of 8, active window hint 2 instead of 3; 24-hour clock; and
  three fixed places on the panel, edge to edge with the dock off: the
  power applet at the top, the workspaces in the middle, the application
  library last at the bottom, where someone coming from Windows looks for
  its Start menu (see [0000](0000-human-centered-design.md)). They were
  chosen against the non-default keys **measured** on deck. Dropped
  because the custodian wants direct control of the desktop rather than a
  harness: they are taste, not affordance, and each host sets them in
  minutes. Only the vertical workspaces with their widget and the panel
  on the left stay, the two choices whose mapping the eye and the keys
  depend on.
- **Declaring the settings in Nix:** the fixed set was declared in
  `nixos` (commit 52728a3) as defaults in the Home Manager profile, under
  `share/cosmic` in the data directories, so that Settings could still
  change any key and COSMIC's user file in `~/.config/cosmic` would win.
  Tried on deck with the 24-hour clock, it worked (commit d61fba5). It
  has one condition: COSMIC reads a component's defaults from the first
  data directory that has its folder, so a declared folder hides the
  system's one whole, and must carry every system file of that component
  (declaring a few shortcuts hid every default one, commit bd3c6f1).
  Removed with the fixed set (commit 8f753d9): with nothing universal
  left beyond defaults and two indications, there is nothing to declare
  (**declared**, from the `nixos` knowledge base). The way returned on
  2026-12-25 for the two custom shortcuts alone: the shortcuts' `custom`
  file sits in the Home Manager profile's `share/cosmic`, next to copies
  of the `defaults` and `system_actions` files from the COSMIC packages,
  which meet the condition (`nixos` commit c2ef2ea, **declared**, from the
  `nixos` session). Settings stay free: the user file they write still
  wins, and the declaration serves new hosts.
- **foot as the default terminal behind Super+T** (until 2026-12-16):
  foot chosen under default applications, so that the default `Super + T`
  opened it with no shortcut to change. Dropped because a custom
  shortcut on Super+Enter is more practical than changing that system
  action (**declared**, the custodian's choice). This record said that
  COSMIC writes the chosen terminal into the "Terminal" system action of
  the shortcuts' `system_actions` file (**derived** from its form). It
  does not: the installed file holds `Terminal: "cosmic-term"`, no user
  copy exists, and the Default applications page saves the choice in
  `x-scheme-handler/terminal` of `mimeapps.list` (**measured** on `luna`,
  2026-12-25). `cosmic-term` is not installed, so Super+T opens nothing,
  and the custodian leaves it so.
- **foot declared as the default terminal** (2026-12-25, one day):
  `x-scheme-handler/terminal=foot.desktop` in Home Manager's
  `mimeapps.list`, so that the choice in Settings, which Home Manager
  keeps read-only, would hold, and in the hope that entries with
  `Terminal=true` would start in foot. A test entry with `Terminal=true`
  opened nothing from the launcher or the library (**measured** on
  `luna`, the custodian's clicks). Dropped: nothing else is known to use
  it, Settings showed Foot anyway as the only terminal installed, and
  with the library rule no entry needs a terminal.
- **Hiding or wrapping entries one program at a time** (until
  2026-12-25): a `NoDisplay` entry per program (btop, Vim, GVim) and an
  entry of our own that runs `foot lftp` with `Terminal=false`, the only
  terminal app that started from the library. Dropped for the generic
  rule above: one module instead of one entry per program, and a new
  package needs nothing.
- **File associations declared in Home Manager** (until 2027-01-02): PDF
  to Document Reader, TIFF, WebP and AVIF to Viewer, and the web to
  Chromium, in a `mimeapps.list` imposed with `force`. Dropped (`nixos`
  commit 8d4a7ce; the work configuration did the same, **declared**, the
  custodian): the file was read-only, so it took the choice away from
  Settings, against the fourth rule of [0004](0004-nixos.md), and it
  corrected a list of COSMIC's that is not in use during the GNOME trial.
- **`xdg-terminal-exec`** (until 2026-12-25): a system package
  registered to open entries with `Terminal=true` in foot. The launcher
  does not use it, and with the rule above no entry needs a terminal:
  removed, with its `/etc/xdg/xdg-terminals.list` (`nixos` commit
  9800fda).

## Consequences

- COSMIC is young. Some applications and settings are less mature than
  GNOME's or KDE's, and bugs still show up.
- It has fewer extensions and themes than the established desktops. For a
  minimalist, that is mostly a feature.
- Much of COSMIC's configuration (panel, tiling, keyboard, shortcuts,
  displays) lives in its own settings files rather than in a declarative
  module. This is a tension with [0004](0004-nixos.md), settled on
  2026-12-16 on the desktop's side: COSMIC is set by hand from its panels
  on each host (see Alternatives). On 2026-12-25 the two custom
  shortcuts, Super+Enter for foot and Super+Shift+O to turn the screen
  off, moved to the declared side, as defaults that Settings can override
  (see [0008](0008-keyboard-shortcuts.md)). What every host still repeats
  by hand is the panel on the left with the workspace widget, and the
  choice of the browser and of the PDF reader.

## Revisit when

- nixpkgs packages COSMIC's Media Player with `gst-libav`: the launcher
  goes away.
- COSMIC development stalls, or the project changes direction.
- A window manager grows a complete, homogeneous environment around it, for
  example Niri with a mature shell, while keeping its workflow.
- GNOME or KDE get native, first-class tiling and become noticeably lighter.

Connections:

- [0008 — Keyboard shortcuts](0008-keyboard-shortcuts.md)
- [0019 — GNOME desktop](0019-gnome.md)
- [0000 — Human-centered design as the criterion](0000-human-centered-design.md)
- [0012 — Terminal: foot with TUIOS](0012-terminal-tuios.md)
- [0004 — NixOS, with flakes and Home Manager](0004-nixos.md)
- [0018 — Applications](0018-applications.md)
- [0001 — A 34" 21:9 monitor at 2560×1080](0001-ultrawide-34-monitor.md)
