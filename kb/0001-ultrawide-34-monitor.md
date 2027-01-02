---
status: accepted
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

A single **34" 21:9 monitor at 2560×1080** at eye level, driven by a
laptop placed below it, whose own screen is a **secondary surface**. It is
the setup I recommend: for these needs it is the most balanced, and I feel
no need to change or improve it (**measured**, in daily use).

I think of it as a *cognitive* monitor rather than a productivity gadget:

- **One surface, one focus.** Nothing interrupts the field of view, so the
  eye moves over the content and never across hardware.
- **It invites vertical splits.** The extra width fits two or three columns
  comfortably: a browser next to an editor, a terminal next to its
  documentation, a spreadsheet next to the notes about it. Two keys that
  place a window on each half make those splits instant, and the shortcut
  workflow grows out of the monitor (see [0008](0008-keyboard-shortcuts.md)).
- **Wide sheets fit.** A wide spreadsheet shows its columns without
  horizontal scrolling. This was the original, practical reason, but in the
  end it was not the most important one.
- **It asks for vertical workspaces.** Switching between them would scroll
  the short side of the screen, not the long one, so the eye would travel
  little. They are horizontal all the same: the vertical ones were tried on
  this monitor and cost too much customization (see [0019](0019-gnome.md)).
- **A secondary surface below.** The laptop's screen, smaller and lower,
  holds work kept apart from the main task: a chat, a terminal on a
  peripheral host. Reaching it takes a slight lowering of the gaze: not
  optimal, but a support, and it keeps the main surface free. It does not
  split the field of view the way two equal panels side by side do: it
  sits outside the main field and separates tasks by role.
- **Mobility.** Undocked, the laptop is the whole workstation, anywhere.

My reading of why it works (**measured** as experience on this desk, not a
claim about human vision in general): the width fills the lateral field of
view, and two or three vertical columns make natural, moderate
multitasking.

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
  middle and two screens to manage. Two equal panels side by side compete
  for the main field of view; the laptop's screen below is subordinate to
  the main one, and that is the difference.
- **A mini PC driving the same 34":** the same main surface, but it loses
  mobility and the secondary surface below.
- **Larger or curved ultrawides (38"–49"):** dropped. More space, but at
  desk distance they push content to the edge of peripheral vision, and a
  larger, often taller panel pushes the laptop's screen further down or out
  of view, losing the secondary surface. The 34" leaves no lack of space
  felt (**measured**).

## Consequences

- Panels belong on the side, not on top or bottom: height is the scarce
  dimension, width is abundant. COSMIC's stood on the left
  ([0005](0005-cosmic.md)); GNOME's bar is at the top and has no setting to
  move it, a cost accepted in [0019](0019-gnome.md).
- One cable from the laptop. The laptop stays portable and becomes a desktop
  when docked, so there is no second machine to keep in sync.
- The desktop environment must handle splits well. This constrains the
  desktop choice: halves are enough in practice (see
  [0019](0019-gnome.md)).
- Some full-screen content, such as 16:9 video and certain games, shows black
  bars at the sides.
- Text is coarser than on a high-density panel, so fonts and hinting
  matter more.
- **Where it stands.** The 34" is on two desks: at work, on `norvegia`,
  and at home, on `game`, the children's tower (**declared**, by the
  custodian, 2026-12-29). The desk of `luna`, the home server
  ([0009](0009-home-server-k17.md)), does not follow this record: it has a
  27" at 1920×1080 and a 43" at 3840×2160 shared with the PS5
  (**measured** on `luna`, 2026-12-29, the two outputs; **declared**, home
  configuration repository, the models and the PS5).
- The laptop's GPU must drive 2560×1080 smoothly, which every modern
  integrated GPU does with margin (**declared**).

## Revisit when

- Affordable high-density ultrawides, such as 5120×2160 at 34"–40", reach a
  sensible price and scale cleanly on Linux.
- My work stops involving several side-by-side contexts.
- Another form factor (a larger curved panel, or a different desk layout)
  keeps the "one surface" property while adding something I miss.

Connections:

- [0019 — GNOME desktop](0019-gnome.md)
- [0008 — Keyboard shortcuts](0008-keyboard-shortcuts.md)
- [0005 — COSMIC desktop](0005-cosmic.md)
- [0000 — Human-centered design as the criterion](0000-human-centered-design.md)
- [0009 — Home server: a GMKtec K17 with Lunar Lake at pole B](0009-home-server-k17.md)
