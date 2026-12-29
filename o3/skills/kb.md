---
cycle: dev
---

# Profile of `kb` — sdr

This repository's own part of the canonical
`kb` (`method/../.claude/skills/kb/SKILL.md`).

## Canon root

`method/..`, the default. The local corpus is `kb/**/*.md`, excluding
`kb/kb.md`; the canon's nodes behind `method/` are not part of it.

## Audit and perimeters

```bash
python3 method/../o3/kb_profile.py --root . --states proposed accepted superseded
python3 method/../o3/kb_tools.py --root . audit --format markdown
python3 method/../o3/skill_tools.py audit
python3 method/../o3/skill_tools.py rank --root method/..
```

The nodes are the numbered records; `status` stands in for maturity
(`o3/kb_tools.toml`). There is no code to inventory or cover: `inventory`
and `coverage` do not apply.

## Domain review

Check the provenance markers (**measured**, **declared**, **derived**)
against their sources, and that every dropped option stays in
Alternatives. The two sheets in `o3/` must match the records: every
customization and shortcut, its kind, the counts and the totals.

## After an intervention

Rerun the audit above and, on `luna`, the view check
`python3 method/../o3/view/build.py --root . --check`.
