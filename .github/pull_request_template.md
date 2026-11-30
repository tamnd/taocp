## What this changes

Write one or two sentences.

## Milestone

Refers to #

## Checks

- [ ] `python3 scripts/style.py` prints nothing.
- [ ] `taocp check -content .` passes, when the change touches `blueprint/`, `papers/` or `errata/`.
- [ ] The change has no text of the book. The `no-book-text` job passes.
- [ ] A change to `errata/` makes nothing public before the rules of spec 14.4 allow it.
- [ ] `CHANGELOG.md` has a line for each change that a reader can see.
- [ ] The pull request has one `area/*` label and one `type/*` label.
