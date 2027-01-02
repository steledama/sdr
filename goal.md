# Goal

The motive of `sdr` is **a workstation designed around the person in the
chair, and the reasons for it written down**: every choice of hardware,
system, desktop, apps and shortcuts recorded as a decision, with its
evidence, so that the machines can follow it and the search can go on
without repeating itself.

## Runtime objectives

### 1. Every choice is a decision with its reasons

Each choice in use has a record in `kb/`: context, decision,
alternatives, consequences and *revisit when*, with claims marked
**measured**, **declared** or **derived**. Dropped options stay in the
record, with why they were dropped, so they are not tried again.

- **Signals**: the records' status line and provenance markers; the open
  points in the [plan](o1/plan.md). Measurement gap: no audit checks the shape
  of the records yet.

### 2. The sheets say what the records decide

The [customizations](o3/customizations.md) and the
[shortcuts legend](o3/shortcuts-legend.md) summarize the records, and
the printed legend is the latest release.

- **Signals**: the pre-commit check of both sheets against the records
  ([CLAUDE.md](CLAUDE.md)); the latest
  [release](https://github.com/steledama/sdr/releases). Measurement gap:
  the check is done by hand.

### 3. The machines follow the records

The NixOS configurations at home and at work follow the records and
declare where they diverge, so that muscle memory holds across machines.

- **Signals**: the divergences declared in the configuration repositories
  (see [World](world.md)). Measurement gap: `sdr` does not read them; the
  home coordinator `nixos` does.

### 4. Minimalism

The setup stays small: defaults first, one tool for each job, and every
customization earns its place. Each one is a cost, to set, to repeat on every
machine and to maintain, so it is kept only if it gives back more than it
costs. When this objective and usability pull apart, the rule is in
[0000](kb/0000-human-centered-design.md).

- **Signals**: the totals of the [customizations](o3/customizations.md),
  manual and declared, and their history in git. Measurement gap: the totals
  count the lines, not what each one costs or gives back.

## Development goal

A public repository in English with low reading friction: a reader on
GitHub follows a record without knowing the method, and an agent finds
the same records as the nodes of the knowledge base. The cycle runs with
the method's canonical skills, without forking them, in session with the
custodian: `sdr` was their first pilot, closed on 2026-12-03.

- **Signals**: the [alignment with the method](i3/method-alignment.md); the
  adoption notes are in `method` (`o2/beyond-single-custodian.md`, «`sdr`
  adoption»).

## Discipline

- Register of the Goal pole, twin of [`world.md`](world.md): the goal is
  the north, the world is the territory. Contract in
  [goal-register](method/goal-register.md).
- Custodian: Stefano. Agents propose changes to the north, they do not
  rewrite it.
