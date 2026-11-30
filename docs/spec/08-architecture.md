# 08. Architecture

The project has five repositories and one public site. Four repositories follow the shape of the sibling projects (singularity, langlands, mmp): a main repository with the map and the records, a Lean repository, an agent repository with the toolchain, and a handbook repository. The fifth, `tamnd/taocp-book`, is new in this family. It holds the book text, and it stays private.

## 8.1 The repositories

| Repository | Visibility | Holds | Language | Licence |
|---|---|---|---|---|
| `tamnd/taocp-book` | **private** | the current `tamnd/taocp` after the rename of 8.6: the PDF pipeline, the page Markdown, the section and exercise files with ratings, the answer pages (to be split per exercise, 07.1), the vi, zh and ja translations, the extraction and audit tools | Markdown, Python | none; private study copy of a copyrighted book |
| `tamnd/taocp` | public, new | the map (one node per item of the book, 8.3); the records; the errata list; the lab specs and runs; the site pages; this spec | Markdown, YAML, JSON | prose CC BY-SA 4.0; data Apache-2.0 |
| `tamnd/taocp-lean` | public, new | the Lean package `TAOCP`: notation, library, algorithm model, machines, problems, solutions, fidelity checks, certificates | Lean 4 | Apache-2.0, as Mathlib |
| `tamnd/taocp-agent` | public, new | `taocp`, the toolchain: index the book (on a machine with the private repository), index the Lean build, compute the status, run the roles, run the lab, build the site | Go | MIT |
| `tamnd/taocp-handbook` | public, new | The TAOCP Handbook: the prerequisite volumes, the companion volumes and the Solutions volumes, as HTML, PDF and EPUB; `thb`, the builder | Markdown, LaTeX, Python | prose CC BY-SA 4.0; builder MIT |

Two existing repositories stay as they are and join the project.
- **`tamnd/taocp-solver`** (public, Go). Its packages become a library of `taocp-agent`: the `drafter` role uses its candidate, select and judge pipeline (10.3). Its bridge and route registry are reused for model access. Its command is also called `taocp`, so its binary is renamed `taocp-solver` in its next release, and `taocp` belongs to `taocp-agent` (00, decision 9).
- **`tamnd/brain`** (public). It has 3,858 informal solutions under `content/en/practice/maths/taocp/`. The project reads them as drafts (04.11). It does not link to them as answers, and the site never shows their "verified" mark as a status (14.1). Their quoting of the book is a question for the owner (14.6, Q-02).

The site is the public one of 8.7. The public repositories never hold book text (14.6). The leak guard of 8.6 enforces this in CI.

## 8.2 The boxes

```
   tamnd/taocp-book (private)                 literature, OEIS, Mathlib, AFP, CSLib
   sections, exercises, answers                       │ ingest (papers, sources)
          │ taocp book index (local only:             ▼
          │ refs, ratings, uses, no text)  ┌──────── tamnd/taocp (public) ─────────────────┐
          └───────────────────────────────►│ blueprint/nodes/  (the map, one node per item) │
                                           │ records/ (status, fidelity, trust, levels)     │
   tamnd/taocp-solver ──drafts (private)──►│ errata/  lab/  papers/  site/  docs/spec/      │
   tamnd/brain (drafts)                    └──────▲───────────────┬────────────────▲─────────┘
                                                  │ index         │ site build     │ PRs
                                  tamnd/taocp-lean│               ▼                │
                                  TAOCP/Notation  │        public site (8.7)       │
                                  TAOCP/Library   │               ▲                │
                                  TAOCP/Algorithm │               │ releases       │
                                  TAOCP/MIX /MMIX │     tamnd/taocp-handbook ◄─ writer role + people
                                  TAOCP/Problems ─┘       (thb)                    │
                                  TAOCP/Solutions                                  │
                                  TAOCP/Fidelity       tamnd/taocp-agent (taocp: roles, lab, site)
```

## 8.3 The central object: the map

The *map* is a directed acyclic graph. Its nodes are the items of the book and the lemmas the project adds. Its edges are "uses". Every other part reads it.

A node is one YAML file in `blueprint/nodes/`. Its name is a stable tag: `TA` and 8 characters of base 32, as in the sibling projects. It also has a book reference, which is unique and readable.

