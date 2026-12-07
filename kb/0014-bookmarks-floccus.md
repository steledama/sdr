---
status: accepted
---

# 0014 — Bookmarks: Floccus

- **Area:** browser, bookmarks

## Context

Bookmarks follow me across machines and browsers. Every browser offers its
own sync, tied to its own account: Firefox Sync, Google's for Chrome. That
ties the bookmarks to the vendor, and changing browser becomes a migration,
as the move from Firefox to Chromium ([0013](0013-chromium.md)) showed.

Before Floccus I used Eversync, another sync extension, which proved much
worse in daily use (**measured**, from memory).

## Decision

**Bookmarks are synced by Floccus, a browser extension, through Google
Drive.** The browser's own sync stays off.

The browser is the extension's host, not the owner of the bookmarks. Any
browser that runs Floccus reaches the same set, so the choice of browser
stays free of lock-in.

With Bitwarden ([0010](0010-secrets-bitwarden.md)), Floccus is one of the
two extensions that every browser must support. Together they turn the
browser into an interchangeable part: passwords and bookmarks live outside
it.

## Alternatives

- **The browser's own sync** (Firefox Sync, Chrome sync): it works out of
  the box, but only within one vendor's browsers. Dropped: it is the
  lock-in this record exists to avoid.
- **Eversync:** used before Floccus, dropped because it proved much worse
  in use (**measured**, from memory).

## Consequences

- A browser without extensions cannot be the only browser: this is one of
  the reasons Ladybird is not yet a candidate ([0013](0013-chromium.md)).
- The bookmarks depend on a Google account for storage, not for the
  browser: the backend can change inside Floccus without changing browser.
- Floccus is set up by hand in each browser profile, at home and at work.

## Revisit when

- Floccus stops being maintained, or loses its Google Drive backend.
- A browser worth adopting does not run it.

Connections:

- [0013 — Chromium](0013-chromium.md)
- [0010 — Secrets: Bitwarden](0010-secrets-bitwarden.md)
