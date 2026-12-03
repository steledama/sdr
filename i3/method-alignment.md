---
cycle: dev
objective: S
method_commit: 2266d2b9b911c582f1555c98e5ebdb87c8697bdc
reviewed_at: 2026-12-03
status: aligned
---

# Method alignment

The cursor of this repository's channel with the method's canon: the
frontmatter names the last `method` commit taken in. The body keeps the
deliberate adaptations, which the next review should not report again,
and the verdict on the alignment, updated in place; the history of the
reviews is the git history of this file. `sdr` reads the canon at `main`
through the `method/` symlink, without a tag.

The prescription `skills-pilot-sdr` closed with the round `dad7430`;
its report is acquired in `method` at `2266d2b`.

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
- **`/kb` and `/method` not installed.** The pilot covers four skills;
  when a knowledge-base or alignment review is due, its canonical
  protocol is read straight from the canon (`method/../.claude/skills/`).

## Verdict

Aligned with the canon at the marker (`main` at `2266d2b`), with the
adaptations above.

## Limits

- Host configurations outside the repositories have not been verified.
