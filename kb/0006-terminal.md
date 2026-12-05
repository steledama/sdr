---
status: superseded
---

# 0006 — Terminal: foot with herdr

Superseded by [0012](0012-terminal-tuios.md): foot stays, TUIOS replaces
herdr as the multiplexer.

- **Area:** terminal emulator, terminal multiplexer

## Context

Most of my work happens in a terminal: the shell (fish), the editor (Helix)
and, more and more, AI coding agents such as Claude Code and Codex, often
several at once. That makes the multiplexer more important than the
terminal emulator. The multiplexer holds the panes, the tabs and the
sessions. The emulator only has to draw them fast and stay out of the way.

I tried several emulators: WezTerm, Alacritty and Ghostty. Ghostty was
huge on disk, bigger than the whole window manager I used at the time
(**measured**, from memory). I was looking for something lean and
minimalist.

For multiplexers, the line went like this:

- **tmux** came first. It is the standard, scriptable and very light, but
  everything about it feels like the 2000s: the prefix-only keys, the
  configuration and the defaults.
- **Zellij** improved on it in every way: discoverable keys, good layouts,
  floating panes and plugins. I fell in love with it.
- **herdr** made the leap. It is a multiplexer built for the agent era: it
  knows which pane runs an agent and whether that agent is working, idle or
  blocked waiting for approval. Agents can drive it through a socket API.

## Decision

**foot as the terminal emulator, herdr as the multiplexer.**

- **foot** is small, fast and Wayland-native, and it does nothing more than
  draw the terminal. Its keys can be configured and it leaves free the
  combinations herdr needs, such as Ctrl+Tab (**measured**). COSMIC's own
  terminal captures Ctrl+Tab and its shortcuts cannot be configured, which
  is why foot is the one exception to COSMIC's apps (see
  [0005](0005-cosmic.md)).
- **herdr** gives me panes, tabs and workspaces, with sessions that survive
  a closed window and reattach from any terminal. On top of that:
  - **Agents at a glance.** A sidebar shows each agent's state, so I know
    which one needs me without visiting every pane.
  - **Agents talking to agents.** Through herdr's command line, one agent
    session can pass a message to another, on the same machine or in a
    pane connected by SSH to another machine (**measured**: this is how my
    home and work sessions coordinate).
  - **Ordinary multiplexer too.** It works as a plain tmux replacement when
    no agent is running.

![foot with herdr on the 21:9 monitor: the sidebar of spaces with each agent's state, Helix and a remote shell side by side](../screenshots/0006-herdr.png)

The sidebar shows every state at once: working (yellow), done (green,
full), idle (green, empty) and blocked on an approval (red). Color appears
only where attention is needed.

### herdr's theme: the selection must be seen, the text must lead

*Kind:* declared (see [0008](0008-keyboard-shortcuts.md) for the kinds).

The highlighted row in herdr's sidebar is the "you are here" signal. With
the popular Catppuccin theme it was practically invisible: the active row
had a contrast of **1.07:1** against the sidebar (**measured**). In Norman's
terms the system was not showing its state (see
[0000](0000-human-centered-design.md)). Looking back, I wonder how I worked with it
for so long.

Following the repository's rule (defaults first, customize only when
necessary) I measured all eleven built-in themes on foot's #242424
background (**measured**, from the colors herdr actually draws):

- Ten themes give the active row 1.0–1.8:1: catppuccin 1.06, tokyo-night
  1.04, rose-pine 1.02, gruvbox 1.20, vesper 1.23, kanagawa 1.31, one-dark
  1.28, dracula 1.43, solarized 1.61, nord 1.80. Soft palettes look
  beautiful at the visceral level and fail at the behavioral one, where the
  hours are spent.
- Only `terminal`, which draws with the terminal's own palette, makes the
  row visible (2.5:1, white text 6.2:1). But the row is gray, and the number
  of the active tab is dark gray on bright cyan at 2.3:1.

So the choice is `terminal` with the smallest set of overrides, and every
override has a reason:

- **The selection in COSMIC's tint, muted.** COSMIC's accent #63d0df is
  mixed 40% with the background and desaturated to 70%, giving #456367. A
  first attempt with a saturated blue (#1e7fa0, 3.4:1) was visible but
  shouted: the eye went to the bar, not to the words. The muted tone is
  softer against the background (2.4:1, still clearly visible) and leaves
  white text at 6.5:1, so the attention goes to the text. The bold text and
  the state icon also mark the selection, so the background does not have
  to do all the work.
- **The active tab in the same tint, lighter** (#65a2ab): same hue, same
  meaning. I tried the dark tone on the tab too, but herdr draws the tab
  number with the same color as the separators, and no gray reads well on
  both. The lighter tint keeps the number readable at a glance (2.2:1
  measured, readable in practice).
- **A background for inactive tabs** (#3a3a3a), so they still read as tabs.

The result is one signal for "selected" across the whole interface: COSMIC's
blue, muted, everywhere.

## Alternatives

- **WezTerm:** it wants to do too much. It brings its own tabs, panes and
  multiplexer, configured in Lua, which is the job herdr already does: two
  layers would compete for the same keys.
- **Alacritty, Ghostty:** good emulators, but each is heavier or does more
  than I need, since the multiplexer does the real work. Ghostty stood out
  for its disk footprint.
- **COSMIC Terminal:** integrated with the desktop, but it captures Ctrl+Tab
  and its shortcuts cannot be configured.
- **tmux:** still the gold standard for scripting and remote servers, and
  the lightest by far, about 6 MB against about 80 MB for Zellij on an empty
  session in one informal test (**declared**). Its ergonomics have aged.
- **Zellij:** the best general-purpose multiplexer I have used, but it does
  not know about agents.
- **TUIOS:** the newest arrival. It wants to be a *terminal window manager*,
  a whole workspace with three tiling modes, agent states and alerts, git
  worktrees and code review with notes (**declared**, by the project's own
  comparison). Something about it does not convince me: it seems to want to
  do too much. Tiling is already the desktop's job (0005), and review and
  worktrees belong to git and the editor. A tool that takes on the layers
  above and below it is harder to replace when one of them changes. It is
  young and I found no independent long-term review. *[to evaluate]*

## Consequences

- foot has no tabs or splits of its own, so everything goes through herdr.
  Without herdr, a bare foot window is a bare terminal.
- herdr is young and moves fast. It updates on the same channel as the AI
  agents, independently of the rest of the system (see
  [0004](0004-nixos.md)).
- The keys of herdr, the desktop and the browser are designed together so
  that the same gesture means the same thing (see
  [0008](0008-keyboard-shortcuts.md)).

## Revisit when

- herdr stalls, or Zellij or tmux gain real agent awareness.
- TUIOS matures and proves that a bigger scope does not cost reliability.
- foot falls behind on a terminal feature I need, such as a graphics
  protocol for an agent's images.

Connections:

- [0012 — Terminal: foot with TUIOS](0012-terminal-tuios.md)
- [0008 — Keyboard shortcuts](0008-keyboard-shortcuts.md)
- [0005 — COSMIC desktop](0005-cosmic.md)
- [0000 — Human-centered design as the criterion](0000-human-centered-design.md)
- [0004 — NixOS, with flakes and Home Manager](0004-nixos.md)
