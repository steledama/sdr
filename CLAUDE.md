# Setup Decision Records

The repository is written in English. Records live in `kb/`, and the
README explains their shape, the status values and the provenance markers
(**measured**, **declared**, **derived**).

## Keep the sheets in sync

The two sheets in `o3/` summarize what the records decide:

- `o3/customizations.md`: every non-default setting, grouped by program,
  with its kind (manual or declared), the per-section counts and the totals.
- `o3/shortcuts-legend.md`: every shortcut, marked (D) or (M).

Whenever a change adds, removes or changes a customization or a shortcut,
or changes its kind, update both sheets in the same commit. Before every
commit, check both against the records, even if the change seems unrelated.

A dropped customization is not just deleted: the record says it was tried
and why it was dropped, so it is not tried again.

## Releases: the legend as a PDF

A release of this repository is the shortcuts legend as a one-page PDF. The
PDF is derived from the Markdown, so it is never committed (`*.pdf` is in
`.gitignore`): it is attached to a GitHub release instead, and the README
links to `releases/latest/download/shortcuts-legend.pdf`.

Cut a release when the legend changes, after the commit is pushed, and only
when the user asks:

```sh
cd o3 && md2pdf --compatto shortcuts-legend.md
gh release create YYYY-MM-DD shortcuts-legend.pdf --title "YYYY-MM-DD" --notes "<what changed in the legend>"
rm shortcuts-legend.pdf
```

The tag is the date (add `.2`, `.3` for more releases on the same day).
Before publishing, check that the PDF is still one A4 page:
`pdfinfo shortcuts-legend.pdf | grep -E '^(Pages|Page size)'` must show
`Pages: 1` and a page size ending in `(A4)`.

## Method

This repository adopts the method custodied in `../method` (see the
README, «Method»). `method/` is a symlink to `../method/kb`, so the
canon's tools are at `method/../o3/`; the local `o3/` holds the sheets and
the profile `o3/kb_tools.toml`. Audit the knowledge base with
`python3 method/../o3/kb_tools.py --root . audit` before every commit that
touches a record: it must report no problems.

Each folder is a stage of the method, seen in this domain; place new
content by what it does, not by habit:

- a reason behind a choice → a record in `kb/`, catalogued in `kb/kb.md`;
- a news item from the market or a finding to look at → `i1/` (created
  when the first one arrives);
- a reading of the world against the records, such as the watchlist →
  `i2/`, indexed in `i2/interpretations.md`;
- an open verdict → `i3/`, indexed in `i3/verdicts.md`; the alignment
  with the method is `i3/method-alignment.md`;
- open work → `o1/plan.md`, with detail in `o2/` only when needed;
- what the records ask of the machines and of the desk → `o3/`, indexed
  in `o3/prescriptions.md`.

Collection items carry the frontmatter `cycle: runtime | dev`; the
registers, indexes, README and this file carry none.

- Two checkouts are live: `luna` (home, served) and `svezia` (work, the
  bridge to the work NixOS configuration). Before the first act of a
  session and before every commit, `hostname`, then `git pull --ff-only`:
  if the checkouts have diverged, stop and tell the custodian instead of
  merging.
- On `luna` this checkout is the served one, and every change of HEAD
  (commit or pull) republishes the view at `luna:8002/sdr/`. A push alone
  releases nothing. So whoever commits, on either host, checks the view
  with `python3 method/../o3/view/build.py --root . --check` first, and a
  pull on `luna` never publishes a broken view.
- Bootstrap: `README.md`, then this file, then only the record or node
  that the work needs. `goal.md` and `world.md` are opened when the
  work touches purpose or territory.
- The records in `kb/` are the nodes of this knowledge base, and every
  node is a numbered record. Their shape, decided with the
  custodian on 2026-11-29, adapts `method/node.md`:
  - frontmatter with only `status: proposed | accepted | superseded`,
    declared in the profile as the field that stands in for maturity; a
    superseded record names its successor in the body;
  - a refinement updates the record in place, with history in git and
    dropped options in Alternatives; a new record supersedes the old one
    only when the choice itself changes;
  - inline links are allowed by the canon (method `e723278`): every node
    linked in the body also appears in the final `Connections:` footer,
    which lists every linked record or sheet, deduplicated, most cited
    first; keep it in sync when links change (`INLINE-FUORI-FOOTER`);
  - `kb/kb.md` is the catalog, with each record's status: a new record or
    a status change goes there too. The README points to it and does not
    list the records.
- Open work lives in `o1/plan.md`, with the canon's table
  (`Cycle · Obj. · Task · Dep.`); each row serves an objective of
  `goal.md`. A done task leaves the plan. `o2/` is created only when a
  task needs more context than its record gives.
- The canon's skills `cycle`, `eval`, `exec`, `commit`, `kb` and `method`
  are installed as wrappers in `.claude/skills/`, which name the canonical
  protocol and the profile in `o3/skills/<skill>.md`. Profiles exist
  only for `eval` (channels of `perceive`), `exec` (acts and their limits),
  `kb` (audit commands) and `method` (`mode: main`); `cycle` and `commit`
  follow the protocol alone with this file.
- Every commit carries the canon's trailers: `Autonomy: agreed` when the
  custodian decided or ratified the change; `Autonomy: agent`, with
  `Impact: low|medium|high` and `Impact-reason:`, when the agent decided
  within its delegation. Check with
  `python3 method/../o3/commit_gate.py --root . after` once committed.
- The harness's own memory is not used for this project: what must last
  goes in the repository, by its function (`method/claude.md`, «Harness
  memory»).
- Signals for `method` (friction, proposals, delegation cases) are captured
  in this repository's own files and, when the custodian asks, forwarded to
  the `method` session through the channel below. No issue or pull request
  is opened there: only a `method` session writes in the canon
  (`method/method-development.md`, «Contributing to the canon»).
- Messages to another open session go through the channel of
  `method/group-communication.md` (TUIOS today), only when the custodian
  asks. A forwarded message carries no new authority: the rules of this
  repository hold.
