---
cycle: dev
objective: S
method_commit: 307c431ff8543bbbaad9f9abffea9e3e9e5a3334
reviewed_at: 2026-11-29
status: aligned
---

# Method alignment

The cursor of this repository's channel with the method's canon: the
frontmatter names the last `method` commit taken in. The body keeps the
deliberate adaptations, which the next review should not report again,
and the verdict on the alignment, updated in place; the history of the
reviews is the git history of this file. `sdr` reads the canon at `main`
through the `method/` symlink, without a tag.

The prescription `published-canon-in-readme` is adopted at
`925fb8b`: the README's «Method» section links the published canon and
declares the version read, `main` through the symlink, and the catalog
has moved from the README to `kb/kb.md`.

The prescription `english-only` is adopted at `bb5e271`: collection
items carry `cycle` and `objective`, `o3/view/project.py` uses the
English fields, the marker says «adopted», and commits carry the English
trailers. Audit, view build, deadlines and commit gate pass.

The prescription `english-view-api` is adopted at `aebea16`, verified
there: the only local Python, `o3/view/project.py`, imports nothing
from `sources`, the repository does not launch `canon.py` and has no
local tests, and the view build passes against the canon at `307c431`.

## Adaptations

- **The records are the nodes.** Every node in `kb/` is a numbered
  decision record. The number is derived from the file name, so it needs
  no facet; a node without a number would be a concept or a reference.
- **Lifecycle as maturity.** `status: proposed | accepted | superseded`
  stands in for `stato`, declared in `o3/kb_tools.toml` with the
  `Connections` footer label (`kb/node.md`, method `dff7f2f`). A record
  is refined in place; a new record supersedes it only when the choice
  itself changes.
- **The sheets are prescriptions.** `o3/customizations.md` and
  `o3/shortcuts-legend.md` are derived from the records and act on the
  machines and on the desk; the legend is released as a PDF.
- **Canonical skills, as the first pilot.** `cycle`, `eval`, `exec` and
  `commit` are wrappers of the canon's protocols (`85e61ed`, prescription
  `skills-pilot-sdr`), with profiles only for `eval` and `exec`. There is
  no `autonomy.md` and no `o3/commit_gate.toml`: every outcome beyond
  the ordinary is a proposal ratified in session, and audit and view
  check run by hand.

## Verdict

Aligned with the canon at the marker (`main` at `307c431`, after v0.8.1), with the adaptations above.
