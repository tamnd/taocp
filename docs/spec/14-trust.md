# 14. Trust

The project will produce a large amount of Lean code, most of it written by models. It will also say that some answers in a famous book are wrong. Both claims must survive a hostile referee. That referee asks three questions:
- whether the proofs are right;
- whether the statements say what the book says;
- whether the project respects the book: its author, its text and its errata process.

This document is the trust report that the site shows at `/trust/`, in the form of the sibling projects: a list of questions, how each one is checked, and the current answer. The answer of each row is **yes**, **no**, **open** (a person must decide), **not run** or **n/a**.

## 14.1 The questions

| Row | Question | Check | Where |
|---|---|---|---|
| Q0 | Is the source the one that the site describes? | the site build records the commits of `tamnd/taocp-lean` and `tamnd/taocp` and the printing pins of 07.3; `taocp site check` refuses a mismatch | CI |
| Q1 | Does it build? | `lake build` of `TAOCP` at the pinned toolchain from a clean cache on a project machine | `trust` workflow (09.7) |
| Q2 | Which axioms does each solution use? | `#print axioms` and the constant walk of `taocp index`: `propext`, `Classical.choice`, `Quot.sound` for `proved`; plus `Lean.ofReduceBool`, `Lean.trustCompiler` or an auxiliary axiom of `native_decide` for `proved-native`, and only in files of `manifests/native.yaml` | `build` and `trust` workflows |
| Q3 | Do two more kernels accept it? | `lean4checker --fresh`, then the replay in lean4lean and nanoda by `lake comparator --paranoid`; native proofs cannot be replayed, so Q9 replaces Q3 for them | `trust` workflow, weekly |
| Q4 | Does each solution prove the pinned statement? | `lake comparator` against `Problems/` and `Open/` with the hash manifests (09.6) | `trust` workflow |
| Q5 | Does the statement say what the book says? | the fidelity battery F1 to F7 (06.6), with the F6 signatures | `records/fidelity.json` |
| Q6 | Which published results are still hypotheses? | the named hypotheses of each `proved-mod` node, each with its source | `records/status.json` |
| Q7 | Has a person read the solution? | the Solutions volume section at status `reviewed` (11.8) | handbook |
| Q8 | Has someone outside the project reproduced Q1 to Q4? | a link to an independent run | by hand |
| Q9 | For `proved-native`: has an independent program recomputed the result? | the lab record of the recount (13.5) and, for SAT, the `cake_lpr` check | `lab/runs/` |
| Q10 | Does the answer agree with Knuth's, and if not, what is the state? | F3: `agree`, or the erratum state of 14.4 | `records/fidelity.json`, `errata/` |

Q0 to Q4 are mechanical and run on every release. Q5 to Q10 need people. The site shows the rows for each node.

**Why two more kernels.** A model that searches for proofs searches every path that the checker accepts. The kernel soundness bug reports of July and August 2026 (spec 2161, 01) showed that such paths can exist [S]. A proof that three independent kernels accept, at a toolchain with the known fixes, does not depend on one of them. The Anthropic formalization of Fermat's Last Theorem used the same check at scale: nanoda replayed over a million declarations (research/sources/A, 3).

**What the rows do not show.** Q0 to Q4 show that a statement has a proof. They do not show that the statement is the exercise. That is Q5 and Q10. The precedents say that this is the weak point: a typo in a formal statement weakened an Erdős problem that an AI system then "solved", and a study of miniF2F found many misformalized problems (research/sources/A, 3 and 4.1). So the human effort of the project goes to the statements (06.6).

## 14.2 The pilot results and their credit lines

The trust report first covers the pilot results. More are added as the map grows.

