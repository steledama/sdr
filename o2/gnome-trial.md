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

The installed systems confirm it (**measured** on `luna`, 2027-01-01, same
nixpkgs, a few commits of `nixos` apart): system and home together take
18050 MiB with COSMIC alone and 16698 with GNOME alone, 1352 less against
the 1328 expected from the table. About 1015 of them are the Tesseract
languages.

**Memory, first answer** (**measured** on `luna`, 2027-01-01, PSS of the
session with portals and audio, no application open, the terminal counted
apart, each desktop alone in the system):

| Session   | Quick reading | After the login | Graphics memory |
| --------- | ------------- | --------------- | --------------- |
| COSMIC    | 832 MiB       | 47 min          | 311 MiB         |
| GNOME 51  | 471 MiB       | 17 min          | 176 MiB         |

GNOME takes 361 MiB less. The readings are one per desktop, so the spread
between boots is not known; for COSMIC, a reading as root five minutes after
the login of the same boot gave 830 MiB, with 136 MiB of system services.
The quick reading does not see those, so GDM is not counted. Chromium had
been open in the GNOME session and was closed shortly before.

**GNOME alone with GDM** is what runs on `luna` (`nixos` acaa39a): the
custodian chose a full trial, without COSMIC beside it, on all three hosts.
The way back is the previous generation, or reverting that commit. `deck`
and `game` are configured but not built or activated yet (**declared**, the
`nixos` session, 2027-01-01). GNOME 51 locks the screen only if GDM answers
(read in its code): under GDM, Super+L locks it on `luna` (**measured**, the
custodian's test, 2027-01-01).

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

1. **Days of work in GNOME without extensions**, the custodian's notes on
   windows, keys and horizontal workspaces, and on each time COSMIC's tiling
   is missed and for which layout. V-Shell only if the workspaces weigh.
2. **`deck` and `game`**, for use and not for measures: built and activated
   from `nixos` when they can be reached.
3. **Memory again only if it is in doubt**, with
   [session-memory.py](session-memory.py) and its quick reading, browser and
   other applications closed. An indicative figure is enough, since memory is
   not what decides (the custodian, 2027-01-01).

Dropped on 2027-01-01, when the custodian chose GNOME alone: both desktops
in one system, the cost of their living together, and the days in COSMIC
without tiling.

## Completion criterion

0005 carries the measures and is confirmed, or a new record supersedes it.
If COSMIC stays, GNOME's alternative says it was tried again and why it was
dropped, and `nixos` goes back to COSMIC.
