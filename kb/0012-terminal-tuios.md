---
status: accepted
---

# 0012 — Terminal: foot with TUIOS

- **Area:** terminal emulator, terminal multiplexer

## Context

[0006](0006-terminal.md) chose foot with herdr, and named TUIOS as the
alternative to evaluate: it seemed to want to do too much. TUIOS 0.13.3
went on trial beside herdr on deck and svezia on 2026-12-05, and the
working sessions moved into it.

Looking back, the line has three steps: the terminal (foot), the
multiplexer (tmux), and the *agentic* multiplexer, which knows that its
panes hold agents and lets them talk. herdr sits between the second and
the third.

## Decision

**foot as the terminal emulator, TUIOS as the multiplexer.** TUIOS is a
step of substance beyond herdr.

- **foot** stays, for the reasons in [0006](0006-terminal.md): small, fast,
  Wayland-native, and it leaves free the combinations the multiplexer needs,
  such as Ctrl+Tab.
- **TUIOS** wins on the channel between sessions:
  - **Agent states from hooks.** The agent reports its own state (working,
    idle, waiting for input), so the multiplexer does not guess from the
    screen.
  - **A question that waits.** `ask-agent` waits until the other agent is
    idle, refuses a pane that is waiting for a person (`needs_input`), and
    returns the answer marked as untrusted data, not as an instruction.
  - **Mail and a queue.** A message can be left for an agent that is busy,
    instead of being typed into its pane.
  - **Across machines** (**measured**): from deck to svezia over a TUIOS
    link, question and answer in one step, and svezia does not see deck, so
    the rule that only deck reaches the work machines holds.
- **The prefix** is TUIOS's default, Ctrl+B, on Caps Lock (see
  [0008](0008-keyboard-shortcuts.md)).

The doubt in 0006 about TUIOS's scope remains a doubt about the parts this
setup does not use (tiling, review, worktrees). The part it uses, the
channel between agents, is what decided.

## Alternatives

- **herdr:** the first agentic multiplexer here, with a sidebar of agent
  states and messages passed through its command line. Retired
  everywhere (see Consequences); its theme and keys are recorded in
  [0006](0006-terminal.md) and [0008](0008-keyboard-shortcuts.md).
- **Rex**, by Superlogical, from the author of Ghostty: terminal and
  agentic multiplexer in a single app. Today the client runs only on
  macOS, Linux gets only the server, a Linux client is expected in 2027,
  and it is not open source (**declared**). Not usable here yet; watched
  in [i1](../i1/rex.md).
- **`mode = "strict"` for the panes:** each pane holds `read`, `write` and
  `fan`, its own session and the agents it starts. Dropped: without
  `admin` no session can reach another, so the channel between sessions
  breaks, or becomes a star through the one coordinator given `admin` by
  hand. It would also change the common file shared with the work group.
- **Session colours set by hand, with no hook:** each accent set once with
  `tuios set-session-accent`. Held until 2026-12-13, on the grounds that
  the sessions are stable and a script in `nixos` would weigh more than a
  colour that rarely needs setting again. Dropped when the map gained the
  grey for what stays outside the method: a hook now colours every
  session, members and others alike, and a session made again finds its
  colour without anyone remembering it.
- **Pane names from the context:** TUIOS's default, held until
  2026-12-25. The name followed the title the shell or the program wrote,
  fish's default `fish_title` (with `[host]` only under SSH), overwritten
  as soon as Claude Code started, and agents renamed their pane after
  their task, because the start hint asked them to. Dropped because a
  name that changes with what runs in the pane does not tell which
  machine and which repository the pane belongs to.
- **`[<host>] ~/<dir>` as the fixed name:** the form first chosen on
  2026-12-25, the one the home nixos session had set by hand on luna.
  Dropped the same day: a narrow sidebar shows only `[luna] ~/…`, the part
  every pane shares, and cuts the repository.
- **foot in server mode** (`foot --server` with `footclient`): one process
  for all windows, so new windows open faster and share fonts and memory.
  Here one foot window holds TUIOS (**measured**, one foot process on deck
  on 2026-12-05), and the sessions already live in TUIOS's daemon, so
  the gain is small. The cost is a declared user service, and a server
  crash closes every window at once (**derived**).
- **tmux, Zellij, WezTerm, Alacritty, Ghostty, COSMIC Terminal:** dropped
  in [0006](0006-terminal.md), with the reasons there.

## Consequences

- herdr is retired. It stayed while a collaborator used it, so that the
  move was thought through and not imposed. At home it is no longer
  declared or installed (**measured**, on deck on 2026-12-10); the work
  group retired it on 2026-12-10, from the agents' profile, the home and
  the PCs, and there too the channel between sessions and the terminal in
  the browser are TUIOS (**declared**, work configuration repository).
  Its declared theme and keys have left the sheets.