| Result | Status expected | Credit line | Milestone |
|---|---|---|---|
| `TAOCP.Algorithm.CompMethod` and the `knuth_algorithm` elaborator, with Algorithm 1.1E proved correct | `defined`, `proved` | the project, after Knuth's definition in 1.1 | S1 |
| The MIX machine with its program logic and timing, tested against a simulator (E1) | `defined`, `proved` | the project, from the definition of MIX in 1.3.1 | S3 |
| Target T: Section 1.2 complete | per node | the project; the exercises and answers are Knuth's | S3 |
| Section 7.1.3 complete | per node | the project | S3 |
| The exercises that Knuth asked readers to confirm (13.4, E10) | `proved` or `refuted` | the project; sent to Knuth by his instructions (14.4) | S3 |
| Volume 1 complete (G4 for Volume 1) | per node | the project | S5 |

The credit line names who did what. The exercises, the answers and the algorithms are Knuth's, and every page says so. The project is credited only for the Lean statements, the proofs and the handbook text. A proof that follows a paper names the paper.

## 14.3 How hypotheses and computations are shown

- **`proved-mod`.** The site and the handbook print the named hypotheses under the result, each with its source. A result that depends on an unproved node of the map is also `proved-mod`, and the page names that node.
- **`proved-native`.** The site and the handbook print "proved with compiled evaluation", the computation and its time, and the Q9 row. The word "proved" never appears alone for such a node.
- **`refuted`.** The page shows the Lean proof of the negation, the smallest counterexample in plain words, and the erratum state.
- **No sums.** No page adds `proved`, `proved-native` and `proved-mod` into one number without saying so (12.2).

## 14.4 Errata and Knuth

Formalization finds errors in textbooks. The Rudin exercise project found 11 false statements among 286 (research/sources/A, 4.2). TAOCP is checked more carefully than most books, but the project will check about 5,360 answers, so it will find some errors. Knuth pays $2.56 for the first report of each error. He also gets far more mail than he can read. On 2026-11-25 he started a moratorium: error reports sent after that date will not be read until updated errata are posted (research/sources/A, 1.1). The project respects this.

**The rules.**
1. **Deduplicate first.** Each `erratum-candidate` is checked against Knuth's published errata files for that volume and printing (07.3). A known erratum is recorded as `erratum-known` with its errata reference, and the node uses the corrected statement.
2. **Prove it.** A candidate becomes `erratum-confirmed` only when Lean proves the negation of the printed claim (or the corrected answer and its difference from the printed one), and two people of the project have read the case.
3. **Batch, and wait.** Confirmed errata go into a batch file `errata/batches/<id>.md`. No batch is sent while the moratorium lasts. When Knuth posts that reports are welcome again for a volume, the owner sends one letter with the batch for that volume, in the format that Knuth asks for, by postal mail or to the address he gives. The project sends no more than one batch per volume per errata cycle.
4. **The exception that Knuth asked for.** Knuth has asked readers to confirm about 35 specific exercises, from MPR-28 to 7.2.2.3-484 (the full list is in 07.6; research/sources/A, 1.1 and B, 0). For these, the owner checks his news page for the current instructions and sends a confirmation or a report only in the form and at the time that the page asks for.
5. **Public listing.** The site lists an erratum only after it has been sent to Knuth and 90 days have passed, or after Knuth has posted it, whichever comes first. Until then, the node shows "an erratum candidate is being checked", with no details. If the moratorium lasts more than a year, the owner decides whether to publish the confirmed list with a note (Q-09).
6. **Neutral words.** An erratum page says what is printed, what Lean proves, and the smallest case. It never comments on the author.
7. **No reward chase.** The project does not ask for the reward checks. If Knuth sends them, they belong to the owner.

## 14.5 Disclosure of AI work

- Every merged pull request that a role wrote has the role, the model and the run id in its body and as a commit trailer.
- Every handbook section names its drafter and its reviewers.
- The README and the site say plainly that much of the code and text is written by models, that Lean and people check it, and which checks each result has passed.
- `ai_written` is recorded per file (09.2, rule 8).

## 14.6 The book text and copyright

TAOCP is © Pearson Education, all rights reserved. The project has no permission to copy it. Algorithms, mathematical facts and theorems are not protected by copyright in the US (17 U.S.C. §102(b); research/sources/A, 5). Knuth's wording of the text, the exercises and the answers is protected. This is research, not legal advice, and the owner may want a lawyer's opinion before the first public release (Q-03).

