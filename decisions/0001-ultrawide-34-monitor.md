# 0001 — A 34" 21:9 monitor at 3440×1440

- **Status:** proposed
- **Area:** hardware, display

## Context

I work mostly with wide spreadsheets, documentation, terminals and AI coding
agents side by side. Over the years I have used a single 16:9 monitor, two
monitors and a laptop screen on its own.

A dual-monitor setup gives more pixels, but it splits attention. A bezel
sits in the middle of your field of view, windows end up straddling two
screens, and there are two of everything to manage: focus, scaling, cables,
layouts. Space alone is not what I need. I need space I can think in.

## Decision

A single **34" 21:9 monitor at 3440×1440**, driven by a laptop placed below
it.

I think of it as a *cognitive* monitor rather than a productivity gadget:

- **One surface, one focus.** Nothing interrupts the field of view, so the
  eye moves over the content and never across hardware.
- **It invites vertical splits.** The extra width fits two or three columns
  comfortably: a browser next to an editor, a terminal next to its
  documentation, a spreadsheet next to the notes about it. A tiling desktop
  and a few keyboard shortcuts make those splits instant, and the shortcut
  workflow grows out of the monitor (see [0008](0008-keyboard-shortcuts.md)).
- **Wide sheets fit.** A wide spreadsheet shows its columns without
  horizontal scrolling. This was the original, practical reason, but in the
  end it was not the most important one.

My experience (**measured**, not universal): after working this way for a
while, going back to a 27" 16:9 feels cramped.

## Alternatives

Pixel density of each option (**derived** from size and resolution):

- **34" 21:9 at 3440×1440:** about 110 ppi and about 80 cm of width. It is
  as sharp as a good 27" and roughly a third wider.
- **34" 21:9 at 2560×1080:** about 82 ppi. It has the same width but text
  looks visibly coarse at desk distance. This is the trap of the cheap
  ultrawide.
- **27" 16:9 at 2560×1440:** about 109 ppi and about 60 cm of width. It is
  sharp, but it fits two columns at best.
- **Two 24" 16:9 panels at 1920×1080:** about 92 ppi, with a bezel in the
  middle and two screens to manage.
- **Larger or curved ultrawides (38"–49"):** more space, but at desk distance
  they push content to the edge of peripheral vision, and the laptop below
  stops being part of the same view. *[to evaluate]*

## Consequences

- Panels belong on the side, not on top or bottom: height is the scarce
  dimension, width is abundant. The desktop's panel stands vertically on
  the left (see [0005](0005-cosmic.md)).
- One cable from the laptop. The laptop stays portable and becomes a desktop
  when docked, so there is no second machine to keep in sync.
- The desktop environment must handle tiling and splits well. This
  constrains the desktop choice (see [0005](0005-cosmic.md)).
- Some full-screen content, such as 16:9 video and certain games, shows black
  bars at the sides.
- The laptop's GPU must drive 3440×1440 smoothly, which every modern
  integrated GPU does (**declared**).

## Revisit when

- Affordable high-density ultrawides, such as 5120×2160 at 34"–40", reach a
  sensible price and scale cleanly on Linux.
- My work stops involving several side-by-side contexts.
- Another form factor (a larger curved panel, or a different desk layout)
  keeps the "one surface" property while adding something I miss.
