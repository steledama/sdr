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

**GNOME alone with GDM** is what runs on `luna`, `deck` and `game` (`nixos`
acaa39a): the custodian chose a full trial, without COSMIC beside it, on all
three hosts. `luna` changed on 2027-01-01, the other two on 2027-01-02
(**measured**, GNOME's session and GDM run on all three, no failed unit on
`deck` and `game`). The way back is the previous generation, or
reverting that commit. GNOME 51 locks the screen only if GDM answers
(read in its code): under GDM, Super+L locks it on `luna` (**measured**, the
custodian's test, 2027-01-01).

**How its defaults are declared**: in the system module that installs it, as
a dconf database under the user's own, so Settings stays free and wins. It
follows the criterion of [0004](../kb/0004-nixos.md). Two ways from the home
would save the `sudo`, and were dropped on 2027-01-02; they belong in
GNOME's record, if it is written:

- **Home Manager's `dconf.settings`** writes the declared keys again at every
  activation and erases the choice made in Settings (**declared**, read in
  the module by the work session).
- **A dconf profile installed from the home** works only under a name of its
  own and with `DCONF_PROFILE`, since the system's `user` profile comes first
  and GDM's module creates it anyway; GDM's entries would have to be copied
  (**declared**, tried by the `nixos` session on `luna` in isolation, not in
  a real session). Too much to save a rebuild now and then.

The keys declared today, on the three hosts, are those of the notes below,
and «Log Out» always shown in the menu (`nixos` 7a9a224).

**Which application opens a file**: nothing is declared, and the choice
stays in Settings. With no choice saved, PDF opens in Papers, PNG, WebP and
TIFF in Loupe, HTML and https in Chromium (**measured** by the `nixos`
session on `luna` and `deck`, 2027-01-02; `game` was off). One limit, accepted
for now: in TUIOS panes `XDG_CURRENT_DESKTOP` is empty, so GNOME's list is not
read, and with no choice saved PDF, PNG, JPEG and WebP go to Chromium and TIFF
to NAPS2 (**measured** on `luna`, same session). A possible remedy is a
default in the system module, which the user's choice would still override.

**Shortcuts** (**measured**, the schemas of GNOME 51): half screen is
Super+Left and Super+Right, maximize Super+Up, next application Alt+Tab, next
workspace Super+Alt or Ctrl+Alt with Left and Right, close Alt+F4. There is no default key
for focus by direction.

**Workspaces** are horizontal in GNOME 51 and no setting of Mutter's was
found to change it; the shell's code still handles vertical ones, and the
extension V-Shell, in nixpkgs for 49 to 51, offers them (**declared**, its
description). 0005 holds vertical workspaces as a choice that must not
change, so this weighs in the verdict.

## The custodian's notes

Pros and cons are gathered here as they come; the choice is made only at the
end of a serious trial (the custodian, 2027-01-01).

- **Continuity with Windows is an advantage of GNOME over COSMIC**
  (2027-01-01). Work, and life in general, often lead back to a Windows
  machine, and muscle memory that holds on both is worth having:
  - horizontal workspaces, changed with Ctrl+Alt+Left and Right. Windows lays
    its desktops out the same way, with Ctrl+Super in place of Ctrl+Alt;
  - a window closed with Alt+F4, which is Super+Q in COSMIC;
  - maximize and restore with Super+Up and Down, half screen with Super+Left
    and Right. In COSMIC Super with the arrows moves the focus.

  On the other side of the scale, 0005 holds vertical workspaces for the
  scarce height and for keys that match the movement.
- **Worth going further and giving GNOME the keys of Windows 11**, after
  trying its virtual desktops on `game` (2027-01-01). Set by hand on `luna`:
  Super+E opens the file manager, as in Windows, and Super+B the browser.
  Asked of `nixos` the same day, to be declared for the three hosts: these
  two, Ctrl+Super+Left and Right to change workspace beside the keys of
  today, Super+D to show the desktop, Super+I for the settings.
  They all work (**measured**, the custodian's test on `luna`, 2027-01-02).
- **Fewer keys of our own** (2027-01-02): file manager, browser and terminal
  are in this order in the dash, opened with Super+1, 2 and 3, as Windows
  does with its taskbar. Super+Enter and Super+B go at once, so that the
  hand learns the numbers; asked of `nixos` the same day, with the order of
  the dash for the three hosts. Super+E stays: it works on any Windows,
  whatever the order of its taskbar.
- **Super+L also turns the monitor off** (**measured**, the custodian on
  `luna`, 2027-01-02). So Super+Shift+O and `wlopm`
  ([0008](../kb/0008-keyboard-shortcuts.md)) are not needed in GNOME: one
  customization less, and `nixos` was asked the same day to remove `wlopm`.
  The difference is that coming back asks for the password.
- **Alt+Tab by window, as in Windows** (2027-01-02): GNOME's Alt+Tab goes by
  application, so two windows of the browser are one entry, and Super+1 to 9
  do not go through them either (read in the code of GNOME 51). Asked of
  `nixos` the same day, for the three hosts: Alt+Tab on the windows, with
  Super+Tab left on the applications. Alt+Tab works (**measured**, the
  custodian's test on `luna`, 2027-01-02). Nothing is lost, and one key more
  behaves the same on both systems. A new window needs no key of ours:
  Ctrl+N does it in the browser and in the file manager.
- **Very likely the final choice, at home and at work** (2027-01-02): an
  intention of the custodian's, not yet the verdict of the trial.
- **First impression: positive** (2027-01-01). Two advantages, the
  familiarity with Windows and the measures that deny «elephantine», seem to
  outweigh what is lost.
- **The missing tiling weighs less than expected** (2027-01-01). COSMIC's is
  not in niri's manner, and it was used only to split the 21:9 in two side by
  side, which GNOME's shortcuts do well. The rest of the work goes through
  workspaces, and TUIOS has its own tiling, with a layout in niri's manner
  too.
- **Against GNOME** (2027-01-01): vertical scrolling of the workspaces is
  still held better, above all on a 21:9, and Super+Q more comfortable and
  natural than Alt+F4. Having them in GNOME has a cost to weigh:
  customization, and muscle memory betrayed on Windows, which turns hostile.
  Both stay out of the trial: if the choice goes to GNOME, it is for having
  almost everything by default, few customizations, and at home the muscle
  memory that standard Windows, met everywhere, asks for.
- **The dash is not missed**: GNOME shows it only in the overview, also with
  no window open (2027-01-01).

## Steps

1. **Days of work in GNOME without extensions**, the custodian's notes on
   windows, keys and horizontal workspaces, and on each time COSMIC's tiling
   is missed and for which layout. V-Shell only if the workspaces weigh.
2. **Use on `deck` and `game`** too, the custodian's notes on what differs
   from `luna`: touch, rotation and battery on `deck`, NVIDIA on `game`.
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
