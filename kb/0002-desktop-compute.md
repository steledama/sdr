---
status: accepted
---

# 0002 — Desktop compute: a laptop first, a mini PC only at the two poles

- **Area:** hardware, compute

## Context

I work at two desks. At work the daily machine is a laptop docked under the
34" monitor (see [0001](0001-ultrawide-34-monitor.md)). At home it is `luna`,
the mini PC that is also the always-on server
([0009](0009-home-server-k17.md)), in daily use as a desktop since December
2026 (**declared**, the custodian, 2027-01-02). My own laptop is `deck`, a CHUWI MiniBook X with an Intel N150, a
10.5" convertible that I also use as a media player in bed; it was the daily
machine at home, and the small server, until `luna` came. On Linux the
MiniBook is more than enough for writing, browsing, terminals and AI coding
agents (**measured**). I bought it thanks
to a review by Riccardo Palombo, an Italian YouTuber whose hardware reviews
take power limits, noise and Linux seriously:
[*Economici ma decenti: computer (nuovi) dai 200 ai 350€*](https://www.youtube.com/watch?v=CurHM_pJoWY)
("Cheap but decent: new computers from €200 to €350").

For gaming I own a self-built tower, put together over time on my children's
instructions. That kind of machine is what I call a *Christmas tree*: a big
box full of lights that ages fast. It cost about €2,800 in total
(**measured**, what I spent over the years).

Two observations shape this record:

- **On Linux, modest hardware flies.** Windows weighs down hardware of every
  class, and Apple's ecosystem is fast but a golden cage. With a lean Linux
  system, the bottleneck is rarely the CPU.
- **A strong chip held back is worse than a modest chip used fully.**
  Many mini PCs put a 45–55 W chip into a box that cannot cool it. They
  boost, hit the thermal limit, throttle and get loud. You pay for power you
  only get in bursts. TechPowerUp's review of the ASRock 4X4 BOX-AI350
  (Ryzen AI 7 350) is a clear case: 80 W in boost, 100 °C with the CPU alone
  loaded, throttling in the extreme tests, and up to 52 dBA (**declared**).

## Decision

1. **Default: a laptop docked under the monitor.** It is portable when I
   leave and a desktop when I sit down, and it is one machine to keep
   configured.
2. **A mini PC is worth it only at one of two poles, never in the capped
   middle:**
   - **Pole A, push for real.** A box designed around a big chip, with
     cooling sized for it, for gaming and local AI. Today that means AMD
     Strix Halo (Ryzen AI Max+ 395) with 128 GB of unified memory. At about
     the price of a Christmas tree, it gives a quieter, smaller machine whose
     memory serves large local models.
   - **Pole B, don't push.** A cool, quiet, modern box with an efficient chip
     that runs at its full rated power all day without throttling. It is for
     people without heavy needs, and on Linux it feels fast.

## Criteria

These are ordered by weight, and each candidate in the
[watchlist](../i2/watchlist.md) is scored against them:

1. **Sustained power without throttling.** The ratio between the chip's
   power and the box's cooling matters more than the chip's name. What
   counts is the sustained power (PL1) the box holds under long load, not
   the peak.
2. **Noise under load and idle power.** It sits on the desk all day, so a
   few watts at idle and no audible fan when idle are a must. Coil whine
   counts as noise.
3. **Memory sized with margin.** Soldered memory (LPDDR5/5X, on-package or
   not) is the norm now and is fast, but the size bought is the size
   forever. Buy one size above today's need. Single-channel platforms starve
   the integrated GPU.
4. **Linux support.** This means kernel support for the network, Wi-Fi and
   GPU. A very new platform may need a recent kernel, which NixOS makes easy
   to get.
5. **Storage and ports.** At least one free M.2 NVMe slot. USB4 or
   Thunderbolt for docking and displays. Power over USB-C is a plus.
6. **Price and warranty.** Prices of memory-heavy machines moved a lot in
   2026. A one-year warranty is short for an expensive box.

## Alternatives

- **A mid-range mini PC with an HS-class chip** (45–54 W in a small box):
  rejected by criterion 1.
- **Another Christmas-tree tower:** maximum power and upgradability, but it
  is big, loud and power-hungry, and it ages as fast as its GPU.
- **Apple Silicon (Mac mini):** excellent efficiency and unified memory, but
  a closed ecosystem, and Linux support is partial at best.
- **A more powerful laptop as the only machine:** it moves the throttling
  problem into an even smaller chassis, and it costs portability.

## Consequences

- One portable machine covers daily work. A second box enters only for a
  clear need: local AI and gaming (pole A), or an always-on quiet desktop or
  server (pole B).
- The watchlist must be kept current, because candidates age within months.
- Pole B has a concrete use: the always-on home server of
  [0009](0009-home-server-k17.md), which is also the desk in daily use at
  home.
- **Pole A is a conditional purchase.** The laptop and pole B are in use; the
  check below decides whether to buy a pole-A box, not whether this record
  holds, so the record is accepted (the custodian, 2027-01-02).
- **The gaming tower stays, for now.** I would replace it with a Strix
  Halo box at once: for me a classic gaming tower is outdated, it is big,
  and its NVIDIA card is the weaker choice on Linux. The first reason not
  to is money. The tower meets my children's needs, and they love it, lights
  included; my own need for local AI is not pressing enough to justify
  about €3,000 (**declared**, the custodian, 2026-12-29).
- Pole A replaces the tower only if its GPU is enough for the games
  my children actually play. The games are Fortnite,
  Rainbow Six Siege and GTA V, played competitively on a 144 Hz 21:9
  screen at 2560×1080, so the question is whether pole A holds 144 fps at
  competitive settings, not how good it looks.
  - **The games stay on Windows.** Their anti-cheat blocks Siege and GTA
    Online on Linux, and Fortnite's Linux beta (December 2026) asks for
    Secure Boot, TPM 2.0 and a signed kernel, and was not tested on NixOS
    (**declared**). A pole-A box would dual-boot like the tower does.
  - **Estimate.** The Radeon 8060S sits between the laptop RTX 4060 and
    4070 (**declared**, Notebookcheck), so about 50–60% of the tower's
    desktop RTX 4070 (**derived**). At competitive settings the gap
    narrows, since the CPU weighs more and Strix Halo's beats the tower's
    Ryzen 5 5600X (**derived**). Siege should stay well above 144 fps;
    Fortnite at low settings lands around 120–150 and is the game that
    decides; GTA Online should sit near 144 (**derived**, from weak
    sources, without 1% lows).
  - **Check.** Measure average and 1% low fps in Fortnite, with the
    children's settings on their 144 Hz screen, within the return window
    of a pole-A box.
  - **On Linux** AMD's driver lives in the kernel and in Mesa; NVIDIA's
    kernel module is open, but its user space stays proprietary
    (**declared**). The tower's resume hang under NixOS, which the
    custodian remembered, was real and is solved: the cause was the Deep Sleep
    of its monitor, an LG 34UC89G
    with a G-Sync module on DisplayPort, not NVIDIA's driver. With Deep
    Sleep off in the monitor's menu, suspends of almost an hour resume
    cleanly, and the driver runs at nixpkgs' default with no workaround
    (**declared**, from the `nixos` knowledge base, «Sospensione sotto
    NixOS»). The fault does not weigh against the tower; only NVIDIA's
    general Linux support does.

## Revisit when

- A pole-B chip reaches the GPU level of today's Radeon 780M with dual-channel
  memory and stays cool. The two poles would then move closer.
- Strix Halo successors, or a competitor, bring pole A clearly below the
  price of a gaming tower.
- My needs change, for example local models becoming part of daily work,
  or the tower no longer satisfies my children: the purchase of a pole-A
  box is back on the table, with the check above.

Connections:

- [0009 — Home server: a GMKtec K17 with Lunar Lake at pole B](0009-home-server-k17.md)
- [0001 — A 34" 21:9 monitor at 2560×1080](0001-ultrawide-34-monitor.md)
- [Hardware watchlist](../i2/watchlist.md)