```yaml
tag: TA7K2Q9XME
ref: "1.2.6-ex42"            # section, item, part; "1.2.6-eq21", "1.1-algE", "1.3.2-progM"
kind: exercise               # definition | theorem | algorithm | program | analysis | exercise | exercise-part | open | informal | example | certificate | lemma
exkind: K3                   # exercises only, 06.3; set only when enough people accept it
proposal:                    # the classifier's answer; never the kind of the node
  { exkind: K3, reason: "A closed form of a sum, with one answer to prove.", by: "classifier@1 claude-haiku-5-5", date: "2026-12-01" }
accepted: { exkind: K3, by: [<name>] }   # the people who accept the kind; two for informal
volume: 1
section: "1.2.6"
number: 42
rating: "M20"
recommended: true
printing: "V1 3rd ed., 2011 printing; errata of 2025-12-31"   # the source the reference was read from (07.3)
summary: |                   # the project's own words; at most two sentences; never the book's text
  A closed form for a weighted sum of binomial coefficients with alternating signs.
uses: [TA4N7Y1KTE, TA8XQ2V0CD]
lean:
  problem: TAOCP.S1_2_6.Ex42.statement
  answer: TAOCP.S1_2_6.Ex42.answer
  solution: TAOCP.S1_2_6.Ex42.solved
route: R1
handbook: { companion: "C1.2.6", solutions: "S1.1.2.6.42" }
external:
  - { source: oeis, id: A000984 }
  - { source: mathlib, decl: Nat.sum_range_choose }
flags: []                    # erratum-candidate | erratum-confirmed | statement-change | ai-written
status: computed             # never written by hand
```

`taocp index` computes the status from the Lean build record and the records of `records/`. Nobody writes it by hand.

| Status | Meaning |
|---|---|
| `unclassified` | the node exists, and its kind is not accepted yet |
| `informal` | the node has no formal content; two people accepted the reason (06.3) |
| `unstated` | the node is formal and has no Lean statement yet |
| `stated` | the statement builds |
| `faithful` | the statement passed F1 to F5 and F6 is signed (06.6) |
| `defined` | a definition that builds with no `sorry` and passed its fidelity checks |
| `proved` | the proof uses only `propext`, `Classical.choice` and `Quot.sound`, and every node it uses is `proved` or `defined` |
| `proved-native` | as `proved`, but the proof also uses `Lean.ofReduceBool`, `Lean.trustCompiler` or an auxiliary axiom of `native_decide` (06.7) |
| `proved-mod` | the proof is clean, and it takes a named hypothesis (a published result not yet formalized), or a node it uses is not proved |
| `refuted` | the negation of the statement is proved; for an exercise, this means that the claim in the book is false as stated (14.4) |
| `open` | a K9 problem; no proof is claimed |
| `claimed` | a result from a preprint that the project has not checked; never a hypothesis of another node |

`refuted` on an exercise is not a failure of the project. It is a finding, and it starts the errata flow (04.11, 14.4). The node then gets a corrected statement as a new node, which `uses` the refuted one.

The differences from a classical blueprint are those of the sibling projects:
- the nodes are data, not LaTeX;
- the status is computed;
- the map holds every exercise, also the informal and the open ones.

The new parts are the book reference and the `summary` rule.

## 8.4 The flows

1. **Index the book.** `taocp book index` runs only on a machine with `tamnd/taocp-book`. It reads the section and exercise files and writes or updates one node per item in `tamnd/taocp` with `ref`, `kind`, `rating`, `printing` and the `uses` edges it can find by pattern (3.8). It writes no text of the book. The `summary` is empty until the `reader` role writes one in its own words and a person accepts it.
2. **Classify.** `taocp classify propose` runs the `classifier` role on each exercise and part that has no kind, and writes its answer to the field `proposal`. A person accepts with `taocp classify accept`, which adds the name to the field `accepted`. The kind becomes `exkind` when one person accepts it, or two people for `informal` (06.3). `taocp check` refuses an `exkind` with too few names.
3. **State.** The `stater` role writes the problem file (06.8). The `tester` role writes the brute-force reference for F2, from the English, without seeing the Lean statement. The fidelity battery runs.
4. **Prove.** The `prover` role works on the solution file. For K5 and K6 the `programmer` role writes the algorithm or program first. For K8 the lab writes the certificate. `taocp index` computes the status.
5. **Check against the book.** F3 compares the `answer` with Knuth's answer. A disagreement starts the errata flow (04.11).
6. **Explain.** The `explainer` role writes docstrings and the L2 text of each node on the site. The `writer` role and people write the handbook (11).
7. **Publish.** `taocp site build` writes the site from the map, the records, the Lean index and the handbook releases.

