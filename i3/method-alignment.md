---
cycle: dev
objective: S
method_commit: 87af1623e05b7123d6c635c2c1fdcda96e1ec2ad
reviewed_at: 2026-12-08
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

- `skills-from-canon` adopted (method `94d567e`): through the pilot
  (`dad7430`), with `kb` and `method` joining in `a9b913a`; the `cycle`
  wrapper carries the canon's `metadata`, and the `eval` profile names
  the examples of provenance.
- `nostradamus-corner-canon` adopted (method `8265f42`): the corner
  already had the canonical name, `i2/nostradamus-corner.md`, indexed in
  `i2/interpretations.md`, and the shape of the node.
- `method-version-in-profile` adopted (method `87af162`): `sdr` is in
  `main` mode and leaves it implicit, as the prescription allows; there
  is no `o3/skills/method.md`, so no override of the update or marker
  steps to drop, and `CLAUDE.md` has no rule on pulling the checkout.
- `composition-in-profile` adopted (method `87af162`): the `cycle`
  wrapper copies `composes: eval exec commit` unchanged, and no local
  skill is called in the round.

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
  `skills-pilot-sdr`); `kb` and `method` joined them after the pilot, so
  `/kb` and `/method` no longer mean reading the canon by hand. Profiles
  exist for `eval`, `exec` and `kb`, which declares the audit commands.
  There is no `autonomy.md` and no `o3/commit_gate.toml`: every outcome
  beyond the ordinary is a proposal ratified in session, and audit and
  view check run by hand.

## Verdict

Aligned with the canon at the marker (`main` at `87af162`), with the
adaptations above. The view's accent is assigned by `nixos`, the
coordinator on deck; `ACCENT` in `o3/view/project.py` is its fallback copy.

## Limits

- Host configurations outside the repositories have not been verified.
