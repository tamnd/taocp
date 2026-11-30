# 02. The goal

## 2.1 The goal in one sentence

Put every definition, theorem, algorithm, program and exercise of *The Art of Computer Programming* into Lean 4 with a faithful statement. Prove each theorem and each algorithm correct, with its cost. Solve each exercise that has an answer, and state each open problem as an open problem. Then teach all of it in a handbook series that a student can read with no other teacher.

## 2.2 Why now

1. **The mathematics is in Mathlib.** TAOCP rests on discrete mathematics: sums, recurrences, binomial coefficients, Stirling and harmonic numbers, generating functions, elementary number theory, finite fields, permutations, partitions, graphs and Boolean functions. Mathlib at the pin has most of this vocabulary (05.1). The parts it lacks, such as Euler-Maclaurin summation with explicit remainders, the saddle point method and Mellin transforms, are small enough for one project to write.
2. **The algorithm side has tools now.** Lean 4 is a programming language. The 2025 and 2026 releases added `grind`, `bv_decide` with LRAT certificates, the monadic verification framework `Std.Do` with `mvcgen`, and the CSLib library for computer science (01.4). A Knuth algorithm can be a Lean program, its correctness a Lean theorem, and its step count a Lean function.
3. **AI provers can do the volume.** In 2026 AI systems wrote Lean libraries of a million lines and more (AxiomMath/MMP is about 2.05 million lines, spec 2161mmp 01.12). TAOCP has about 5,360 exercises in Volumes 1 to 4B (07.2). No group of people could formalize them all. A fleet of model roles under a strict kernel check can, if the statements are right. So the project puts its human effort into the statements.
4. **The existing work is informal.** `tamnd/taocp-solver` has written about 3,860 informal solutions with model judges (01.6). 2,229 of them are marked unverified, and the ones marked verified are checked only by models. A Lean proof turns a plausible answer into a certain one, and it finds the errors.
5. **Knuth keeps the book alive, and he has asked for checks.** Knuth still writes Volume 4 and fixes errata. His news page asks readers to confirm about 35 specific exercises of Volume 4B and Fascicle 7 (07.6). A formal check of the answers is a direct service to the book. He has also stopped reading new error reports until he posts updated errata (moratorium of 2026-11-25), because of the volume of AI-assisted reports. So the project sends errors in checked batches, only when he asks for them (14.4).
6. **The sibling projects give the tools.** Specs 2161 (singularity), 2161l (langlands) and 2161mmp (mmp) built the map, the ledger, the trust rows, the agent roles, the handbook builder and the site. This project copies them and changes the subject.

## 2.3 Levels of success

The levels are independent. A level can be reached before a lower one is complete. The site reports each level separately (12.2).

| Level | Name | What it means | Measured by |
|---|---|---|---|
| G1 | Map and state the book | every exercise, numbered theorem, algorithm, program and numbered equation that claims something has a node in the map with a kind (06.3); every node of a formal kind has a Lean statement that passes the fidelity battery F1 to F5 (06.6); every node of kind `informal` has a reason that a person accepted | nodes with status `faithful` or better, per volume; the target is 100% of the formal nodes |
| G2 | The pilots | Target T (04.12): Section 1.2, Mathematical Preliminaries, is complete: each of its 387 exercises and each of its theorems is `proved`, `refuted`, `open` or `informal`; the MIX machine of Section 1.3 runs and has a program logic; one MIX program of each of Chapters 1 and 2 is proved correct with its exact running time; Section 7.1.3 is complete | the pilot report of S3 (15) |
| G3 | The known theory | every theorem and every algorithm of Volumes 1 to 4B is `proved`, with the cost theorem that the text gives; the prerequisite volumes and the companion volumes of the handbook are released | `proved` nodes per volume; handbook releases |
| G4 | All the exercises with an answer | every exercise of kinds K1 to K8 (06.3) of Volumes 1 to 4B is `proved` or `refuted`; every error found in Knuth's answers is sent to Knuth and listed (14.4); the Solutions volumes of the handbook are released | `proved` exercise nodes per volume and per rating band; the errata list |
| G5 | Research problems | at least one exercise rated 46 to 50, or one problem that the answers call open, is solved in Lean, and the solution is accepted by Knuth or by an expert | a letter or a paper, and the Lean proof |
| G6 | The living book | the project keeps pace with the book: each new fascicle or pre-fascicle of Volume 4C and later (07.4) is mapped within three months of its release and enters G1 to G4 | the lag between a release and its G1 status |

G1 to G4 are engineering with a known end. They are large, but each step is a known kind of step. G5 is a research bet, and its weight is low (04.10). G6 is maintenance with no end, because Knuth has not finished the book.

## 2.4 The meaning of "all"

