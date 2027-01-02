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
- **GNOME's terminals, Console and Ptyxis:** considered on 2027-01-02, once
  the desktop became GNOME ([0019](0019-gnome.md)), from their sources and
  not in use. Both draw with VTE, which recognizes OSC 52 and ignores it
  (**measured**, read in the code of VTE 0.84.1), and the copy from a remote
  program to the local clipboard rests on OSC 52: Vim
  ([0016](0016-terminal-editor.md)) and Pi, below. Console 51 also keeps
  Ctrl+Tab for its tabs (**measured**, its shortcuts dialog), the defect that
  ruled out COSMIC's. Ptyxis 50.1 leaves Ctrl+Tab free, but its tabs and
  profiles repeat what TUIOS does. Size is no argument: 5 and 6 MB more on
  `luna` (**measured**). foot is a different application, not a change to the
  shell, so it does not go against GNOME's design; the cost is a look less
  integrated. Not verified: whether TUIOS writes the local clipboard by
  itself, which would make OSC 52 weigh less.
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
  the defaults of 0.14.0, animations left at the default. The flakes of
  the home nixos and the work nixos take it as an input
  (`flake = false`) and install it read-only in
  `~/.config/tuios/config.d/`; `config.toml` stays mutable,
  for trials and host-local settings, and wins. Its keys carry the
  gestures of [0008](0008-keyboard-shortcuts.md).
- **foot's title bar takes the terminal's background.** GNOME leaves the
  title bar to the application, and foot draws it in its default foreground
  color: a white strip on a dark system (**measured** on `luna`,
  2027-01-02). Two lines in `foot.ini`, section `[csd]`, make it
  dark: `color=ff242424` and `button-color=ffffffff`. *Kind:* declared, in
  Home Manager (the custodian, 2027-01-02). Not taken:
  `hide-when-maximized`, which gives back 26 pixels of height but takes the
  buttons away, and no bar at all, which leaves nothing to drag by touch on
  `deck`.
