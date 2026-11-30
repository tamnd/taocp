# Spec 2161-taocp: The Art of Computer Programming in Lean

All of *The Art of Computer Programming* in Lean 4: every definition, theorem, algorithm, program and exercise of Volumes 1 to 4B, with a faithful statement, a proof, and an honest status for each research problem. Then a handbook series that teaches all of it to a student, in the project's own words.

Written 2026-11-30. This is a research and design spec. It follows specs 2161 (singularity), 2161l (Langlands) and 2161mmp (minimal model program) in form and tools. The research behind it is in `research/sources/` (reports A and B, about 95 KB, index in `research/00-index.md`). The corpus counts come from the private exercise files (07.2).

**State on 2026-11-30.** The owner confirmed the rename and the site name. `tamnd/taocp` is now the private `tamnd/taocp-book`, the four public repositories exist, and the private reader moved to `book.taocp.tamnd.com`. The work follows the milestone issues of `tamnd/taocp`.

## The project in one paragraph

Five repositories:
- `tamnd/taocp-book` (private): the present `tamnd/taocp` after the rename. It holds the book text, the page Markdown, the exercise files and the answers;
- `tamnd/taocp` (public, new): the map of about 6,000 nodes, the records, the errata ledger, the lab specs, the trust records, the site sources and this spec;
- `tamnd/taocp-lean`: the Lean package `TAOCP`, with `Problems/` and `Solutions/` kept apart and the statements pinned by hash;
- `tamnd/taocp-agent`: `taocp`, the toolchain and the fourteen model roles;
- `tamnd/taocp-handbook`: *The TAOCP Handbook*. It has nine prerequisite volumes (P0 to P8, about 3,600 pages), nine companion volumes (C1 to C9, about 4,500 pages) and five Solutions volumes (X1 to X5, about 5,300 pages).

Together they work toward six levels (02.3):
- G1: map and state the whole book (5,372 exercises, the algorithms, programs, theorems and claimed equations), with each statement through the fidelity battery;
- G2: the pilots, Section 1.2 (387 exercises) and Section 7.1.3, complete, with the MIX machine and its program logic;
- G3: every theorem and algorithm proved with its cost;
- G4: every exercise with an answer proved or refuted, and the Solutions volumes released;
- G5: a research problem of the book solved, as a bet;
- G6: keep pace with Volume 4C as Knuth writes it.

Everything is published at the site (taocp.tamnd.com, Q-01).

**What "all" means.** The spec reads the request as five commitments (02.4):
1. a node for every item;
2. a Lean statement for every formal item;
3. a Lean proof for every item with a known answer;
4. an honest open status for the research problems;
5. a handbook explanation for every node.

About 127 exercises are rated 46 to 50. Some are still open, and no plan can promise them.

## What changed in 2026

1. **Knuth works with AI and Lean.** In February 2026 Claude Opus 4.6 found a construction for "Claude's cycles", a problem meant for a later volume. Knuth wrote the proof, and Kim Morrison proved it in Lean with a comparator-checked challenge file. Knuth's Christmas lecture on 2026-12-03 is "Claude and The Art of Computer Programming" (01.7).
2. **Knuth asks for checks, and has stopped reading new error reports.**
   - His news page asks readers to confirm about 35 specific exercises of Volume 4B and Fascicle 7 (07.6).
   - On 2026-11-25 he started a moratorium: reports sent after that date are not read until updated errata are posted.
   - The project sends nothing during the moratorium, and afterwards one checked batch per volume (14.4).
3. **The Lean tools for algorithms are ready** (01.4): `Std.Do` with `mvcgen`, `grind`, `bv_decide` with a verified LRAT checker, and CSLib with its cost monad. None of them has a machine like MIX or MMIX, so the project writes both (06.5).
4. **AI formalization works at scale with a small trusted surface** (01.5). The FLT formalization, cslib-frontier and formal-conjectures show the method: humans own the statements, models write the proofs, and the kernel and a comparator check them.
5. **Research problems of the book were solved by computers and by AI** (07.6). For example, $S(16)=46$ refutes a conjecture of Knuth's. 7.2.2.4-224 was claimed solved in May 2026.
6. **The owner already has 3,858 informal solutions** from `taocp-solver`, judged only by models (01.6). Lean turns them from plausible to certain, or finds the errors.

## The documents

| Doc | Title | Read it for |
|---|---|---|
| [01](01-research-2026.md) | The state of the field, November 2026 | prior formal work, Mathlib, Lean tools, AI efforts, research problems, Knuth in 2026, benchmarks, copyright |
| [02](02-the-goal.md) | The goal | the levels G1 to G6, the meaning of "all", non-goals, what would show the plan is wrong |
| [03](03-the-book.md) | The book, as an object to formalize | the objects of the book, the volumes, ratings and markers, cost models, references, the hard parts |
| [04](04-routes.md) | The routes | routes R1 to R10 with their first nodes; Target T |
| [05](05-the-base.md) | The base | Mathlib at the pin, Lean core, CSLib, sources to port, ideas from other provers, the porting rule, the gaps |
| [06](06-lean-statements.md) | The Lean statements and how to trust them | the vocabulary, the algorithm model, the kinds K1 to K9, MIX and MMIX, the fidelity battery F1 to F7, names, risks, worked examples |
| [07](07-corpus.md) | The corpus | the private files and their defects, the counts, printings and errata pins, the 4C watch list, numbering, research problems and the confirm list |
| [08](08-architecture.md) | Architecture | the repositories, the map, the flows, the rename and the leak guard, the site name |
| [09](09-taocp-lean.md) | `tamnd/taocp-lean` | layout, Lean rules, toolchain pin, performance, upstream, pinned statements, CI |
| [10](10-taocp-agent.md) | `tamnd/taocp-agent` | `taocp`, the roles, the queue, the run loop, models and cost, evaluation |
| [11](11-taocp-handbook.md) | The handbook | Volumes P0 to P8, C1 to C9, X1 to X5, the seven-part section, the rule of own words, `thb` |
| [12](12-site.md) | The site | doors, levels, pages, course plans, rules |
| [13](13-computation-lab.md) | The computation lab | oracles, specs, experiments E1 to E10, certificates, the benchmark |
| [14](14-trust.md) | Trust | rows Q0 to Q10, errata and Knuth, AI disclosure, copyright, threats |
| [15](15-milestones.md) | Milestones | S0 (2026-12-31) to S9 (2029-12-31), exit criteria, slips, budget |
| [16](16-open-questions.md) | Open questions | Q-01 to Q-22, and the questions for experts |
| [research/](research/00-index.md) | The research reports | A formalization landscape, B corpus and curriculum |

