---
cycle: runtime
---

# Intermittent browser paste on COSMIC

Open report. The work NixOS session reported two episodes on `norvegia`
(**declared**; work NixOS, `kb/troubleshooting.md`, «Appunti su COSMIC»,
commit `86c492a`). The custodian has since declared one on `deck`, a home
host, without details. The home hosts moved to GNOME on 2027-01-01 and 02
([0019](../kb/0019-gnome.md)), and `norvegia` on 2027-01-02 (**declared**,
the work NixOS session): a recurrence on any of them would rule out COSMIC as
the only cause. Record new observations separately by host.

## Observations on `norvegia`

- **Firefox**, before [0013](../kb/0013-chromium.md), version not recorded:
  text copied outside the browser would not paste even into the address bar,
  by keyboard or menu. `wl-paste` still read the text. Paste recovered without
  intervention.
- **Chromium 159**, 2026-12-28, native Wayland: the context menu's Paste item
  was disabled. COSMIC Text Editor could paste, and `wl-paste --list-types`
  listed `text/plain`. No relevant journal error was reported. Without
  restarting, copying a word in Chromium, pasting it into the editor,
  copying the original text again from the editor, and pasting it into
  Chromium restored paste. The full sequence worked once; the smallest
  effective step is unknown.

## Observations on `deck`

**Declared** by the custodian, reported by the home NixOS session (home
NixOS, `kb/troubleshooting.md`, «Incolla nel browser su COSMIC», commit
`41a2a99`): browser paste has failed there too. Date, browser and version,
source application and how it recovered are not known. The custodian decided
to wait for it to happen again and investigate then. It does not establish a
common cause with `norvegia`.

## The custodian's account

**Declared**, 2026-12-29, for no particular host or episode: it happens now
and then, in Chromium and earlier in Firefox. When the browser does not
paste, an editor does, and copying and pasting from the browser seems to
unblock it. The custodian fears that home and work share the problem.

## What the observations establish

The text was available outside the browser in both `norvegia` episodes, so
neither establishes a system-wide clipboard failure. A problem with Wayland selection
handling between the browser and compositor is a hypothesis; similar symptoms
in two browsers do not establish a common cause. The Firefox address-bar
failure is distinct from a web page's Async Clipboard permission, which is
part of the CRD decision in [0013](../kb/0013-chromium.md). CRD activity is a
variable to record, not an established cause. Keep OSC 52/TUIOS and image
paste separate from this report about local text paste.

## On recurrence

Before trying the workaround, use dummy text and note the host, date,
browser version, desktop (GNOME or COSMIC) and its version, native Wayland
or XWayland if known, source application, destination (address bar or page),
keyboard and menu results, paste result in the desktop's text editor, MIME
types from `wl-paste --list-types`, and whether CRD is active. Do not retain actual clipboard contents.

If useful, try a separate browser instance with a temporary profile and no
extensions, leaving the failing instance open. Note whether starting the
second instance changes the symptom. Success in the second instance does
not distinguish process, profile and extensions; failure in both suggests
a shared factor but does not identify it.
