---
status: accepted
---

# 0011 — Home switch: the TL-SG108 stays, a D-Link in front of `game`

- **Area:** hardware, home network

## Context

`game`, the children's PC, has an Intel I225-V rev 02 that periodically
hangs in transmission and drops its link; the fault is seen on Windows
too, and the most likely cause is that hardware revision (**declared**,
home configuration repository, hardware inventory; see
[0009](0009-home-server-k17.md)). The home coordinator `nixos` forwarded
the requirements for a new home switch: 8 ports, 2.5G for luna (the K17
of 0009) and `game`, unmanaged. Before choosing, the plan waited for an
experiment that would tell the card from the switch: count the link drops with the
current switch, then with a D-Link DGS-1005D in front of `game`.

Two facts settled it before the experiment ran:

- `game` runs Windows about 80% of the time, and the I225-V counters can
  be read only in NixOS, so enough measured days would take weeks
  (**declared**, by the custodian, 2026-12-04, `nixos` commit 9be7ff8).
- Traffic between luna and `game` is light (**declared**, by the
  custodian, 2026-12-02), so speed alone does not justify a new switch.

## Decision

**The home switch stays the TP-Link TL-SG108, and the D-Link DGS-1005D
goes in cascade in front of `game`, only to protect the home network
from its card.** Without a second 2.5G host, a 2.5G switch has no
reason (**declared**, by the custodian, 2026-12-04). Nothing is bought.

## Alternatives

- **An 8-port unmanaged 2.5G switch**, to the requirements `nixos`
  forwarded: dropped, because only one host would use 2.5G and the
  traffic that would use it is light.
- **A network card for `game` outside `igc`** (a PCIe RTL8125B on
  `r8169`, or the USB RTL8156B on `r8152` that 0009 names as the K17's
  spare): not chosen, because the experiment that would blame the card
  was dropped; the cascade contains the fault instead of removing it.
- **The cascade experiment** (drops counted with each switch): dropped
  as too slow to measure on a machine that is mostly in Windows.

## Consequences

- Whether the drops come from the card or from the switch stays
  unknown; the D-Link isolates `game`, so a hang of its card does not
  reach the rest of the network. It did so in December 2026: the
  I225-V left Windows too without network, with the link lights on and
  no error, until the driver was removed and the hardware detected
  again, and the fault stayed on `game` (**declared**, from the `nixos`
  knowledge base, task on `game`'s network card). The card question is
  open again there, with no decision; a replacement would be an
  internal PCIe card outside I225/I226, not USB.
- The home network stays at 1G between switches; luna's 2.5G port runs
  at 1G (**derived**).

## Revisit when

- A second host with a 2.5G port, used for heavy transfers, joins the
  home network: a 2.5G switch has a reason again.
- The role of `game` changes so that it runs mostly in NixOS: that
  would let its counters be read and bring the card question back. Its
  role today is in `nixos`, `world.md` («Host e ruoli»): the games stay
  in Windows, and its Linux serves browsing, basic office and local AI;
  whether the host keeps its name is open there, in `o2/nome-di-game.md`.
- The D-Link no longer contains the fault, or the TL-SG108 is seen
  dropping links on other hosts.

Connections:

- [0009 — Home server: a GMKtec K17 with Lunar Lake at pole B](0009-home-server-k17.md)
