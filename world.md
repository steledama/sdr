# World

The runtime World of `sdr` is **the workstation in use**: the person in
the chair, the desk, the monitor and the computers, the operating system,
the desktop, the apps and the shortcuts that tie them together, at home
and at work. The records decide about it; the machines carry the
decisions out.

## Surfaces of the membrane

Register of the World pole, twin of [`goal.md`](goal.md). Contract in
[world-register](method/world-register.md).

- `method/` — host-local symlink to `../method/kb`, the nodes of the
  method's canon ([steledama/method](https://github.com/steledama/method)).
  It resolves only on a machine with the `method` checkout next to this
  one; on GitHub it is a dangling link.
- GitHub releases — the shortcuts legend as a one-page PDF, derived from
  the Markdown and never committed ([CLAUDE.md](CLAUDE.md)).
- The view — `view/`, derived from the registers and collections by the
  canon's builder and never committed. The home coordinator `nixos`
  serves it at `luna:8002/sdr/`, in the home group's site, from a clean
  commit of the checkout on `luna`.
- The checkouts — two, kept in step through GitHub: `luna` at home,
  which serves the view, and `svezia` at work, the server that also hosts
  the work NixOS configuration. `sdr` is the public bridge between the
  two private NixOS repositories, so each side reads and updates it where
  it works ([CLAUDE.md](CLAUDE.md)).
- `screenshots/` — captures of the setup in use, referenced by the
  records: they are evidence, not decoration.

## Territory

- **The person in the chair** — the custodian, whose hours at the desk are
  the measure of every choice (record 0000).
- **The hardware** — the monitor, the computers and the candidates on the
  [watchlist](i2/watchlist.md).
- **The machines** — the NixOS configurations that follow the records and
  declare their divergences: `nixos` for the home machines, which also
  coordinates the home group and reads `sdr`, and a separate configuration
  for the work machines, maintained apart.
- **Upstream projects and vendors** — NixOS, COSMIC, foot, TUIOS, Chromium
  and the hardware makers, whose documentation is the source of the
  **declared** claims.

## Sources

- **measured** — tests on the custodian's own hardware; the evidence lives
  in the record and, where useful, in `screenshots/`. Some are from memory,
  and the record says so.
- **declared** — vendor pages, reviews and upstream documentation, linked
  from the record that uses them; the custodian's own word; and the
  knowledge bases of the configurations (`nixos` at home, the work one),
  named in the record. Sources are not mirrored here: a link can rot, and
  the record's *revisit when* covers it.
- **derived** — computed in the record from the two above.