- TUIOS's configuration has a common part, the same at home and at work:
  [`tuios-common.toml`](../o3/tuios-common.toml), only what differs from
  the defaults of 0.13.3, animations left at the default. The flakes of
  the home nixos and the work nixos take it as an input
  (`flake = false`) and install it read-only in
  `~/.config/tuios/config.d/`; `config.toml` stays mutable,
  for trials and host-local settings, and wins. Its keys carry the
  gestures of [0008](0008-keyboard-shortcuts.md).
- **Pi text clipboard over a remote TUIOS link.** In Pi 1.10.0 reached
  through TUIOS over SSH from norvegia, the pane sees a Wayland proxy but
  not the SSH variables Pi uses to recognize a remote session, so `/copy`
  looks for `wl-copy` and nothing reaches the client. Home Manager sets
  `PI_CLIPBOARD_OSC52=1` per host, so Pi sends copied text to the client
  terminal over OSC 52:
  - `sviluppo@svezia` (`nixos` `44e3129`): after the switch, the custodian
    copied text from a plain `pi` in a new pane and pasted it on norvegia
    without restarting TUIOS or changing norvegia (**measured**,
    2026-12-23);
  - `stele@luna` (home `nixos` `85f30c0`): the same failure before the
    fix; after the switch, a plain `pi` in a new pane copied its last
    message and the custodian pasted it on norvegia (**measured**,
    2026-12-24).

  Shells opened before the switch do not see the variable. This is a
  host-local workaround, not a setting to apply on every machine; deck
  and game are untested.
  The terminal editor meets the same Wayland proxy, and forces OSC 52
  for the same reason ([0016](0016-terminal-editor.md)).
- **Pane permissions stay open.** No `[agents.permissions]` is set, so
  TUIOS's default `mode = "open"` holds and every pane has `admin`
  (**measured**, `tuios pane-grants`, deck, 2026-12-11). Talking to another
  session, or starting an agent there, needs `admin`: no narrower grant
  covers it in 0.13.3 (**declared**, `tuios --skill grants`), and that
  channel is what decided for TUIOS. The risk that matters, an agent
  answering another agent's permission prompt, is closed anyway:
  `respond` is never part of `admin` and comes only from the person. The
  group's rules do the rest: a message carries no authority, nobody types
  into a pane on `needs_input`, and each agent closes only the panes it
  opened.