Each step that changes Lean is a pull request to `tamnd/taocp-lean` with the matching change to `tamnd/taocp`, built by CI. Each step that reads the book runs on the owner's machine or on a private runner. The private text never goes into a prompt of a model that runs outside the agreement of 14.6.

## 8.5 Cross-cutting decisions

- **Lean is the source of truth for status.** No status, count or claim on the site or in the handbook is written by hand.
- **Pin everything.** Lean and Mathlib in `lean-toolchain` and `lake-manifest.json`; each ported source by commit; the book by printing and errata date (07.3); the MMIXware and MIX simulator versions in the lab specs.
- **The book text stays private.** The public repositories hold references, summaries in the project's words, Lean code and the handbook in the project's words (14.6).
- **One writing style.** ASD-STE100: short sentences, no "we", no em dash and no en dash in the content of the site and the handbook, math in `$...$`. The style script of the sibling projects is reused.
- **People decide.** The agent proposes pull requests, and a person merges. An `informal` class, a K9 statement and an errata letter need two people.
- **Budgets are explicit.** Every model call is in a ledger with its cost. No `agent.yaml`, no budget, no calls.

## 8.6 The rename and the leak guard

The request renames the existing `tamnd/taocp` to `tamnd/taocp-book` and creates a new public `tamnd/taocp`. On GitHub, a renamed repository redirects from the old name. **The redirect ends when a new repository takes the old name.** After that, any clone whose remote still says `tamnd/taocp` pushes to the new public repository. A push of the book text to a public repository would be a serious leak. So the order of the steps matters.

1. **Inventory.** List every clone and every reference to `tamnd/taocp`:
   - the local clone at `~/github/tamnd/taocp`;
   - other machines that ran the OCR jobs (`tools/server2_headed_ocr.py`) and the solver service (`taocp-solver/deploy/taocp-run.service`, `taocp-run.env`);
   - the `--source` paths and defaults in `taocp-solver` (`/Users/apple/github/tamnd/taocp`);
   - the site build of `taocp-solver` that serves `taocp.tamnd.com` from the book;
   - any GitHub Actions, deploy keys and webhooks of the repository.
2. **Rename.** After the owner confirms: `gh repo rename taocp-book -R tamnd/taocp`. Keep it private.
3. **Repoint.** In each clone: `git remote set-url origin git@github.com:tamnd/taocp-book.git`. Rename the local folder to `taocp-book`. Update the `taocp-solver` defaults and the service files. Run a script that finds any remaining remote or path with `tamnd/taocp` that is not `taocp-book`, `taocp-lean`, `taocp-agent`, `taocp-handbook` or `taocp-solver`.
4. **Wait one day.** Check the GitHub traffic of `taocp-book` for pushes or fetches through the old name.
5. **Create** the new public `tamnd/taocp` with its skeleton (00, the first four weeks).
6. **Leak guard.** The public repositories run a `no-book-text` check in CI:
   - the owner's machine computes salted hashes of all 10-word shingles of the book text and of the answers, and stores them as a GitHub Actions secret artifact of the project (the salt is a secret, so the hashes reveal nothing);
   - CI hashes every 10-word shingle of each changed text file in a pull request and fails on more than two matches in one file;
   - the same check runs in `taocp-handbook` and on the docstrings of `taocp-lean`.
   It does not stop a person who wants to leak. It stops an agent role that copies a sentence from its context, which is the likely failure.

## 8.7 The site name

`taocp.tamnd.com` today serves the private reader of `taocp-solver`, behind Cloudflare Access (`taocp-solver/deploy/worker.js`). The public project needs a site too. The plan (Q-01):
- the public project site takes `taocp.tamnd.com`;
- the private reader moves to `book.taocp.tamnd.com`, with the same Access policy;
- the move happens in S0, before the first public deploy, and the old paths of the reader redirect for 90 days to the new host, still behind Access.

If the owner prefers to keep the reader at `taocp.tamnd.com`, the public site uses `lean.taocp.tamnd.com`. All documents of this spec say "the site" for this reason.
