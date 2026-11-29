# Setup Decision Records

The repository is written in English. Records live in `decisions/`, and the
README explains their shape, the status values and the provenance markers
(**measured**, **declared**, **derived**).

## Keep the sheets in sync

The two sheets summarize what the records decide:

- `sheets/customizations.md`: every non-default setting, grouped by program,
  with its kind (manual or declared), the per-section counts and the totals.
- `sheets/shortcuts-legend.md`: every shortcut, marked (D) or (M).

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
cd sheets && md2pdf --compatto shortcuts-legend.md
gh release create YYYY-MM-DD shortcuts-legend.pdf --title "YYYY-MM-DD" --notes "<what changed in the legend>"
rm shortcuts-legend.pdf
```

The tag is the date (add `.2`, `.3` for more releases on the same day).
Check that the PDF is still one A4 page before publishing.
