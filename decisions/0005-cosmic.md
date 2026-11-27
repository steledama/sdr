# 0005 — COSMIC desktop

- **Status:** proposed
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
  when I want it (see the future record on shortcuts), and floating windows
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

## Revisit when

- COSMIC development stalls, or the project changes direction.
- A window manager grows a complete, homogeneous environment around it, for
  example Niri with a mature shell, while keeping its workflow.
- GNOME or KDE get native, first-class tiling and become noticeably lighter.
