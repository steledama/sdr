---
cycle: dev
---

# Profile of `method` — sdr

This repository's own part of the canonical
`method` (`method/../.claude/skills/method/SKILL.md`): it adds surfaces
and checks, it does not change the marker protocol.

## Canon root

The `method` checkout resolves from the `method/` symlink
(`../method/kb`).

## Version

`mode: main`: `sdr` reads the canon at `main` through the symlink, and the
`method` checkout is brought forward with `git pull --ff-only` when its
working tree is clean.

## Surfaces

Besides the common list:

- the wrappers in `.claude/skills/` and the profiles in `o3/skills/`;
- `o3/kb_tools.toml` and `o3/view/project.py`;
- the two sheets in `o3/`, which no canon change may leave out of sync
  with the records.

## To preserve

- the shape of the records decided on 2026-11-29 (`CLAUDE.md`): numbered
  nodes, `status` as maturity, the `Connections:` footer;
- the provenance markers **measured**, **declared**, **derived**;
- the legend's release as a one-page A4 PDF, never committed.

## Verification

```bash
python3 method/../o3/kb_tools.py --root . audit
python3 method/../o3/skill_tools.py audit
python3 method/../o3/view/build.py --root . --check
```
