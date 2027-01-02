---
status: accepted
---

# 0013 — Chromium

- **Area:** browser

## Context

[0007](0007-firefox.md) chose Firefox, coming from Chromium. Its deciding
argument was a shortcut: `about:keyboard` binds keys to Firefox's own split
view, so the browser shared the pane keys of the terminal multiplexer
([0008](0008-keyboard-shortcuts.md)). Its other reasons were the GTK
integration and an engine that is not the dominant one. Its cost was
memory.

A new fact broke the balance. I use Chrome Remote Desktop (CRD) every day
to reach the Windows machines at work, from the office and from home, and in
Firefox the clipboard between the two machines does not work:

- CRD keeps the clipboards in sync through the Async Clipboard API, which
  needs the `clipboard-read` permission. Chromium grants it once per site;
  Firefox (125 and later) has no persistent permission and asks "Paste" on
  every read, so a continuous sync cannot work (**declared**, browser
  documentation; that this is the cause, and not CRD's extension, which
  serves the host side, is **derived**).
- Google names Chrome as the client's browser. There is no native client on
  Linux or Windows: the `.deb` and `.msi` packages are hosts only, and the
  "app" is a web app installed from a Chromium browser (**declared**).
- The only workaround in Firefox is the test flag
  `dom.events.testing.asyncClipboard`, not meant for daily use
  (**declared**).

In Chromium, CRD works fully, clipboard included: I used it that way before
moving to Firefox (**measured**).

Weighing it again, I copy and paste across CRD far more often than I split
the browser view. And keeping two browsers, Firefox for everything and
Chromium for CRD alone, would sacrifice something more fundamental than a
shortcut: minimal complexity, a small attack surface, no duplicated
applications. A browser is the largest application on the desk, and the one
no modern workstation can do without.

## Decision

**Chromium, alone, on every machine.** One browser that does everything,
CRD included.

- **CRD works.** The clipboard syncs in both directions, as it did before
  (**measured**).
- **Memory.** Chromium is the lighter of the two. With the same three tabs
  on my N150 laptop, all its processes took about 1.5 GiB of proportional
  memory against about 2.1 GiB for Firefox (**measured**, in 0007). Later
  measurements on the sites I use most, Gmail, WhatsApp and Calendar, point
  the same way (**measured**).
- **One engine on the phone too.** Android ships Chrome, and removing it
  is hard. With Chromium on the desk the phone stays on Chrome, and no
  Firefox is needed there either (**declared**, by the custodian).
- **Feature parity.** Native split view, DRM video through Widevine, and
  the two extensions every browser must run: Bitwarden
  ([0010](0010-secrets-bitwarden.md)) and Floccus for the bookmarks
  ([0014](0014-bookmarks-floccus.md)). Since passwords and bookmarks live
  in extensions, the change of browser costs no migration.
- **Free software.** Chromium, not Chrome: CRD does not need Google's build.

At work the server already ran Chromium, headless and without Widevine,
to render PDFs for the management tools: the desktop browser now uses the
same engine as the server (**declared**, by the work NixOS session).

### A profile set up the same way everywhere

*Kind:* manual, per profile: Chromium keeps these choices in each profile's
own settings (see [0008](0008-keyboard-shortcuts.md) for the kinds).

I keep a personal and a work profile, and every profile is set the same way,
on the home hosts and on the work machines, so that the browser is one
wherever I sit (the custodian, 2027-01-02). The checklist for a new profile
is in the [customizations](../o3/customizations.md). Its reasons:

- **One place for each thing.** Passwords, passkeys, addresses and cards are
  not Chromium's job: credentials live in Bitwarden
  ([0010](0010-secrets-bitwarden.md)), and two managers that offer to save
  would split them. Bookmarks live in Floccus
  ([0014](0014-bookmarks-floccus.md)), so Chromium's own sign-in and sync stay
  off.
- **Less sent out.** Telemetry and the reports to Safe Browsing are off. So
  are the search suggestions, which send to the search engine what is typed,
  and sites cannot ask whether a payment method is saved.
- **No interruptions.** Sites cannot send notifications, except one that
  proves to need them.
- **Continuity.** The browser opens where it was left, and asks where each
  download goes.
- **Ctrl+Tab goes back to the last tab used**, the gesture of Alt+Tab, for
  the reasons in [0008](0008-keyboard-shortcuts.md).
- **The same toolbar, in the same order**, so the hand finds the same button
  in the same place everywhere (the custodian, 2027-01-02). The bookmarks bar
  is always shown.
- **A color for each profile**, grey for the personal one and blue for the
  work one: a signifier of which identity is in front, before acting in the
  wrong one ([0000](0000-human-centered-design.md)). Light or dark follows
  the system.