- **TUIOS's look**, in the same common file. The sidebar is on the left.
  It was chosen to match COSMIC's panel, with navigation on one side at both
  levels ([0005](0005-cosmic.md)); under GNOME ([0019](0019-gnome.md)) that
  match is gone, and the sidebar stays where it takes width, not height. It
  shows the sessions, the git state of the
  active pane's repository and the agents. The active row is a pill,
  because the default thin bar is too easy to miss. The reasons for three
  settings were never written down: no marquee, the window buttons on the
  right, and notifications that last 6 seconds.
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
  (**measured**, `tuios pane-grants`, deck, 2026-12-11; `luna` with 0.14.0,
  2027-01-02). In 0.13.3 talking to another session needed `admin`, and that
  channel is what decided for TUIOS. In 0.14.0 the `mail` grant is enough to
  leave mail in any session and list its agents; starting an agent in a
  session that is not one's own still needs `admin` (**declared**, `tuios
  --skill grants`). So the reason is weaker, and whether to narrow the grants
  is open. The risk that matters, an agent
  answering another agent's permission prompt, is closed anyway:
  `respond` is never part of `admin` and comes only from the person. The
  group's rules do the rest: a message carries no authority, nobody types
  into a pane on `needs_input`, and each agent closes only the panes it
  opened.
- **Session colours come from a hook of the home `nixos`.** The colour of
  a session is the one the group's coordinator assigns (method, «Accent of
  the group»), not a setting of this desk: the hook lives in the home
  `nixos`, not in [`tuios-common.toml`](../o3/tuios-common.toml), the work
  group does not share it, and the sheets do not list it (**declared**,
  `nixos` `6be01b5`). A hook, because no configuration key
  colours one session (**measured**, `tuios list-options`, 0.13.3 and
  0.14.0), and a session killed and made again under the same name loses its accent
  (**measured**). It works: a throwaway session was born grey, the colour
  of what stays outside the method, and a new window in `sdr` kept its
  accent (**measured** on luna, 2026-12-22).
- **Pane names are fixed: `<dir>@<host>`.** Decided with the custodian
  on 2026-12-25, at home and at work: a pane keeps the name of the last
  folder of the directory it starts in and of the host, for example
  `sdr@luna`, whatever runs in it. The repository comes first because a
  narrow sidebar cuts the end of the name. An `after-new-window` hook in
  [`tuios-common.toml`](../o3/tuios-common.toml) sets the name, and
  `agents.name_hint = "off"` stops the start hint from asking an agent to
  name its pane. In use on `luna` (**measured**, 2026-12-29: every pane
  carries its name; with 0.14.0 a new window still gets it, 2027-01-02).
  What the hook had to learn, with TUIOS 0.13.3 (**measured** on luna, 2026-12-25):
  - it runs in the daemon's directory, not the pane's, so the directory
    comes from `tuios list-windows --all --json`;
  - `get-window` and `set-window` take the session by name, while
    `TUIOS_SESSION_ID` can be an id, so the name comes from `list-windows`
    too;
  - a name set this way holds while the program in the pane changes the
    title.

  A key set in two configuration files is not merged: the file that
  ranks higher wins. So the home `nixos` puts its colour hook in
  `config.d/hooks.toml`, which ranks above `common.toml`, and repeats
  there this file's `after-new-window` list with the colour hook at the
  end (**declared**, `nixos` `7464a16`; **measured** on luna, `tuios
  config origin hooks`). The daemon reads its hooks when it starts, so a
  change reaches a host only after its daemon restarts.
- **TUIOS in the phone's browser was tried and dropped at home.** `tuios-web`
  ran on `luna`, for the home LAN and VPN. The custodian found it hard to use
  from the phone, its log showed no connection since 2026-12-29, and it kept
  a port open to a shell (**declared**, `nixos` `c5d36ca`, 2027-01-02).
- The method's node on group communication names TUIOS as its one current
  tool, pointing to this record; herdr has left the canon (method
  v0.14.0).
- TUIOS is young and moves fast, like herdr before it.

### Current limits

Listed beside the strengths, so that none is swept under the rug. With
them, TUIOS stays well ahead of herdr.

- **At home TUIOS comes from the developer's tag, not from nixpkgs.**
  0.14.0 (2026-12-30) fixes 23 security problems (**declared**, its
  [release notes](https://github.com/Gaurav-Gosain/tuios/releases/tag/v0.14.0))
  and nixpkgs was still at 0.13.3, so the home `nixos` builds the tag until
  nixpkgs has it (`nixos` `cb5371c`). `luna`, `deck` and `game` run 0.14.0
  (**measured**, 2027-01-02). `svezia` was at 0.13.3 on the same day.
- **Release 0.13.3 cannot detach a federated host and attach it again.**
  Asked upstream in
  [tuios#2804](https://github.com/Gaurav-Gosain/tuios/issues/2804) and
  solved by [tuios#3093](https://github.com/Gaurav-Gosain/tuios/pull/3093),
  merged on 2026-12-11: `tuios hosts disconnect|connect|mute|unmute NAME`,
  and the same on a right click on the machine in the rail (**declared**).
  0.14.0 is the first release that has them; before it the home `nixos`
  built a commit of main (`nixos` `c91fdab`, 2026-12-13). The limit remains
  where 0.13.3 runs.
  - On `luna` the command is there. The state lives in the daemon's state
    folder, not in the configuration, so it works with the read-only files
    Nix installs, and it survives a restart: `deck` and `game-win`,
    disconnected before the daemon restarted on 2026-12-29, are still
    `disconnected` the day after (**measured**, `hosts-state.json` older
    than the daemon, `tuios hosts`).
  - From deck, disconnecting svezia and connecting it again works
    (**measured** by the custodian, reported on 2026-12-30).
  - Where the plain release runs, the way around is to comment out `addr`
    in the host's `[hosts.NAME]` table and run `tuios config apply` from a
    terminal outside TUIOS (**measured** by the home nixos session).

## Revisit when

- TUIOS stalls, or its bigger scope starts to cost reliability.
- Rex ships a Linux client, or opens its source.
- foot falls behind on a terminal feature I need.
- The `mail` grant of 0.14.0 covers the messages between sessions: weigh
  `strict` again, tried first on one host.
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
- [0019 — GNOME desktop](0019-gnome.md)
- [0005 — COSMIC desktop](0005-cosmic.md)
