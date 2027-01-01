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

**Memory, one side only**: the processes of the COSMIC session take about
690 MiB of PSS (**measured** on `luna`, 2027-01-01, session open for 45
minutes, Xwayland included). It is provisional: the comparison needs both
sessions just after login.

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
2. **GNOME as a separate boot entry on `luna`**, prepared by the home
   `nixos` and asked of its session on 2027-01-01. COSMIC stays the default,
   untouched. Each passage is a reboot, with a short stop of the services.
3. **Memory in both sessions**: after a fresh login with no application
   open, after the same wait, then with the same applications. Sum of PSS of
   the session's processes, and the system's available memory.
4. **Days of work in GNOME without extensions**, the custodian's notes on
   windows, keys and horizontal workspaces. V-Shell only if they weigh, and
   only after the memory measure.

## Completion criterion

0005 carries the measures and is confirmed, or a new record supersedes it.
If COSMIC stays, GNOME's alternative says it was tried again and why it was
dropped, and the boot entry leaves `nixos`.
