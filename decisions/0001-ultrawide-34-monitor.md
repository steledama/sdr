---
status: proposed
---

# 0001 — A 34" 21:9 monitor at 2560×1080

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

A single **34" 21:9 monitor at 2560×1080**, driven by a laptop placed below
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

Why 2560×1080 and not the sharper 3440×1440:

- **It works at 1:1, with no scaling.** At about 82 ppi, text and interface
  are readable at desk distance at their native size. On a 3440×1440 panel
  at 34" the same text is about a quarter smaller, and enlarging it means
  fractional scaling, one more thing that can blur or break on Linux. Here
  a pixel is a pixel.
- **I am comfortable with it.** I use it every day and the text does not
  bother me (**measured**). Density is a number; comfort is what the person
  in the chair feels (see [0000](0000-human-centered-design.md)).
- **It is light on the laptop.** About 2.8 million pixels against about 5
  (**derived**): a small integrated GPU such as the MiniBook X's N150 drives
  it without effort.
- **It costs less**, and the money is better spent elsewhere.

## Alternatives

Pixel density of each option (**derived** from size and resolution):

- **34" 21:9 at 2560×1080 (chosen):** about 82 ppi and about 80 cm of
  width. Text is less sharp than on a dense panel, but readable at 1:1 with
  no scaling.
- **34" 21:9 at 3440×1440:** about 110 ppi and the same width. It is as
  sharp as a good 27" and shows more content, but it needs fractional
  scaling to be comfortable, costs more and weighs more on a small GPU.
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
- Text is coarser than on a high-density panel, so fonts and hinting
  matter more.
- The laptop's GPU must drive 2560×1080 smoothly, which every modern
  integrated GPU does with margin (**declared**).

## Revisit when

- Affordable high-density ultrawides, such as 5120×2160 at 34"–40", reach a
  sensible price and scale cleanly on Linux.
- My work stops involving several side-by-side contexts.
- Another form factor (a larger curved panel, or a different desk layout)
  keeps the "one surface" property while adding something I miss.

Connections:

- [0005 — COSMIC desktop](0005-cosmic.md)
- [0008 — Keyboard shortcuts](0008-keyboard-shortcuts.md)
- [0000 — Human-centered design as the criterion](0000-human-centered-design.md)
