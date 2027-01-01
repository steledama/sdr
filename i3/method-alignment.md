---
cycle: dev
objective: S
method_commit: 944178949b2a6a668379c4bc77ce11d31b637a89
reviewed_at: 2027-01-01
status: aligned
---

# Method alignment

The cursor of this repository's channel with the method's canon: the
frontmatter names the last `method` commit taken in. The body keeps the
deliberate adaptations, which the next review should not report again,
and the verdict on the alignment, updated in place; the history of the
reviews is the git history of this file. `sdr` reads the canon at `main`
through the `method/` symlink, without a tag.

## Adaptations

- **The records are the nodes.** Every node in `kb/` is a numbered
  decision record. The number is derived from the file name, so it needs
  no facet; a node without a number would be a concept or a reference.
- **Lifecycle as maturity.** `status: proposed | accepted | superseded`
  stands in for the canon's `status: draft | mature`, declared in
  `o3/kb_tools.toml` with the `Connections` footer label (`kb/node.md`, method `dff7f2f`). A record
  is refined in place; a new record supersedes it only when the choice
  itself changes.
- **The sheets are prescriptions.** `o3/customizations.md` and
  `o3/shortcuts-legend.md` are derived from the records and act on the
  machines and on the desk; the legend is released as a PDF.
- **Canonical skills, as the first pilot.** `cycle`, `eval`, `exec` and
  `commit` are wrappers of the canon's protocols (`85e61ed`, prescription
  `skills-pilot-sdr`); `kb` and `method` joined them after the pilot, so
  `/kb` and `/method` no longer mean reading the canon by hand. Profiles
  exist for `eval`, `exec`, `kb`, which declares the audit commands, and
  `method`, which declares `mode: main` (canon `0ab35b1`).
  There is no `autonomy.md` and no `o3/commit_gate.toml`: every outcome
  beyond the ordinary is a proposal ratified in session, and audit and
  view check run by hand.

## Verdict

Aligned with the canon at the marker (`main` at `9441789`), with the
adaptations above. The view's accent is assigned by `nixos`, the
coordinator on luna; `ACCENT` in `o3/view/project.py` is its fallback copy.

## Limits

- Host configurations outside the repositories have not been verified.
