# Changelog

All changes that a reader can see are in this file. The format follows Keep a Changelog. The four repositories of the project release the same version at the same time.

## Unreleased

## v0.0.20 - 2026-12-10

### Changed

- `records/lean.json` is the record of the build of taocp-lean v0.0.20 at commit 67506de.

## v0.0.19 - 2026-12-09

### Changed

- `records/lean.json` is the record of the build of taocp-lean v0.0.19 at commit ead1b67.

## v0.0.18 - 2026-12-09

### Changed

- `records/lean.json` is the record of the build of taocp-lean v0.0.18 at commit ce9ed65.

## v0.0.17 - 2026-12-09

### Changed

- `records/lean.json` is the record of the build of taocp-lean v0.0.17 at commit 802d3fe.

## v0.0.16 - 2026-12-03

### Changed

- `records/lean.json` is the record of the build of taocp-lean v0.0.16 at commit b8be898.

## v0.0.15 - 2026-12-02

### Changed

- `records/lean.json` is the record of the build of taocp-lean v0.0.15 at commit 68a427b.

### Added

- `errata/ledger.yaml` lists 73 errata entries of Volumes 2 and 3 by node, 66 candidates and 7 already in Knuth's errata, with no details (spec 14.4, rule 5).
- The map has nodes for the text items of Volumes 2 and 3: 1,438 equations, 100 theorems, 82 algorithms and 28 programs, 1,648 in all. 344 exercises get uses edges to them. The map now has 7,503 nodes.

## v0.0.14 - 2026-12-02

### Changed

- `records/lean.json` is the record of the build of taocp-lean v0.0.14 at commit 3dcf026.

## v0.0.13 - 2026-12-02

### Changed

- `records/lean.json` is the record of the build of taocp-lean v0.0.13 at commit b3763ef.

## v0.0.12 - 2026-12-02

### Changed

- `records/lean.json` is the record of the build of taocp-lean v0.0.12 at commit 1e5ff43.

## v0.0.11 - 2026-12-01

### Changed

- `records/lean.json` is the record of the build of taocp-lean v0.0.11 at commit e02f9c5.

### Fixed

- The ratings and the recommended marks of 627 exercise nodes of Volumes 2, 3, 4A and 4B agree with the printed volumes (361 ratings, 272 marks added and 12 removed); the 35 ratings that were not read are now read, and `site/book.md` is recounted with `scripts/bookstats.py`.

## v0.0.10 - 2026-12-01

### Changed

- `records/lean.json` is the record of the build of taocp-lean v0.0.10 at commit 6f084d5.

### Fixed

- The book page counts the 97 exercises added to the map for Volumes 2, 3 and 4A (5,534 in all).
- The book page counts the exercises from the map (5,437, with 939 in Volume 1) in place of the old count of 5,359; `scripts/bookstats.py` recomputes the volume and rating tables.
- The map has 97 new exercise nodes of Volumes 2, 3 and 4A (Sections 3.2.1.2, 4.2.3, 4.5.1, 4.5.3, 4.6.1, 4.6.2, 4.6.3, 5.2.1, 5.3.2, 5.4.1, 5.4.3, 5.4.4, 5.4.5, 5.4.6, 5.5, 7.1.2 and 7.2.1.7).
- The deploy workflow takes the newest handbook release that has a PDF asset, so the downloads on `/handbook/` do not disappear while the release workflow still attaches the files.

## v0.0.9 - 2026-12-01

### Changed

- `records/lean.json` is the record of the build of taocp-lean v0.0.9 at commit 2a469e2.

## v0.0.8 - 2026-12-01

### Changed

- `records/lean.json` is the record of the build of taocp-lean v0.0.8 at commit 904588e.

- The map has 65 new exercise nodes of Volume 1 (Sections 1.2.3, 1.2.4, 1.2.10, 1.3.2, 2.2.3, 2.3.4.1, 2.3.4.2 and 2.3.4.4), and 197 existing nodes gain the `recommended` flag.
- The site is rebuilt every two hours and on a `handbook-push` dispatch, so new handbook chapters and solutions show within two hours; the exercise pages show the kind that each Lean problem file states; `/learn/` points to the study page of each section.

## v0.0.7 - 2026-12-01

### Changed

- `records/lean.json` is the record of the build of taocp-lean v0.0.7 at commit 8190be3.

## v0.0.6 - 2026-12-01

### Changed

- `records/lean.json` is the record of the build of taocp-lean v0.0.6 at commit 4585dfa.

