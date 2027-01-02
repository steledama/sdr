---
status: accepted
---

# 0009 — Home server: a GMKtec K17 with Lunar Lake at pole B

- **Area:** hardware, compute

## Context

Two machines at home do jobs they are not suited for. `deck`, the MiniBook
X with an Intel N150 (see [0002](0002-desktop-compute.md)), is both my
laptop and the home server: the WireGuard endpoint with NAT to the LAN,
scan-to-FTP for the Ricoh printer, the served views and the always-on
Syncthing node. `neve`, an i5-6600 desktop, draws a lot of power for a bit
of web browsing and scanning.

One always-on box takes over both roles: the server jobs of `deck` and the
light desktop use of `neve`. `deck` goes back to being only a laptop, and
`neve` retires. This is pole B of 0002: cool, quiet, a few watts at idle.

On top of 0002's criteria, I set these:

- **A successor of the N150**, not another N150.
- **NVMe storage only.** No SATA, and preferably no soldered UFS: the
  system goes on NVMe anyway, so UFS would be a part paid for and never
  used.
- **Efficiency first.** It runs 24/7 for as many years as possible, so
  the platform's energy efficiency and cooling matter more than modular
  memory or a lower price. Soldered memory is acceptable in exchange for
  a more modern, more efficient platform.
- **16 GB of memory or more**, a wired network card with a mature Linux
  driver, and a kernel I already run.

## Decision

**A GMKtec NucBox K17 with an Intel Core Ultra 5 226V (Lunar Lake),
16 GB LPDDR5X-8533 and a 512 GB SSD**, at €549.99 on GMKtec's European
store, shipped free from its EU warehouse with a two-year warranty, or
about €610 on Amazon Italy with a coupon (November 2026, **declared**).
It reached the desk on 2026-12-16 as `luna`, with €94.44 of import
duties paid at the door, which GMKtec promised to refund (**declared**,
home configuration repository). The full refund was issued on 2026-12-30 and
is due by 2027-01-04 (**declared**, PayPal and GMKtec).

- **Platform.** Lunar Lake (2024): 4 P-cores and 4 E-cores, Arc 130V,
  memory on the package. Three power modes: 20 W silent, 25 W balanced,
  35 W performance, 37 W peak (**declared**, GMKtec). Far above the N150
  on both CPU and GPU.
- **Idle power and noise.** 4.7–9.6 W at idle and 25.3–26.1 dB(A) against
  a room floor of 25.1 dB(A) (**declared**, Notebookcheck); under 7 W at
  idle (**declared**, PCWorld). Under load, 27.4–28.6 dB(A)
  (**declared**, Notebookcheck). Both measured on Windows.
- **Storage.** Two M.2 2280 slots, one PCIe 5.0 x4 with the SSD and one
  PCIe 4.0 x2; no soldered storage and no SATA (**declared**, GMKtec).
- **Network.** One 2.5 GbE port on an Intel I226-V (**declared**,
  GMKtec), driven by `igc`, in the mainline kernel for years. One port is
  enough for a WireGuard endpoint behind the router, whose peers each
  carry a preshared key ([0015](0015-vpn-preshared-key.md)). The Wi-Fi, sold as
  6E, is a MediaTek MT7922, kept off because the server is on the cable
  (**declared**, home configuration repository, hardware inventory). The house has a precedent on the same driver: `game`'s I225-V
  rev 02 periodically hangs in transmission (NETDEV WATCHDOG, adapter
  resets every 30–40 s, link drops), with ASPM, EEE, firmware, offloads
  and kernel ruled out, and the fault seen on Windows too; the most
  likely cause is that hardware revision, not `igc` (**declared**, home
  configuration repository, hardware inventory); the home switch kept
  in its wake is [0011](0011-home-switch.md). The I226-V is a later
  chip, but the K17's single port is also the LAN gateway, so it is
  verified before the endpoint moves. Its revision cannot be chosen, and
  a second port on another Intel chip would stay on `igc`, so neither
  changes the choice.
- **Server features.** Auto Power-On after a power cut, and Wake on LAN
  (**declared**, GMKtec).
- **Kernel.** Lunar Lake has been in the mainline kernel for about two
  years, and my machines already run 7.3.

## Alternatives

Scored against the [watchlist](../i2/watchlist.md), November 2026:

