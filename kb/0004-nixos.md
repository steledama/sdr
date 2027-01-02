---
status: accepted
---

# 0004 — NixOS, with flakes and Home Manager

- **Area:** distribution, within the Linux of [0003](0003-linux.md)

## Context

Success usually comes from several reasons at once. In my view, NixOS has
become the "big thing" now because some forces are making the solution
simpler while others are making the problem it solves more common:

- **Containers made the idea familiar.** A system described by a file,
  rebuilt from scratch and isolated from the host is now everyday practice.
  NixOS no longer looks exotic. It looks like the same idea, applied to the
  whole machine.
- **AI flattened the learning curve.** See the weaknesses below.
- **Minimal desktops made the problem personal.** Wayland compositors and
  tiling setups (Hyprland, Niri, COSMIC) are a desirable, minimalist and
  cutting-edge alternative to traditional desktops. They require a lot of
  configuration, and the traditional dotfiles approach struggles with it.
  Keeping a reproducible, consistent configuration across machines used to be
  a problem for companies managing fleets of PCs. Now it is a problem for a
  single person with a laptop, a desktop and a server.

## Decision

**NixOS on every machine, configured as a flake with Home Manager.**

A flake with Home Manager is a *replicable, descriptive, atomic* declaration
of an entire system, both the system and the user space. The technicality
behind it is not trivial, but its consequence is simple. Once you know a
whole system can be declared this way, it is hard to justify spending hours
configuring a machine by hand. The result would depend on so many variables
that it could not be reproduced or shared. In my view, this step in system
management makes the imperative way antiquated.

### Strengths

- **Declarative.** The configuration says what the system is, not the steps
  to reach it. Reading it tells you what is installed and why, and it is the
  system's documentation.
- **Reproducible.** The same flake, with its lock file pinning every input,
  builds the same system on another machine, today or in a year.
- **Atomic, with rollback.** Every change is a new generation. A failed
  upgrade rolls back with one command or by picking an older entry at boot.
  Upgrading stops being a risk, as long as an earlier generation is there
  (see the garbage collection below).
- **System and user space together.** Home Manager declares the user's
  programs and settings in the same language and the same repository, so
  dotfiles are not a separate problem.
- **One repository for many machines.** Hosts share modules and differ only
  where they must (**measured**: my three home machines come from one
  repository, and the work machines from another one built the same way).
- **History as code.** Version control gives the system a history. Every
  change has a commit, a reason and a way back.
- **No dependency hell.** Each package lives in its own path in the store,
  so several versions can coexist. Software can be tried without installing
  it (`nix run`), and development environments are declared per project.
- **Independent update cadences.** Separate inputs, each with its own
  lock, let a few packages, such as fast-moving AI agents, update on their
  own: at home both follow nixos-unstable, the system is updated weekly and
  the agents daily (**measured**).
- **The largest package collection.** nixpkgs is one of the largest and
  freshest software repositories of any distribution (**declared**,
  Repology).

### Weaknesses, much smaller in the age of AI

The historical weakness of NixOS was its steep learning curve. The Nix
language, derivations, store paths, scattered documentation and a sprawling
ecosystem discouraged almost everyone. AI has lowered that step a lot:

- **It translates intent.** "Configure the tiling desktop with these
  shortcuts" becomes a correct module, without knowing the module system by
  heart.
- **It handles complexity.** It reads the documentation, the options and the
  dependencies, and it follows the best practices.
- **It debugs.** Errors that used to take hours of searching get resolved in
  minutes.

It is like having a Nix expert always at hand, and the combination is a
bomb (**measured**: both of my configurations are maintained day to day
together with AI agents). What remains is smaller:

- Understanding derivations and the store still pays off when something
  breaks.
- Precompiled binaries that expect a traditional filesystem layout need
  wrappers or packaging. Most of the time someone already packaged them.
