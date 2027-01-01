---
summary: "GNOME is tried against COSMIC on luna, and 0005 is confirmed or superseded on measures: disk, memory, and how much tiling the work really uses."
cycle: runtime
---

# GNOME trial

## Origin

The custodian wants to try GNOME again (2027-01-01).
[0005](../kb/0005-cosmic.md) dropped it as «elephantine underneath», an
impression never measured, and for tiling that needs extensions. The
tiling in use today seems very basic to the custodian, and GNOME's own
shortcuts may be enough.

## Questions

1. **Disk**: how much each desktop adds.
2. **Memory**: how much each session uses, in the same conditions.
3. **Workflow**: how much tiling is used, and whether GNOME's shortcuts
   replace it.

## Current state

**Disk, answered** (**measured** on `luna`, 2027-01-01, `nixos` 66ae505,
variants of its system built and not activated). Space added to the same
system and home without a desktop:

| Variant                                     | Added    | Without OCR and voice data |
| ------------------------------------------- | -------- | -------------------------- |
| COSMIC 1.12, as configured                  | 3238 MiB | 1579 MiB                   |
| GNOME 51, equivalent apps and services      | 1910 MiB | 1265 MiB                   |
| GNOME 51, as NixOS installs it              | 2087 MiB | 1442 MiB                   |

The data left out of the last column are 1015 MiB of Tesseract languages,
which come with COSMIC's Document Reader, and 645 MiB of MBROLA voices,
which come with speech-dispatcher in both. On disk GNOME is not the heavier.

**Memory, COSMIC alone**: the session takes 830 MiB of PSS, portals and
audio included, the system services 136 MiB (**measured** on `luna`,
2027-01-01, as root, five minutes after the login, no application open). A
quick reading 42 minutes later in the same boot, without root and with the
terminal open but counted apart, gives 832 MiB. One reading of each kind, so
the spread between boots is not known. GNOME is still to be measured. An
earlier figure of 690 MiB is discarded: it missed the portals.

**One system with both desktops** evaluates with `cosmic-greeter` and offers
both sessions, but turns Bluetooth back on (**measured**, evaluation of
`nixos` 66ae505, not built, 2027-01-01). Two things to settle in GNOME 51,
read in its code and schemas: it locks the screen only if GDM answers, and
it suspends after 15 minutes, on mains power too.

**Shortcuts** (**measured**, the schemas of GNOME 51): half screen is
Super+Left and Super+Right, maximize Super+Up, next application Alt+Tab, next
workspace Super+Alt+Left and Right, close Alt+F4. There is no default key
for focus by direction.

**Workspaces** are horizontal in GNOME 51 and no setting of Mutter's was
found to change it; the shell's code still handles vertical ones, and the
extension V-Shell, in nixpkgs for 49 to 51, offers them (**declared**, its
description). 0005 holds vertical workspaces as a choice that must not
change, so this weighs in the verdict.

## Steps

1. **A few days in COSMIC without tiling** (Super+Y), the custodian noting
   each time it is missed and for which layout.
2. **GNOME beside COSMIC in the same system**, chosen at login, with
   `cosmic-greeter` unchanged: proposed by the home `nixos`, which prepares
   it with the custodian. It replaces the separate boot entry asked for
   first, which returns only if living together costs nearly as much memory
   as the difference between the two. On `luna`, a server, GNOME's suspend
   is off before the first login.
3. **Memory, on `luna` only**, with
   [session-memory.py](session-memory.py) and its quick reading, taken by
   the agent a few minutes after the login, browser and other applications
   closed. An indicative figure is enough, since memory is not what decides
   (the custodian, 2027-01-01). GNOME and then COSMIC again, both
   installed: the second against 830 MiB gives the cost of living together.
   Going from one to the other is a logout; a reboot only if processes of the
   other desktop remain. GNOME alone is measured only if that cost is large.
4. **Days of work in GNOME without extensions**, the custodian's notes on
   windows, keys and horizontal workspaces. V-Shell only if they weigh, and
   only after the memory measure.
5. **`deck` and `game`**, for use and not for measures, once the screen lock
   is settled: GDM for both desktops is the candidate, if COSMIC still
   locks under it.

## Completion criterion

0005 carries the measures and is confirmed, or a new record supersedes it.
If COSMIC stays, GNOME's alternative says it was tried again and why it was
dropped, and GNOME leaves `nixos`.