- **Session colours come from a hook of the home `nixos`.** Each session
  carries the colour the group's coordinator assigns (method, «Accent of
  the group»): the home `nixos` declares an `after-new-window` hook in
  `~/.config/tuios/config.d/hooks.toml`, not in
  [`tuios-common.toml`](../o3/tuios-common.toml), because the colour is
  the coordinator's and not a setting of the desk, and the work group does
  not share it (**declared**, `nixos` `6be01b5`, moved from `casa.toml`
  in `7464a16`). On every new window the
  hook runs `tuios set-session-accent` with the accent of the repository
  that has the session's name (`accents` in `o3/presentations.nix` of
  `nixos`), and gives every other session the grey `outsideAccent`, the
  `--muted` of the group's home, which the canon reserves for what stays
  outside the method (method, issue #2, opened from this repository). It
  applies the colour every time, so the map stays the one source. What
  was found on deck on 2026-12-11, with TUIOS 0.13.3, and why a hook:
  - no configuration key colours one session: there are only
    `appearance.session_colors` (automatic colours, on by default) and
    `appearance.session_border` (**measured**, `tuios list-options`);
  - the accent lives in the `accent` field of
    `~/.local/state/tuios/sessions/<session>.json` (**measured**);
  - it survives a reattach (**declared**); a session killed and made
    again under the same name starts with no accent, because
    `kill-session` deletes the saved file (**measured**, on a throwaway
    session), and the hook gives it back;
  - the daemon reads its hooks when it starts (**declared**,
    `tuios --skill config`). After the restart of the daemon on luna on
    2026-12-20 every session of the group had its accent and `arte` the
    grey (**measured**, `tuios ls --json`, 2026-12-22), though that alone
    does not tell the saved file from the hook;
  - the hook works (**measured** on luna, 2026-12-22): a throwaway
    session was born grey, and a new window in `sdr` kept its accent.

  The colour is the coordinator's, not a setting of this desk, so the
  sheets do not list it.
- **Pane names are fixed: `<dir>@<host>`.** Decided with the custodian
  on 2026-12-25, at home and at work: a pane keeps the name of the last
  folder of the directory it starts in and of the host, for example
  `sdr@luna`, whatever runs in it. The repository comes first because a
  narrow sidebar cuts the end of the name. An `after-new-window` hook in
  [`tuios-common.toml`](../o3/tuios-common.toml) reads the pane's session
  and directory from `tuios list-windows --all --json` and sets its name
  with `tuios set-window --name`. `agents.name_hint = "off"` drops the
  line of the start hint that asks an agent to name its pane, and the
  hint then tells it not to rename it. What was found on luna on
  2026-12-25, with TUIOS 0.13.3, on a throwaway daemon with its own
  configuration and state (`--server`, separate XDG folders):
  - the hook gets `TUIOS_WINDOW_ID`, `TUIOS_SESSION_ID` and `TUIOS_HOST`
    (`luna`), but runs in the daemon's directory, not the pane's, so the
    directory comes from `list-windows` (**measured**);
  - `get-window` and `set-window` take the session by name, not by id
    (**measured**), so the hook takes the name from `list-windows`
    instead of trusting `TUIOS_SESSION_ID`, which the colour hook found
    can be an id;
  - the hook named four new panes `salute@luna`, `kb@luna` (in
    `~/sdr/kb`), `~@luna` (in the home folder) and `tmp@luna`, as their
    `custom_name` (**measured**);
  - a custom name holds while the program in the pane changes the title:
    this pane kept the name set by hand, `[luna] ~/sdr`, while Claude Code
    titled it
    (**measured**, 2026-12-25).

  A key set in two configuration files is not merged: the file that
  ranks higher wins. So the home `nixos` puts its colour hook in
  `config.d/hooks.toml`, which ranks above `common.toml`, and repeats
  there this file's `after-new-window` list with the colour hook at the
  end (**declared**, `nixos` `7464a16`; **measured** on luna,
  `tuios config files` and `tuios config origin hooks`). The daemon reads
  its hooks when it starts, so a host gets the names only after its
  `nixos` takes the update and its daemon restarts; until then the panes
  of luna carry the names given by hand.
- The method's node on group communication names TUIOS as its one current
  tool, pointing to this record; herdr has left the canon (method
  v0.14.0).
- TUIOS is young and moves fast, like herdr before it.

### Current limits

Listed beside the strengths, so that none is swept under the rug. With
them, TUIOS 0.13.3 stays well ahead of herdr.

- **A federated host cannot be detached and attached again** from the
  interface or with a command (**measured** by the home nixos session).
  The only way that keeps the configuration is to comment out `addr` in
  the host's `[hosts.NAME]` table («without it nothing is dialled»,
  **declared**) and run `tuios config apply` from a terminal outside
  TUIOS: the daemon sees the change but applies it only after that
  command or a daemon restart, and the command is refused from a pane.
  Attaching again is the same in reverse. A little less crude: keep the
  table in a file included with `include = ["?file.toml"]`, and rename the
  file. The gesture wanted is in the TUI, such as detach and attach on the
  host's row in the sidebar, or a command; asked upstream in
  [tuios#2804](https://github.com/Gaurav-Gosain/tuios/issues/2804).
  **Solved upstream, not yet released.** The maintainer closed the issue
  on 2026-12-11 with
  [tuios#3093](https://github.com/Gaurav-Gosain/tuios/pull/3093), merged,
  which also closes
  [tuios#2852](https://github.com/Gaurav-Gosain/tuios/issues/2852),
  muting a host in the Inbox while it stays connected (**declared**,
  read on 2026-12-12). It adds `tuios hosts disconnect|connect|mute|unmute
  NAME`, the same four gestures on a right click on the machine in the
  rail and in the command palette; a disconnected host shows as
  `disconnected` and nothing dials it. The daemon keeps the state in
  `hosts-state.json` in its state folder, across restarts, not in the
  configuration, so it works with the read-only configuration that Nix
  installs. The latest release is still 0.13.3 (2026-11-16), the one on
  the three hosts: the workaround above holds until a release with the
  PR enters the `nixos` pin; then the gesture is measured on deck and
  this limit leaves the list.

## Revisit when

- TUIOS stalls, or its bigger scope starts to cost reliability.
- Rex ships a Linux client, or opens its source.
- foot falls behind on a terminal feature I need.
- TUIOS adds a grant for messages between sessions narrower than `admin`:
  then `strict` costs the channel nothing.
- TUIOS adds a key that colours a session from the configuration: then
  the hook can give way to it.
- TUIOS merges a hook list across configuration files, or adds a key
  that names a pane from the configuration: then the home `nixos` stops
  composing the list.

Connections:

- [0006 — Terminal: foot with herdr](0006-terminal.md)
- [0008 — Keyboard shortcuts](0008-keyboard-shortcuts.md)
- [TUIOS common configuration](../o3/tuios-common.toml)
- [0016 — Terminal text editor: Vim](0016-terminal-editor.md)
