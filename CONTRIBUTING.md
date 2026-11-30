# Contributing

Thank you for your help. This file tells how to send a change.

## Before you start

1. Read `docs/spec/00-README.md`. It gives the plan and the decisions.
2. Find the milestone of your change. Each milestone has a tracking issue with the label `milestone`.
3. For a large change, open an issue first.

## A pull request

1. Make a branch from `main`.
2. Keep one subject in one pull request.
3. Give the pull request one `area/*` label, one `type/*` label and the milestone.
4. Run `python3 scripts/style.py`. It must print nothing.
5. Run `taocp check -content .` when you change `blueprint/`, `papers/` or `errata/`.
6. Add a line to the Unreleased section of `CHANGELOG.md` for each change that a reader can see.

## The book text

Do not copy text from *The Art of Computer Programming* into this repository, an issue or a pull request. This includes the text of the exercises and of the answers. Cite the volume, the section, the exercise number and the page, and write in your own words. The `no-book-text` job checks each pull request.

## The writing rules

The text follows ASD-STE100 technical English.

1. Write short sentences. Use one idea in one sentence.
2. Use the active voice.
3. Do not use an em dash or an en dash. Use a comma, a colon or a new sentence.
4. Do not break a line in the middle of a sentence. Write each paragraph on one line.
5. Do not add a page break.
6. Write math in `$...$`.

## Errata

A possible error in the book is an `erratum-candidate`. Do not send it to Knuth and do not describe it in public. Follow `errata/README.md`.
