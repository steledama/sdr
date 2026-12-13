---
status: proposed
---

# 0005 — COSMIC desktop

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
  configured (**measured**).
- **Written in Rust and actively maintained,** by a company (System76) that
  ships it on its own hardware (**declared**).

In one word: fantastic.

### The panel: vertical, on the left, workspaces in the middle

*Kind:* manual, in COSMIC's settings (see
[0008](0008-keyboard-shortcuts.md) for the kinds).

The panel stands vertically on the left edge, stretched to the screen's
edges, with the power applet at the top, the workspace widget in the
middle and the application library last at the bottom; the dock is off. Its size
(XS today) is left to each host, since it may change with the screen. On a wide screen, height is the scarce dimension and width is
abundant. A horizontal panel takes rows from every window. A vertical one
takes columns from a dimension the screen has in excess. On a 21:9 monitor
at 2560×1080, a strip of the same thickness costs about 2.4 times less of
the screen on the long side than on the short one (**derived**, 2560/1080).
Nothing is lost in function: clock, tray, launcher and workspaces are all
still there.

It also matches the keys. The workspaces form a vertical stack, and the up
and down arrows walk it (see [0008](0008-keyboard-shortcuts.md)), so the
gesture and the widget point in the same direction. herdr's sidebar of
spaces sits on the left too, so the eye finds navigation on the same side
at both levels. It works well even on a 16:10 laptop screen
(**measured**), and on a 21:9 it is the natural layout.

Three places on the panel are fixed, from top to bottom:

- **At the top, the power applet** (`CosmicAppletPower`): locking,
  logging out, suspending and shutting down sit at the start of the
  strip, where the eye begins.
- **In the middle, the workspaces**, as above.
- **At the bottom, last, the application library** (`CosmicPanelAppButton`),
  where Windows keeps its Start menu: someone coming from Windows looks
  for it there and finds it (see [0000](0000-human-centered-design.md)).
  It is also the way to open an application without the keyboard: on
  2026-12-13, with the default shortcuts gone, it was the only one left
  (see Consequences). With the dock off, the button is on no panel unless
  it is added.

The rest of the two wings is free and may follow the host (battery,
Bluetooth and so on). On deck, as an example, the top wing holds power
and clock; the bottom wing holds notifications, kept at the bottom on
purpose, then status area, battery, audio, Bluetooth, network and the
library (**measured**, from COSMIC's user file, 2026-12-13).

### Workspaces: vertical, never horizontal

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

### foot as the default terminal

*Kind:* manual, in COSMIC's settings, under default applications.

foot is chosen as the default terminal, for the reason given above, and the
default `Super + T` then opens it with no shortcut to change. For the
browser, the shortcut runs `xdg-open http://` and follows the system's
default handler. No such freedesktop standard exists for terminals, so
COSMIC writes the chosen command into its "Terminal" system action
(`Terminal: "foot"` in the shortcuts' `system_actions` file). The file looks
generated rather than hand-written (**derived** from its form).

### Tiling, look and clock: the same on every machine

*Kind:* manual, in COSMIC's settings.

A few more settings are part of how I work, not of one machine, so they
travel with me (chosen on 2026-12-11, against the list of non-default keys
**measured** on deck):

- **Tiling on by default, per workspace** (`autotile`, behaviour
  `PerWorkspace`): the keyboard-driven workflow is the starting point, and
  a workspace can still float.
- **Dark theme, compact density, small gaps and hint**: interface and
  header density compact, gaps between windows 4 instead of 8, active
  window hint 2 instead of 3. Less chrome, more room for the content.
- **24-hour clock** in the panel.

The rest stays with each host: panel size, keyboard layout, wallpaper,
screen-off and suspend timings (a rule of the `nixos` clients), and the
state that apps write on their own.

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

## Consequences

- COSMIC is young. Some applications and settings are less mature than
  GNOME's or KDE's, and bugs still show up.
- It has fewer extensions and themes than the established desktops. For a
  minimalist, that is mostly a feature.
- Much of COSMIC's configuration (panel, tiling, keyboard, shortcuts,
  displays) lives in its own settings files rather than in a declarative
  module. This is a tension with [0004](0004-nixos.md): the desktop is set
  from its panels, and those settings are copied between machines rather
  than declared. In practice they are few and take minutes to redo
  (**measured**). *[to evaluate as Nix support matures]*
- The way to declare them keeps a fixed part and a free part apart
  without conflict. COSMIC stores one file per key in `~/.config/cosmic`,
  and reads defaults from `share/cosmic` in the data directories
  (**measured** on deck). The chosen values are declared as defaults
  there, in the Home Manager profile, rather than as read-only links in
  the user's directory, so the Settings panel can still change any key
  locally, as TUIOS's common file does with `config.toml` (see
  [0012](0012-terminal-tuios.md)). Tried on deck with the 24-hour clock:
  with no user file the panel and Settings show the declared default;
  changed from Settings, COSMIC writes the user file, which wins; a Home
  Manager switch leaves it alone (**declared**, from the `nixos`
  knowledge base, commit d61fba5). The values are still written in
  COSMIC's internal format.
- That way has one condition. COSMIC reads a component's defaults from
  the first data directory that has its folder, and the Home Manager
  profile comes before the system: a declared folder hides the system's
  one whole, not key by key. Declaring a few shortcuts in
  `com.system76.CosmicSettings.Shortcuts` hid every default shortcut at
  the next session (`shortcuts defaults config error: NotFound` in the
  journal); the clock test could not show it, because its component has
  no system defaults. So the declared folder must also carry, without
  overriding the declared keys, every file the system provides for the
  same component (**declared**, from the `nixos` knowledge base, commit
  bd3c6f1, checked on deck and applied to game and neve).

## Revisit when

- COSMIC development stalls, or the project changes direction.
- A window manager grows a complete, homogeneous environment around it, for
  example Niri with a mature shell, while keeping its workflow.
- GNOME or KDE get native, first-class tiling and become noticeably lighter.

Connections:

- [0008 — Keyboard shortcuts](0008-keyboard-shortcuts.md)
- [0001 — A 34" 21:9 monitor at 2560×1080](0001-ultrawide-34-monitor.md)
- [0000 — Human-centered design as the criterion](0000-human-centered-design.md)
- [0004 — NixOS, with flakes and Home Manager](0004-nixos.md)
- [0012 — Terminal: foot with TUIOS](0012-terminal-tuios.md)
