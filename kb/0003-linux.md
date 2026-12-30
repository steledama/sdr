---
status: accepted
---

# 0003 — Linux

- **Area:** operating system

## Context

I have no doubts about the operating system, so instead of a list of
arguments, here is a story.

Choosing an operating system is like choosing where to eat a burger. There
are three places.

**The first** is fancy. Everything looks gorgeous, the staff are beautiful,
it costs a fortune, and the food is delicious. But you have no idea what
happens in the kitchen. For all you know, they might be spitting in your
plate.

**The second** is patched up, slow and cheap, and the food is visibly poor.
Here too you have no idea what happens in the kitchen.

**The third** is a bit self-service. The ingredients include exotic ones you
cannot find anywhere else, and the menu alone is so long you get lost in it.
The kitchen is not only open and in plain sight: if you want, you put on an
apron and go cook. Some burgers are delicious and perfectly healthy. Some
are greasy and sinful, and incredibly tasty. You make yours the way you
like it.

Where would you choose to eat?

## Decision

**Linux, on every machine I own.** One exception: the children's gaming
tower also has Windows, for the games whose anti-cheat does not run on
Linux (see [0002](0002-desktop-compute.md)).

Beyond the metaphor, the open kitchen means four things:

- **I can see what runs on my machine.** The source is open, so nothing is
  hidden behind the counter: no telemetry I did not ask for, and no feature
  that changes overnight because someone else decided it.
- **I can cook.** Every layer can be changed, from the kernel to the
  keyboard shortcuts. When something does not suit me, I fix it or replace
  it instead of waiting.
- **The menu is huge.** Desktops, window managers, distributions and
  thousands of packages, including ingredients nobody else sells. Getting
  lost is the price of that choice. A written recipe is the remedy (see
  [0004](0004-nixos.md)).
- **The cost is my time, not my money or my data.** Modest hardware feels
  fast (see [0002](0002-desktop-compute.md)), and old hardware stays useful.

## Alternatives

- **macOS:** the fancy place. It is polished and efficient on Apple Silicon,
  but it is a golden cage: a closed kitchen, hardware and software sold
  together, and the rules set by one company.
- **Windows:** the patched-up place. It runs on everything, but it weighs
  down hardware of every class, and its kitchen is closed too: telemetry,
  forced updates and ads in the operating system.

## Consequences

- Some commercial software is not available, or works only through
  compatibility layers. The gap keeps shrinking, but it is real.
- Freedom includes the freedom to break things. A declarative distribution
  turns that risk into a rollback (see [0004](0004-nixos.md)).

## Revisit when

I cannot honestly imagine it. The only thing that would make me reconsider
is the kitchen closing: if the open-source ecosystem lost the ability to run
on the hardware I can buy, for example because of locked bootloaders
becoming the norm.

Connections:

- [0004 — NixOS, with flakes and Home Manager](0004-nixos.md)
- [0002 — Desktop compute: a laptop first, a mini PC only at the two poles](0002-desktop-compute.md)