**The policy.**
1. **The text stays private.** The book text, the exercise text and the answer text are only in `tamnd/taocp-book` (private) and in the private stores of the agent. The public repositories have references, the project's own summaries, Lean code and the handbook in the project's own words.
2. **Summaries are short and own.** A map `summary` is at most two sentences, written by the `reader` role or a person, and accepted by a person. It says what the item is about, not how the book says it.
3. **Lean statements are new expression.** A Lean statement of an exercise expresses the mathematical content, which is not protected. Its docstring is a short paraphrase with the reference.
4. **The handbook follows the rule of own words** (11.3), with at most 20 short quotations per volume, each labelled.
5. **The leak guard** (08.6) checks every public file, every pull request and the built site.
6. **No MMIXware code in the Lean tree.** The MMIX semantics is written from the published specification (13.1).
7. **Model providers.** Book text goes only to model providers whose terms for API use say that inputs are not used for training, and only through the API, not a consumer app. `agent.yaml` lists the allowed providers. The run records keep hashes, not the text (10.5).
8. **The private repository.** `tamnd/taocp-book` holds a scan-derived copy of the book for the owner's private study and for the agent. It stays private. No collaborator is added to it without the owner's decision, and no CI job of a public repository can read it.
9. **Permission.** The owner may ask Knuth and Pearson for permission to quote exercise statements in the handbook and the benchmark (Q-04). Until permission is given, the policy above holds in full.

**The existing public quoting.** `tamnd/brain` has about 3,860 informal solutions under `content/en/practice/maths/taocp/`, and their files quote the exercise statements word for word. That repository is outside this project, but it is linked from the project's history, and the new public `tamnd/taocp` makes the name visible. The owner decides what to do before the new repository is public (Q-02). The options are to make those pages private, to replace each quoted statement with a reference and a summary, or to keep them and accept the risk.

**Licences.** Lean code Apache-2.0 (as Mathlib and CSLib, so parts can go upstream); prose of the map, the site and the handbook CC BY-SA 4.0; data Apache-2.0; tools MIT.

## 14.7 Registration

The project publishes `formalization.yaml` at the root of `tamnd/taocp`, with the schema of the Mathlib Initiative that the sibling projects use (`v0.4`). It lists TAOCP with the relationship `formalizes`, with the volumes, the printings and the endorsement state `none`. It lists Mathlib, CSLib and each ported source with `uses` or `ports`, with commit and licence.

## 14.8 Threats and answers

| Threat | Answer |
|---|---|
| A statement that is easy to prove because it is wrong: a fixed byte size, a truncated subtraction, a leaked answer, an average over the wrong distribution (06.9) | the fidelity battery F1 to F5; the tester role that does not see the Lean statement (10.3); the E-fidelity set of planted errors (10.9) |
| A wrong answer that agrees with a wrong statement | F2 by an independent brute force; F3 against Knuth's answer |
| An erratum claimed in error | rule 2 of 14.4: a Lean proof and two readers before any letter |
| A kernel bug used by a generated proof [S] | Q3; a pinned toolchain with the known fixes; the forbidden list of 09.2 |
| A compiled computation that is wrong | `native_decide` only in listed files; the Q9 recount; LRAT certificates checked in Lean and by `cake_lpr` |
| A hidden axiom in a dependency or a port | the constant walk of Q2 covers Mathlib, the ports and CSLib |
| A model copies the book into a public file | the leak guard in CI on every public repository (08.6); the summary review |
| A push of the book to the new public `tamnd/taocp` through an old remote | the rename procedure of 08.6: repoint every clone before the new repository exists |
| Book text sent to a provider that trains on it | the provider allow list of 14.6, rule 7 |
| Knuth is flooded by reports from the project | rule 3 of 14.4: one batch per volume per cycle, only after the moratorium ends |
| A statement changed in a large pull request | the hash manifests and the `statement-change` label (09.6) |
| A released benchmark that turns out to have wrong statements | versions are frozen; fixes go into the next version (13.7) |
| A later printing changes an exercise | the printing pin of each node (07.3); `taocp book diff` lists the nodes to restate |