The settings were read from the six profiles at home (**measured** by the
`nixos` session, Chromium 159, 2027-01-02). The names come from the
interface's own texts, and the list was corrected the same day, after the
custodian went through it on those profiles. The switch for the automatic
passkeys is not in it: Chromium hides it once the offer to save passwords is
off (**measured** by the `nixos` session, in Chromium's resources). What the
profiles hold by default is left out, such as Google as the search engine,
the languages and the tab search button.

## Alternatives

- **Firefox with Chromium only for CRD:** a targeted exception that would
  keep 0007's shortcut. Dropped: two browsers on every machine, against
  minimalism and a small attack surface.
- **Firefox with the test flag** `dom.events.testing.asyncClipboard`: a
  testing switch turned into a daily setting. Dropped.
- **Firefox, kept as it is:** CRD without a clipboard. That is the problem
  this record exists to solve.
- **Ladybird:** a truly independent engine, alpha since 2026-11-23 on Linux
  and macOS. Not yet the only browser: no extensions, no DRM, and the
  project itself makes no promises about security today (**declared**).
  The trial that 0007 planned for the alpha was skipped for this reason.
- **Vivaldi:** the same engine, so CRD works, and unlike the rest of the
  family it binds keys to its own commands, tab tiling included. It is the
  only browser that would keep both CRD and the split-view shortcut.
  Dropped: its interface is proprietary, and it bundles mail, calendar,
  feeds and notes, the opposite of minimal.
- **Brave:** the same engine, with a wallet, rewards, a VPN and an AI
  assistant on top. Too much surface.
- **ungoogled-chromium:** less Google, but Widevine and the Google services
  I live in (Gmail, Calendar, CRD) are not a given.
- **Chrome, Edge, Opera:** proprietary, with nothing CRD needs beyond
  Chromium.
- **qutebrowser:** keys configurable to the extreme on a Chromium engine,
  but Widevine is fragile and there are no extensions, so no Bitwarden.
- **Zen, LibreWolf, Floorp, Mullvad Browser, Tor Browser** and the other
  Gecko derivatives: the same clipboard limit as Firefox. The minor engines
  0007 listed (Servo, GNOME Web and the rest) are still immature.

## Consequences

- **The split-view shortcut is gone.** Chromium binds keys only to
  extension commands, not to its own, so `Ctrl + Alt + Enter` no longer
  splits the browser. The Ctrl+Alt layer of 0008 became the terminal's
  alone, until the terminal gave it up too on 2026-12-25, and two manual
  keys leave the checklist.
- **The dominant engine.** I give up 0007's argument for engine diversity.
  It weighs less than a browser that does the work.
- **Desktop integration.** Chromium follows the GTK theme less well than
  Firefox did.
- **Bitwarden freezes.** Its extension hangs in Chromium from time to time,
  which it never did in Firefox (**measured**). I accept it as part of the
  price.
- **Intermittent local paste on COSMIC.** The work NixOS session reports
  paste failures on `norvegia` in Firefox and Chromium, while
  the clipboard text remained readable outside the browser (**declared**).
  The [open report](../i1/cosmic-browser-paste.md) keeps the observations
  and what to check on recurrence. No common cause or link to CRD has been
  established, and the report does not change the browser choice. Whether it
  happens under GNOME too is not known yet.
- **Widevine costs configuration.** On NixOS it needs a package override
  and an unfree exception, where Firefox downloaded it at runtime.
- **The default browser** is no longer declared, since 2027-01-02: the
  choice belongs to Settings ([0004](0004-nixos.md)). On GNOME, Chromium
  ([0019](0019-gnome.md)) already opens HTML and https with no choice saved
  (**measured** on `luna` and `deck` by the `nixos` session, 2027-01-02). On
  COSMIC, whose list names another browser, it had to be chosen once in the
  Settings of each host ([0005](0005-cosmic.md), Alternatives).

## Revisit when

- Ladybird ships extensions and reaches beta. Then try it as the only
  browser, starting from CRD's clipboard.
- Firefox grants `clipboard-read` persistently per site.
- Chromium lets keys be bound to its own commands: the split-view shortcut
  comes back.

Connections:

- [0008 — Keyboard shortcuts](0008-keyboard-shortcuts.md)
- [0010 — Secrets: Bitwarden](0010-secrets-bitwarden.md)
- [0014 — Bookmarks: Floccus](0014-bookmarks-floccus.md)
- [0007 — Firefox](0007-firefox.md)
- [0004 — NixOS, with flakes and Home Manager](0004-nixos.md)
- [0005 — COSMIC desktop](0005-cosmic.md)
- [0019 — GNOME desktop](0019-gnome.md)
- [Intermittent browser paste on COSMIC](../i1/cosmic-browser-paste.md)
- [0000 — Human-centered design as the criterion](0000-human-centered-design.md)
- [Customizations](../o3/customizations.md)