**Reading order.**
- The owner: this file, 16, 08.6, 14.4, 14.6, 15.
- Mathematicians and Lean users: 03, 06, 04, 07, 05.
- Engineers: 02, 08, 09, 10, 13, 14.
- Students and teachers: 11, 12, then 03.

## Decisions made in this spec

1. **The rename follows the six steps of 08.6, and only after the owner confirms.** The order is: inventory, rename to `taocp-book`, repoint every clone and service, wait a day, create the new public `tamnd/taocp`, turn on the leak guard. A new repository with the old name ends GitHub's redirect, so an old clone could push the book text to a public repository. This order cannot change (15.1). The fallback is a public repository with another name (Q-05).
2. **The book text stays private.** The public repositories have references, short summaries in the project's own words, Lean code and the handbook in the project's own words. A salted shingle check in CI enforces it (14.6, 08.6).
3. **Statements are the product.** The human effort goes to the vocabulary, the classification and the fidelity battery F1 to F7, with two signatures on each statement of the pilots. Models write most proofs, and the kernel, two more kernels and a comparator check them (06.6, 14.1).
4. **Knuth's step format is the faithful form of an algorithm.** `TAOCP.Algorithm.CompMethod` and the `knuth_algorithm` elaborator state each algorithm as Knuth writes it, with its step counts. A clean functional version is a second form with a refinement theorem (06.2).
5. **Both machines, MIX first.** MIX has the byte size as a parameter ($64 \le b \le 100$), so no proof depends on one byte size. MMIX is written on `BitVec 64` from the published specification, never from MMIXware, whose licence forbids changed copies. MMIXware runs unchanged as an oracle (06.5, 13.1, Q-08).
6. **The pin is Lean v4.36.0 with Mathlib v4.36.0 (`fc4f59e577`),** the latest release at the start. The sibling projects are on v4.35.0. The next bump follows the monthly `bump` workflow (09.3, Q-14).
7. **Two pilots before the volumes.** Target T is Section 1.2 (387 exercises). The second pilot is Section 7.1.3. The S2 cost measurement and the S3 pilot report set the plan for S4 to S9 (04.12, 15).
8. **Knuth's process comes first.** No error report goes to Knuth during his moratorium. The confirm list is answered only by his instructions. Afterwards he gets one batch per volume, each item proved in Lean and read by two people. Nothing is public until 90 days after it is sent, or until Knuth posts it (14.4).
9. **`taocp` is the command of `taocp-agent`.** The binary of `tamnd/taocp-solver`, now called `taocp`, is renamed `taocp-solver` in its next release, with a `taocp` alias that prints a notice for 90 days. `taocp-solver` becomes a library of the agent for the `drafter` role (08.1, 10.3, Q-07).
10. **Model judgements are never a status.** A "verified" mark of `taocp-solver` is a hint, not a result (14.1).
11. **The handbook is a companion, and its main product is the solutions.** It assumes the reader has TAOCP. It writes every solution in its own words, with hints, a check and a link to the Lean proof. The Solutions volumes come before the companion volumes when time is short (11, 15.1).
12. **Style.** Text follows ASD-STE100: short sentences, no "we", no em or en dashes.

## The first four weeks (milestone S0, 2026-12-31)

1. **Decide Q-01, Q-02, Q-03, Q-05 and Q-07.** These are the site name, the quoting in `tamnd/brain`, the legal opinion, the rename and the command name.
2. **Rename, in the order of 08.6.**
   - Make the inventory of clones, services and paths, and repoint them.
   - Move the private reader to `book.taocp.tamnd.com` (08.7).
   - Release `taocp-solver` with its new binary name.
3. **Create the four public repositories.** Copy the skeletons of the sibling projects, with the names of 08.1. Turn on the leak guard before the first push of content.
4. **Index the book.** Run `taocp book index` on the private files:
   - fix the defects of 7.1 (the Volume 2 volume field; MPR-$n$ and 7-$n$; the ratings that do not parse);
   - read every rating of 41 or more and the printing of each volume from the PDFs (07.3);
   - write the 5,372 exercise nodes and the items of Section 1.2.
5. **Start the vocabulary.** `TAOCP/Notation`, `TAOCP/Base/Check.lean` (05) and `TAOCP/Algorithm/CompMethod.lean` should build at the pin. State the first 20 exercises of Section 1.2 and run F1 to F4.
6. **Deploy the first site pages.** `/book/`, `/map/` and `/trust/`.
7. **Send letters.**
   - To Pearson, about quoting (Q-04).
   - To reviewers in three groups: CSLib and Lean users, teachers of TAOCP and *Concrete Mathematics*, and the analysis of algorithms community (Q-19).
   - Nothing goes to Knuth at S0 (14.4).
8. **Watch Knuth's Christmas lecture of 2026-12-03,** and record anything that bears on 14.4 (01.12).