- The store uses disk space, and old generations need periodic garbage
  collection. At home it runs every week and deletes what is older than 30
  days (**declared**, home configuration repository). Beside it, the `ngc`
  alias ([0017](0017-shell.md)) deletes every past generation at once, of home
  and system: after it there is nothing to roll back to, until the next
  change makes a new generation. It stays this radical on purpose (the
  custodian, 2027-01-02).

### Applying Home Manager changes

Ordinary Home Manager changes are activated on the target host, using Home
Manager directly from a clean checkout of a known, published revision. An
SSH login is still a local activation on the target. The custodian or an
agent runs the switch, with the same direct command: agents have the
custodian's express consent to activate homes, at home and at work. The
previous generation stays available for rollback until the custodian runs
`ngc` ([0017](0017-shell.md)). The configuration repository
owns the procedure, any host-specific prerequisites and the scope of the
agents' delegation (**declared**: the custodian, 2026-12-28).

### Where the desktop's defaults live

One criterion for home and work (**declared**: the custodian, 2027-01-02):

1. **The level follows the privilege and who activates.** What needs root
   belongs to the system, the rest to the home.
2. **The desktop's defaults sit in the system module that installs it.** The
   user's choices stay in the user's home, and they win.
3. **Only what is stable and common to the hosts is declared.** A preference
   is tried in Settings first, where it needs no rebuild, and declared later
   together with the others.
4. **A value is imposed, taken away from Settings, only with a written
   reason.**

Every declared key is one that an update can break, so declaring little is
also the answer to frequent releases. GNOME follows the criterion: its few
declared keys are a dconf database in the system module, under the user's own
(see [0019](0019-gnome.md)). COSMIC's two custom shortcuts, older than the
criterion, departed from the second rule ([0005](0005-cosmic.md)).

## Alternatives

- **A custom Home Manager activation wrapper.** The work configuration
  used one to freeze even uncommitted inputs, serialize activations and
  recheck local prerequisites. The custodian chose to drop it in favor of a
  direct, visible workflow: ordinary changes are committed before activation,
  and whoever runs the switch, the custodian or an agent, uses Home Manager's
  own command. Revisit a wrapper only if a concrete need emerges, such as
  competing activations.
- **A traditional distribution with a dotfiles manager** (stow, chezmoi):
  full control, but the system itself stays imperative, and dotfiles cover
  only the user's files.
- **Image-based immutable distributions** (Fedora Atomic, bootc): atomic
  updates and rollbacks, but the system is an image you layer on, not a
  declaration you compose. Per-user configuration stays outside.
- **GNU Guix:** the same declarative model, with Scheme instead of Nix. It
  has a smaller package set and a strict free-software policy that excludes
  some hardware and apps I need.
- **A traditional distribution with Ansible or similar:** declarative on
  paper, but it describes steps that converge a mutable system and does not
  guarantee its state.

## Consequences

- The configuration becomes a codebase. It deserves the same habits as code:
  version control, review, small commits. This repository of decisions is
  part of the same habit.
- The few things a desktop keeps as its own settings stay outside the
  declaration (see [0019](0019-gnome.md)).
- The secrets stay outside the declaration too: the configuration names
  them, the vault holds them (see [0010](0010-secrets-bitwarden.md)).

## Revisit when

The criterion for the desktop's defaults is reconsidered if the changes
become frequent, or if several users of one host want different defaults.

Changing my mind here is hard to imagine, because these reasons are deeply
rooted. In honesty, these would make me reconsider:

- The Nix project or community splits in a way that stalls nixpkgs.
- Another system offers the same three properties (replicable, descriptive,
  atomic, for system and user space together) with a clearly simpler model.

Connections:

- [0019 — GNOME desktop](0019-gnome.md)
- [0017 — Shell: bash](0017-shell.md)
- [0003 — Linux](0003-linux.md)
- [0005 — COSMIC desktop](0005-cosmic.md)
- [0010 — Secrets: Bitwarden](0010-secrets-bitwarden.md)