The request was to formalize all theorems and definitions and to solve all exercises in Lean. The spec reads it as five commitments.

1. **A node for every item.** Every exercise of Volumes 1, 2, 3, 4A and 4B has a node: about 5,360 exercises (07.2). Every numbered algorithm, program, theorem, lemma, corollary and claimed equation has a node: about 200 to 250 algorithms, 100 MIX programs and 300 theorems by a first count (07.2). The indexer gives the exact numbers at S0. The pre-fascicles of Volume 4C enter as they are released (G6).
2. **A statement for every formal item.** Each node has one of the kinds of 06.3. An exercise of kinds K1 to K8 gets a Lean statement. An exercise of kind K9 (research) gets a Lean statement of the open problem as a `def ... : Prop`. An exercise of kind `informal` gets a written reason. Examples are "What is your favourite algorithm?", a question of history or a question about the running time on the reader's own computer. Two people accept each `informal` reason, so the class cannot grow by convenience (06.3).
3. **A proof for every item with a known answer.** "Solve" means a Lean proof of the statement with the answer in it. A proof that uses a large computation is allowed under the rules of 06.7, and the site shows the computation (status `proved-native` when it uses the compiler, 08.3).
4. **Honest status for every item with no known answer.** In Volumes 1 to 4B, 14 to 17 exercises are rated 50 and 210 are rated 41 to 49, by the first two parses of the private files (07.2). The S0 indexer reads each of them again from the PDF. Some are research problems that are still open, and some have been solved since the edition. The project states them, records their state in the literature (01.5), and works on some of them as research bets (04.10). It never claims a solution that the kernel did not check and an expert did not read.
5. **The learner.** Every node that the map has, the handbook explains, with the prerequisites that it needs (11). The handbook gives a full human solution of each exercise that has an answer, in words, and links it to the Lean proof.

"All" also means "all of the edition that the project pins". The pins are the latest printings of Volumes 1 to 3, 4A and 4B with the errata of 07.3 applied. Knuth changes the text with each printing. The project records the printing and the errata date of each node, so that a later printing is a new run of the indexer, not a silent change (07.3).

## 2.5 Non-goals

1. **No copy of the book.** No public repository of the project holds the text of TAOCP, its exercises or its answers. The book text stays in the private repository `tamnd/taocp-book` (08.1). The public work is the Lean code, the map with short summaries in the project's own words, and the handbook in the project's own words, with the section and exercise numbers as references (14.6).
2. **Not a replacement for the book.** The handbook is a companion. It assumes the reader has TAOCP, and it says so on its first page.
3. **Not a general algorithms library.** The project writes what TAOCP needs. It sends general parts upstream to Mathlib and CSLib (09.5). It does not try to be a verified standard library.
4. **No efficient extracted code.** The Lean programs are for proofs. The project does not promise fast executables, except where a computation inside a proof needs speed (06.7, 13).
5. **Not a MIX or MMIX toolchain.** The project formalizes the machines to state and prove the programs of the book. It uses MMIXware and the existing MIX simulators as test oracles (13.1). It does not compete with them.
6. **No race with the informal solver.** `taocp-solver` stays a tool for drafts. A model judge is never a status (14.1).
7. **No promise on G5.** The research weights of 04.10 are bets, and the milestones of 15 do not depend on them.

## 2.6 What would show the plan is wrong

| Signal | What it would mean | Response |
|---|---|---|
| The median cost of an exercise of rating 20 to 30 is above 40 dollars at S2 | the roles are too weak, or the statements are too hard to use | measure by kind; move budget to the vocabulary; lower the target of G4 to the M and HM exercises first |
| More than 15% of the exercises are classed `informal` | the classification is too loose, or the vocabulary of 06.2 is too narrow | a second review of the class by two other people; widen the vocabulary (for example with a model of "the reader's computer" as a parameter) |
| The fidelity battery fails on more than 10% of the merged statements at the S3 review | the stater role writes wrong statements that still build | stop new statements for one milestone; add checks to F2 and F3; require a person for each statement of kinds K3 and K6 |
| The HM exercises take ten times the median cost | Mathlib asymptotics is not ready for Knuth's style of estimates | build the asymptotic toolkit of 04.5 first (O-notation with explicit constants, Euler-Maclaurin, the saddle point method); delay the HM exercises to a later milestone |
| A MIX program proof takes more than 2,000 lines | the machine model or the program logic is wrong for the job | change the logic (04.3); prove more programs from the step-level algorithm by a refinement theorem |
| Knuth or the publisher objects to the public work | the copyright plan of 14.6 is not enough | stop publication of the affected parts; ask for terms; keep the Lean work, which has no text of the book |
| No human reviewer signs a handbook volume within six months of its draft | the review model of 11.8 does not work | publish the drafts with a banner; find paid reviewers; slow the writer role |