- **A return within the window on an I226-V fault**: the check of the
  card was to close before the window, so that a fault meant a return.
  Dropped on 2026-12-16: the box is kept unless something exceptional
  turns up, and a fault has cheaper ways out than sending back a box
  that is cool, quiet and already installed.

- **GMKtec K13, Core Ultra 7 256V**: the same platform in GMKtec's
  previous, smaller box, with a faster chip, but it costs more on the same
  store and its fan is audible under long load (**declared**, PCWorld).
- **Chuwi AuBox X** (Core Ultra 5/7, Lunar Lake): the same platform, and the
  watchlist calls it the best balance of cool, quiet and strong graphics.
  Why the K17 was preferred was not written down, and the custodian does not
  remember it (2027-01-02). What the
  watchlist holds against it: some coil whine, a PCIe 3.0 SSD and a single
  free M.2 slot.
- **NiPoGi E3B, Ryzen 7 7736U, 24 GB LPDDR5** (€513): the best cheaper
  option, with one memory size more. But Zen 3+ (2022–23) is less
  efficient than Lunar Lake, and the Ethernet chip is not stated. The
  chassis is quiet and frugal in other versions: 3.1–4.2 W at idle on
  Linux with a 5700U (**declared**, number13), 6–7 W with a 7730U
  (**declared**, note.com).
- **BMAX B11 Pro, Core Ultra 5 115U** (€500): Meteor Lake (2023–24),
  16 GB of slow LPDDR5-4400, Ethernet chip not stated, an unused SATA bay,
  and no independent test found.
- **Wildcat Lake** (Core 3 304, Core 5 320): the newest and lowest-power
  Intel platform, but at the K17's price it gives far less. The ACEMAGIC
  K5 with a Core 5 320 costs €599 for 2 P-cores; the Core 3 304 variants
  ship with 12 GB, as does GMKtec's M3S (**declared**). The Minisforum M2
  Air-304 barebone
  (dual Intel I226-V, one SO-DIMM) is the cheap way in, if it is found in
  euros.
- **Beelink EQi** (Core 3 304): every configuration has 512 GB of
  soldered UFS 3.1 (**declared**, Notebookcheck). It is the only
  Wildcat Lake box with an idle measured on Linux: 4.0–5.7 W
  (**declared**, CNX Software).
- **AMD Zen 3 and Zen 3+ at U class** (5400U, 7330U, 7430U, 7730U,
  6850U): mature, with modular memory and dual 2.5 GbE, but older and
  less efficient. GMKtec's M5 Ultra with a 7730U costs more than the K17
  in the same shop (€650.96).
- **H- and HS-class chips** (7640HS, 6650H, 8945HS, H 255, 220H, 285H):
  the capped middle that 0002 rejects.
- **Old or low-end platforms** (Ryzen 5 3500U, Ryzen 3 3200G, Coffee
  Lake, Ice Lake, N95, Celeron): not a step up from the N150. The wo-we
  boxes are also from a brand with little support behind it.
- **AMD Krackan** (Ryzen AI 5 340): 2.7 W at idle in a laptop
  (**declared**, Jeff Geerling, Framework 13), but a 28 W chip that mini
  PCs configure higher, and no mini PC measurement found. The AMD
  platform to watch.

## Consequences

- One always-on box replaces two machines, and `deck` becomes only a
  laptop. The execution is in the home configuration repository.
- The memory is soldered: 16 GB is forever. It is the minimum I set, and
  enough for server jobs and the web (**derived**, from the daily use of
  `deck`, which has 12 GiB: **declared**, home configuration repository,
  hardware inventory). The 32 GB version comes only with 1 TB or more, is
  listed at €829.99, €280 more than 16 GB with 512 GB, and is sold out
  (**declared**, GMKtec store, November 2026).
- The efficiency premium is not paid back in electricity: 3 W less at
  idle, around the clock, is about 26 kWh, or about €8, a year at
  €0.30/kWh (**derived**). It is paid back in heat, noise and lifetime.
- At the Balance power mode the fan is inaudible at idle: cool and
  silent (**measured**, by ear at the desk, 2026-12-17). Still to
  measure under Linux: idle power at the wall, and noise under load.
  *[to verify]*