## v0.0.5 - 2026-12-01

### Changed

- `records/lean.json` is the record of the build of taocp-lean v0.0.5 at commit 35f82b6.

### Fixed

- `scripts/release.sh` builds taocp-lean on the release tag. Before, a merge to main during a release could cancel the pending build of the release commit, and the script stopped.

## v0.0.4 - 2026-12-01

### Changed

- `records/lean.json` is the record of the build of taocp-lean v0.0.4 at commit 19092e8.

## v0.0.3 - 2026-12-01

### Changed

- `records/lean.json` is the record of the build of taocp-lean v0.0.3 at commit 083366c.

## v0.0.2 - 2026-12-01

### Changed

- `records/lean.json` is the record of the build of taocp-lean v0.0.2 at commit 6a92ed9.

### Added

- The spec records the decisions of Q-02 and Q-03, the counts with Section 1.2.11.1 (5,372 exercises, 874 in Volume 1, 387 in Section 1.2), and the auxiliary axiom of `native_decide` in Lean v4.36.0.
- Spec 07.5: the reference form `<section>-<short kind>-<name>` for the items that the book does not number, such as `1.1-def-algorithm` and `1.2.1-thm-induction`, and the form `Law <section><letter>` for a law.
- `blueprint/unnumbered.yaml`, the list of the 17 items of Sections 1.1 and 1.2 that the book does not number, and their nodes: 10 definitions, 3 theorems, 2 analyses and 2 examples. The nodes of Laws 1.2.4A to 1.2.4D, and the uses edges of the exercises of Section 1.2.4 to them.
- `records/fidelity.json`, from `taocp fidelity run` on the first 20 stated exercises of Section 1.2: F1, F2 and F4 of each one, with no failed check. The trust page shows them.
- Spec 08.3 and 08.4: the node fields `proposal` and `accepted`, and the flow of `taocp classify propose` and `taocp classify accept`.
- The first run of experiment E3 (spec 13.4), in `lab/runs/e3-2026-11-30/`, with its spec `lab/specs/e3-s1-2-f2.yaml` and the brute-force references `lab/tester/s1_2.py`. It checks the small cases of the 20 stated exercises of Section 1.2: 27 checks agree and none disagrees. It catches the 6 planted wrong values of E-fidelity, also the 2 that the battery misses. A worker session wrote the references, not the `tester` role, so the run is not yet the two-sided check of spec 10.3.

### Changed

- `records/lean.json` is the build of taocp-lean at 783d668, with the 20 stated exercises of Section 1.2 and their fidelity checks.

## v0.0.1 - 2026-11-30

### Changed

- `records/lean.json` is the record of the build of taocp-lean v0.0.1 at commit 68ab364.
- The research notes in `docs/spec/research/sources/` link to the publisher tables of contents and paraphrase the quotes, so the leak guard passes on all files.
- Spec 11.3: the companion volumes of the handbook explain every definition, theorem, algorithm, program and cost analysis of the book, each with a worked example, a full proof and its Lean declaration. `thb check` checks that each node of these kinds has a `Node:` line. The parts of a section are `###` headings, as in the sibling handbooks.

### Added

- The nodes of the text items of Section 1.1: Algorithm 1.1E and the equations 1.1-(1) to 1.1-(3). Five exercises of Section 1.1 have new uses edges to them.
- The first nodes of the map in `blueprint/nodes/`, made by `taocp book index`: one node for each of the 5,372 exercises of Volumes 1 to 4B, and one node for each numbered equation, algorithm and theorem of Section 1.2. The 13 exercises and the equations (18) to (21) of Section 1.2.11.1 are new in this change. A node holds no text of the book.
- `formalization.yaml` for the registration of spec 14.7. It lists the five units of TAOCP with the relationship `formalizes` and the endorsement state `none`, and Mathlib and CSLib.
- The drafts of the letters of S0 in `docs/letters/`: the letter to Pearson about quotations (Q-04) and the letter to reviewers (Q-19).
- The spec of the project in `docs/spec/`, with the research reports. In this public copy, report B section 1.8 gives the rating system in the project's words.
- The milestones S0 to S9 in `blueprint/milestones.yaml` and the routes R1 to R10 in `blueprint/routes.yaml`.
- The errata rules in `errata/README.md`.
- The pages of the site in `site/` and the Worker configuration for taocp.tamnd.com.
- The style check, the workflow lint and the scorecard.
- The release script `scripts/release.sh`. It releases the four repositories at the same version, and refers each release PR to the first open milestone.
