---
ciclo: dev
obiettivo: S
method_commit: dff7f2f217260baabb716af59c3bbdfa72ad2b89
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

The prescription `canone-pubblicato-nel-readme` is taken in (recepita) at
`925fb8b`: the README's «Method» section links the published canon and
declares the version read, `main` through the symlink, and the catalog
has moved from the README to `kb/kb.md`.

## Adaptations

- **The records are the nodes.** Every node in `kb/` is a numbered
  decision record. The number is derived from the file name, so it needs
  no facet; a node without a number would be a concept or a reference.
- **Lifecycle as maturity.** `status: proposed | accepted | superseded`
  stands in for `stato`, declared in `o3/kb_tools.toml` with the
  `Connections` footer label (`kb/node.md`, method `dff7f2f`). A record
  is refined in place; a new record supersedes it only when the choice
  itself changes.
- **Inline links in the body.** The records link each other in the prose,
  for readers on GitHub, and also list every link in the footer. The audit
  reports them as `LINK-INLINE-CORPO`: a declared deviation, sent to
  `method` as a signal to make it declarable in the profile.
- **The sheets are prescriptions.** `o3/customizations.md` and
  `o3/shortcuts-legend.md` are derived from the records and act on the
  machines and on the desk; the legend is released as a PDF.
- **The cycle by hand.** No method skills are installed: evaluation,
  plan, execution and commit are done in session with the custodian.
- **English structural words.** The plan's table is
  `Cycle · Obj. · Task · Dep.`; collection items keep the canon's
  `ciclo:` key until the canon is translated.

## Verdict

Aligned with the canon at the marker, with the adaptations above.