- **The SSD that came with it has a fault, held by two kernel options.**
  It logged correctable PCIe errors and hung in operation, with a healthy
  SMART. Since 2026-12-18 `luna` runs without the low-power states of the
  disk and of the PCIe links (`nvme_core.default_ps_max_latency_us=0`,
  `pcie_aspm=off`), and has had no error and no hang since (**declared**,
  home configuration repository, commit 1ce69a0 and hardware inventory;
  **measured** on `luna`, 2026-12-30: the options in use, and no PCIe or
  NVMe error in the kernel log since then, over four boots). They may raise
  the idle power, so its measure states them. With another disk they are
  tried off; if the errors return, the disk is reseated, then replaced in
  the free slot.
- The I226-V (revision 04, NVM `2014:8877`) shows no NETDEV WATCHDOG and
  `tx_timeout_count` at zero over three boots since 2026-12-16
  (**measured**, home configuration repository, 2026-12-17), and again
  over five days of uptime, from 2026-12-20 to 2026-12-25, with no
  NETDEV WATCHDOG in the kernel log (**measured** on `luna`,
  2026-12-25). It holds: the watch ends, and a hang reopens it.
- No return: the box is kept unless something exceptional turns up. A
  hang of the I226-V leads first to the switch, then to a second port
  outside `igc`, the USB adapter at the limit, with no purchase in
  advance (the custodian, 2026-12-16).
- A USB 2.5 GbE adapter outside `igc` (Realtek RTL8156B, driver
  `r8152`, mainline) is the spare port for the gateway, about €20
  (**derived**).

## Revisit when

- The measured idle on Linux is well above 7 W, or the fan is audible
  at idle.
- The SSD logs PCIe errors or hangs again, with the two options on.
- The I226-V hangs in transmission (NETDEV WATCHDOG, `tx_timeout`):
  try the switch first, then a second port outside `igc`, the USB
  adapter at the limit.
- A Wildcat Lake or Krackan box reaches the K17's CPU at lower power and
  price.

## Sources

- [Notebookcheck — GMKtec NucBox K17 review](https://www.notebookcheck.net/GMKtec-NucBox-K17-Review-Just-how-quiet-an-Intel-Core-Ultra-mini-PC-can-be.1333605.0.html)
- [GMKtec — NucBox K17 on the European store](https://de.gmktec.com/it/products/gmktec-nucbox-k17-intel%C2%AE-core%E2%84%A2-ultra-5-226v)
- [PCWorld — GMKtec NucBox K17 review](https://www.pcworld.com/article/3223786/gmktec-nucbox-k17-review.html)
- [number13 — NiPoGi E3B with Ryzen 7 5700U, on Linux](https://en.number13.de/nipogi-e3b-with-amd-ryzen-7-5700u-review-good-all-rounder-in-the-right-configuration/)
- [note.com — NiPoGi E3B with Ryzen 7 7730U](https://note.com/mizneko/n/nc0934a898534?hl=en)
- [Notebookcheck — Beelink EQi with UFS storage](https://www.notebookcheck.net/Beelink-launches-affordable-Wildcat-Lake-mini-PC-with-phone-grade-storage.1334958.0.html)
- [CNX Software — Beelink EQi on Ubuntu 26.04](https://www.cnx-software.com/2026/07/19/beelink-eqi-304-review-part-3-ubuntu-26-04-on-a-wildcat-lake-mini-pc/)
- [Notebookcheck — ACEMAGIC K5 with Core 5 320](https://notebookcheck.net/Acemagic-upgrades-its-affordable-K5-mini-PC-with-faster-Intel-configuration.1435006.0.html)
- [StarryHope — ACEMAGIC Kron K5](https://www.starryhope.com/minipcs/models/acemagic-kron-k5/)
- [Igor'sLAB — Minisforum M2 Air-304](https://www.igorslab.de/en/minisforum-m2-air-304-047-liter-mini-pc-wildcat-lake-usb4-dual-25gbe/)
- [Jeff Geerling — Framework 13 with Ryzen AI 5 340](https://github.com/geerlingguy/sbc-reviews/issues/90)

Connections:

- [0002 — Desktop compute: a laptop first, a mini PC only at the two poles](0002-desktop-compute.md)
- [Hardware watchlist](../i2/watchlist.md)
- [0011 — Home switch: the TL-SG108 stays, a D-Link in front of `game`](0011-home-switch.md)
- [0015 — VPN: a preshared key per WireGuard peer](0015-vpn-preshared-key.md)
