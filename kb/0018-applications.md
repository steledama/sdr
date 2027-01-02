---
status: accepted
---

# 0018 — Applications

- **Area:** applications

## Context

Most programs on the desk do not need a record: they come with a choice
that has one, or they do one small job. Still, each program installed is a
cost every host pays, at every update, and a list kept nowhere grows by
habit. The Christmas clean-up of 2026-12-25 showed it: AbiWord, Gnumeric,
Inkscape and Seahorse had not been used for a long time, and fish had
become a weight ([0017](0017-shell.md)).

The inventory below is what remains, read from the home `nixos`
(`o3/home/default.nix`, `o3/modules/home/`, `o3/hosts/`) and from the
application library on `luna` (**measured**, 2026-12-25; completed on
2026-12-29 with the programs the first reading had missed).

## Decision

**One inventory, here: every application of the desk has a record or a
line of reason.** The records give the big choices; the other
applications get one line each; tooling is listed by group, not by
package, because it belongs to the projects and the configuration, not
to the desk. A program that is in none of these lists has no reason to
be installed.

### With a record

| Program                          | Role                               | Record                                  |
| -------------------------------- | ---------------------------------- | --------------------------------------- |
| GNOME                            | desktop                            | [0019](0019-gnome.md)                   |
| foot                             | terminal emulator                  | [0012](0012-terminal-tuios.md)          |
| TUIOS                            | multiplexer                        | [0012](0012-terminal-tuios.md)          |
| bash                             | shell                              | [0017](0017-shell.md)                   |
| Vim                              | terminal text editor               | [0016](0016-terminal-editor.md)         |
| Chromium                         | browser                            | [0013](0013-chromium.md)                |
| Bitwarden (extension and `bw`)   | secrets                            | [0010](0010-secrets-bitwarden.md)       |
| Floccus                          | bookmarks, a browser extension     | [0014](0014-bookmarks-floccus.md)       |

### GNOME's own applications

Files, Text Editor, Loupe (images), Showtime (video), Papers (PDF),
System Monitor and Settings, with the built-in screenshot: the desk's
everyday graphical tools, chosen with the desktop
([0019](0019-gnome.md)). Beside them the library
keeps three system entries on purpose: Print management (CUPS), the
NixOS Manual and the advanced network configuration. It also shows three
entries that nobody chose: GNOME's Extensions and Tour, which come with the
desktop, and Syncthing's web page (**measured** on `luna`, 2027-01-02).

### Other applications

| Program        | Where          | Why                                                                 |
| -------------- | -------------- | ------------------------------------------------------------------- |
| Syncthing      | every host     | keeps `~/sync` in step across the home mesh ([0009](0009-home-server-k17.md)) |
| rclone         | every host     | mounts Google Drive, streamed over FUSE                             |
| Claude Code, Codex, Pi | every host | the coding agents that do most of the work in the terminal; a line, not a record, for now |
| lftp           | every host     | FTP, SFTP and FTPS, used rarely                                     |
| btop           | every host     | a resource monitor that works over SSH, where GNOME's is not       |
| md2pdf         | every host     | Markdown to PDF, for the shortcuts legend's release among others   |
| NAPS2          | `luna`         | the scanner, with OCR                                               |
| aMule          | `luna`         | peer-to-peer downloads into `~/sync`, a service with a web interface |
| gwscli         | `luna`         | Gmail, Calendar and Drive for the agents' sessions                  |
| OpenRGB        | `game`         | the lights of the children's tower                                  |
| Docker         | `game`         | containers                                                          |
| llama.cpp, whisper.cpp | `game` | local models and transcription on the GPU                        |

### Tooling, by group

- **Development:** git, gh, lazygit, sqlite, Node.js, Python, PHP, gcc
  and make, with the language servers and formatters of the editor and
  the agents.
- **Terminal utilities:** fzf, zoxide, direnv, jq, ripgrep, tree, bc,
  zip, imagemagick, ffmpeg, poppler-utils, qpdf, openssl, fastfetch, wev,
  wl-clipboard, and nano, the rescue editor from the NixOS base
  ([0016](0016-terminal-editor.md)).
- **Services behind other choices:** keyd, which makes Caps Lock the
  prefix ([0008](0008-keyboard-shortcuts.md)), and socat, which carries the
  agents' events to TUIOS's daemon ([0012](0012-terminal-tuios.md)).
- **System and network diagnostics:** the base list of `o3/hosts/default.nix`,
  from `lsof` and `pciutils` to `nmap` and `termshark`, and `nvtop` on
  `game`.
- **The configuration's own scripts and services**, such as `remoto`, the
  OCR on the CPU or scan-to-FTP: they belong to the home `nixos`, which
  documents them, and are not listed one by one.

### Versions to watch

The version scripts of the home `nixos` (`system-versions.sh`,
`home-versions.sh`), which decide updates, follow the programs of this
inventory that change often and weigh at build time: the kernel,
Chromium, GNOME, foot, TUIOS, bash, Vim, Git, Node.js, Docker, Syncthing,
the agents, and per host NAPS2, llama.cpp and whisper.cpp. A program added
here that is heavy or fast-moving joins them; a program dropped here
leaves them.

## Alternatives

Dropped from the desk, so that they are not reinstalled by habit:

- **COSMIC's applications** (until 2027-01-01): they left with the desktop
  ([0005](0005-cosmic.md)), replaced one for one by GNOME's.
- **wlopm** (until 2027-01-02): it turned the screen off on COSMIC; in GNOME
  Super+L does it ([0008](0008-keyboard-shortcuts.md)).
- **AbiWord, Gnumeric, Inkscape** (until 2026-12-25): a word processor,
  a spreadsheet and a vector editor, not used for a long time
  (**declared**, the custodian; `nixos` commit b780e37).
- **Seahorse** (until 2026-12-25): the keyring's graphical manager; the
  keyring works without it ([0010](0010-secrets-bitwarden.md)).
- **fish** (until 2026-12-25): replaced by bash ([0017](0017-shell.md)).
- **Helix** (until 2026-12-24): replaced by Vim
  ([0016](0016-terminal-editor.md)).
- **yazi** (until 2026-12-16): the terminal file manager, whose place
  TUIOS took (`nixos` commit 0bc9c23).
- **herdr** and **Firefox**: replaced by TUIOS and Chromium, in their
  records ([0012](0012-terminal-tuios.md), [0013](0013-chromium.md)).

## Consequences

- Installing a program means adding its line here, with its reason, and
  to the version scripts if it is heavy or fast-moving; removing one
  means moving its line to Alternatives.
- A periodic clean-up reads this list against what is used, as on
  2026-12-25.
- The `nixos` repositories, home and work, follow this inventory; their
  own packages that are not here are tooling or need a line.

## Revisit when

- A group of tooling grows into something used every day, which then
  needs its own line or record.
- An application here goes unused for months: it moves to Alternatives.

Connections:

- [0012 — Terminal: foot with TUIOS](0012-terminal-tuios.md)
- [0017 — Shell: bash](0017-shell.md)
- [0016 — Terminal text editor: Vim](0016-terminal-editor.md)
- [0019 — GNOME desktop](0019-gnome.md)
- [0010 — Secrets: Bitwarden](0010-secrets-bitwarden.md)
- [0013 — Chromium](0013-chromium.md)
- [0008 — Keyboard shortcuts](0008-keyboard-shortcuts.md)
- [0005 — COSMIC desktop](0005-cosmic.md)
- [0014 — Bookmarks: Floccus](0014-bookmarks-floccus.md)
- [0009 — Home server: a GMKtec K17 with Lunar Lake at pole B](0009-home-server-k17.md)
