# taocp

The Art of Computer Programming in Lean 4, in public.

*The Art of Computer Programming* (TAOCP) by Donald E. Knuth has five volumes in print, Volumes 1 to 4B, with about 5,360 exercises. This project states every definition, theorem, algorithm, program and exercise of these volumes in Lean 4, proves the items that have a known answer, and gives each research problem an honest open status. Then it explains all of it to students in a handbook series in its own words.

The site is https://taocp.tamnd.com.

## The repositories

| Repository | Content |
|---|---|
| taocp (this repository) | the map of the book, the status records, the errata ledger, the lab specs, the trust records, the spec and the pages of the site |
| [taocp-lean](https://github.com/tamnd/taocp-lean) | the Lean package `TAOCP`: the notation, the library, the algorithm model, the MIX and MMIX machines, the problems, the solutions and the fidelity checks |
| [taocp-agent](https://github.com/tamnd/taocp-agent) | `taocp`, the toolchain: it indexes the book and the Lean build, computes the status, runs the leak guard, and builds and checks the site |
| [taocp-handbook](https://github.com/tamnd/taocp-handbook) | *The TAOCP Handbook*: the prerequisite, companion and solutions volumes, as HTML, PDF and EPUB |

The text of the book is not in any public repository. The project holds references, its own summaries, Lean code and its own explanations. A leak guard in CI checks each change against salted hashes of the book text (spec 08.6 and 14.6). You need your own copy of TAOCP to read along.

## Status

The project started on 2026-11-30. No exercise is proved here yet. The site shows the status of each node. A tool computes each status from the Lean build and the records. No status is written by hand.

Models write much of the code and the text. Lean and people check it. The site says which checks each result has passed.

The work goes in milestones. Each milestone has a tracking issue with the label `milestone`. The plan is in `docs/spec/15-milestones.md`.

| Milestone | Target | Goal | Release |
|---|---|---|---|
| S0 | 2026-12-31 | the repositories, the map of every exercise, the leak guard, the first vocabulary, the site | v0.1.0 |
| S1 | 2027-02-28 | the vocabulary and the first statements of Section 1.2 | v0.2.0 |
| S2 | 2027-04-30 | Section 1.2 stated, the MIX machine, the first cost measurement | v0.3.0 |
| S3 | 2027-07-31 | the pilots: Section 1.2 and Section 7.1.3 complete, the pilot report | v0.4.0 |
| S4 | 2027-10-31 | Volume 1 stated | v0.5.0 |
| S5 | 2027-12-31 | Volume 1 complete | v1.0.0 |
| S6 | 2028-06-30 | Volumes 2 and 3 | v1.1.0 |
| S7 | 2028-12-31 | Volume 4A | v1.2.0 |
| S8 | 2029-06-30 | Volume 4B | v1.3.0 |
| S9 | 2029-12-31 | the whole edition, and Volume 4C as Knuth writes it | v2.0.0 |

The dates are targets. A patch release marks a set of merged pull requests inside a milestone. A minor or major release closes a milestone. The four repositories release the same version at the same time.

## Errata

The project will find some errors in the book. Knuth stopped reading new error reports on 2026-11-25, until he posts updated errata. The project sends him nothing while this lasts. The rules are in `errata/README.md` and spec 14.4.

## Layout

| Path | Content |
|---|---|
| `docs/spec/` | the spec: the research of 2026, the goal, the book as an object to formalize, the routes, the statements, the corpus, the architecture, trust and the milestones |
| `blueprint/nodes/` | the map: one YAML file for each item of the book, with its reference, its rating, its uses and its Lean names |
| `blueprint/routes.yaml` | the routes R1 to R10 of spec 04, with their weights |
| `blueprint/milestones.yaml` | the milestones S0 to S9, with their dates and releases |
| `records/` | the records that tools write: the Lean build, the status, the fidelity checks and the trust report |
| `errata/` | the errata ledger and the rules |
| `lab/` | the specs and the runs of the computation lab (spec 13) |
| `site/` | the pages of the site |
| `docs/letters/` | the drafts of the letters of the open questions |
| `scripts/` | the style check and the release script |

## Licence

The prose is under CC BY-SA 4.0 and the data under Apache-2.0. The texts of both licences are in `LICENSES/`. *The Art of Computer Programming* is copyright Pearson Education. This project is not affiliated with Knuth, Stanford or Pearson.
