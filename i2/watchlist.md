---
ciclo: runtime
---

# Hardware watchlist

Candidates scored against the criteria of
[0002](../kb/0002-desktop-compute.md). This is a market snapshot, not
a decision: it is updated in place, and git keeps the history. Buying
something becomes a decision record.

**Snapshot:** November 2026. Prices change fast, so check before trusting
them.

## Pole A — push for real

- **Bosgame M5** (AMD Ryzen AI Max+ 395, Strix Halo, 128 GB unified, 2 TB)
  - Often cited as the cheapest 128 GB Strix Halo box (**declared**).
  - Price is volatile: $1,699 at launch, $3,599 on 22 Oct 2026
    (**declared**), and about €2,800 on the vendor's European listing at the time
    of writing (**declared**).
  - On Linux, roughly 96–120 GB of memory is reachable by the GPU through GTT
    (**declared**).
  - Weak points: a one-year warranty, and a user report of a power supply
    failure (**declared**).
  - Verdict: the current pole-A best buy, if local AI or gaming justifies
    the price.

## Pole B — don't push

- **Beelink EQi** (Intel Core 3 304, Wildcat Lake, Intel 18A)
  - 1 P-core and 4 E-cores. Single-core performance is clearly above the
    N150/N305 class.
  - The default power limits are 15/35 W, unlockable to 55 W. Under long
    load it peaks at 80–86 °C with no throttling (**declared**).
  - About 5–6 W at idle and very quiet, with the power supply built in
    (**declared**).
  - It has 10 GbE plus 2.5 GbE, two Thunderbolt 4 ports and two free M.2
    slots (**declared**).
  - Weak points: single-channel RAM, which starves the Xe3 GPU, and the
    system on soldered UFS 3.1 storage. It needs a very recent kernel.
  - Verdict: an excellent quiet desktop or home server.
- **Chuwi AuBox X** (Intel Core Ultra 5/7, Lunar Lake)
  - The memory is LPDDR5X-8533 on-package, which gives high bandwidth and
    very low idle power, about 1–2 W (**declared**).
  - PL1 and PL2 are 37 W, and it stays under 66 °C with no throttling
    (**declared**).
  - It has USB4 and HDMI 2.1, takes power over USB-C, and has one free M.2
    slot. It ran stably on Linux with Hyprland (**declared**).
  - Weak points: some coil whine, memory that cannot be upgraded, and a
    PCIe 3.0 SSD.
  - Verdict: the best balance of cool, quiet and strong integrated GPU
    (Arc 130V).
- **AMD Phoenix / Hawk Point at U-class power** (Ryzen 7 7840U / 8840U)
  - Zen 4, 8 cores and 16 threads, with a Radeon 780M, the strongest
    integrated GPU in this pole. It is designed for 15–28 W.
  - It is often found cheap as leftover stock, for example around €260 for
    a 24 GB box (**declared**, from a past listing).
  - Weak points: the soldered memory size is final, so pick 32 GB. The
    platform is older, and LPDDR memory has higher latency, about 135 ns in
    one AIDA64 run (**declared**).
  - Verdict: the value pick when GPU matters, but only in a box that keeps
    the U-class power limit.
- **Beelink Mini S13 / GMKtec G3 Plus** (Intel N150)
  - The budget default for a light desktop or home server (**declared**).
  - Verdict: enough for light use. The EQi is the modern step up.

## Laptops

- **CHUWI MiniBook X** (Intel N150, 10.5" convertible)
  - Daily use as a docked laptop, media player in bed and always-on server
    (**measured**). Bought after Riccardo Palombo's review (see Sources).
  - About $379 with 16 GB (**declared**).
  - Verdict: still the best buy for small and portable.
- **CHUWI MiniBook X U300** (Intel Core 3 U300)
  - It has faster single-core performance and a 48-EU GPU, double the N150's
    (**declared**).
  - It has the same battery, about 29 Wh, but runs at 15 W base and up to
    55 W in turbo, against about 6 W for the N150. Battery life is likely
    shorter (**derived**).
  - Verdict: better as a docked machine, worse in bed. *[to evaluate]*
- **Framework Laptop 13**
  - Repairable, with upgradeable memory and official Ubuntu and Fedora
    support (**declared**).
  - Verdict: the reference for a Linux-first laptop that lasts, at a premium.

## Counterexample

- **ASRock 4X4 BOX-AI350** (Ryzen AI 7 350)
  - 80 W in boost, 100 °C with the CPU alone loaded, throttling in extreme
    tests and up to 52 dBA. Reviewed as expensive for what it offers
    (**declared**, TechPowerUp).
  - This is the capped middle that 0002 rejects.

## Sources

- [TechPowerUp — Bosgame M5 review](https://www.techpowerup.com/review/bosgame-m5/)
- [Computingforgeeks — Ryzen AI Max+ 395 mini PC comparison](https://computingforgeeks.com/ryzen-ai-max-395-mini-pc-comparison/)
- [Guru3D — Bosgame M5 review](https://www.guru3d.com/review/review-bosgame-m5-ai-mini-desktop-ryzen-ai-395/)
- [Riccardo Palombo — Cheap but decent: new computers from €200 to €350 (Italian), the review that led me to the MiniBook X](https://www.youtube.com/watch?v=CurHM_pJoWY)
- [Riccardo Palombo — Beelink EQi review (Italian)](https://www.youtube.com/watch?v=nYojfnVajJw)
- [Riccardo Palombo — Chuwi AuBox X review (Italian)](https://www.youtube.com/watch?v=4jQEpIBbg2Q)
- [CHUWI — MiniBook X U300](https://www.chuwi.com/product/items/Chuwi-minibook-x-u300.html)
- [CHUWI forum — next MiniBook X after the N150](https://forum.chuwi.com/t/next-release-of-the-minibook-x-after-the-n150-16gig-ram/55977)
- [TechPowerUp — ASRock 4X4 BOX-AI350 review](https://www.techpowerup.com/review/asrock-4x4-box-ai350-amd-ryzen-ai-7-350-mini-pc/12.html)
- [Bitdoze — best mini PC for a home server](https://www.bitdoze.com/best-mini-pc-home-server/)
- [The Linux Laptop — best Linux laptops](https://thelinuxlaptop.com/best-linux-laptop-2026/)
