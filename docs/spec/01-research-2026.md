# 01. The state of the field, November 2026

This document gives the sourced facts that the spec rests on. It was checked on 2026-11-30. The detail and the links are in the two research reports (research/00-index.md):
- report A, `research/sources/A-formalization-landscape.md`: prior formal work, Lean tools, AI efforts, benchmarks, copyright;
- report B, `research/sources/B-corpus-and-curriculum.md`: the volumes and fascicles, the exercise counts, the ratings, the companions, the courses, the errata, the research problems, the handbook models.

Tags:
- [P]: a primary source was seen in the check (Knuth's pages, the repository, the arXiv abstract or paper, the publisher).
- [S]: a secondary source (a search summary, a news item, a citation in another paper, Wikipedia).
- [U]: unverified, from memory or from one search snippet. Check it before any use.

A [P] tag says what a source says. It does not say that the mathematics is correct. Several 2026 items are weeks old and have no referee.

## 1.1 Summary

1. **No one has formalized TAOCP as a book, in any prover** (A §0, §1.4) [S]. The prior work is a set of single algorithms in Isabelle, Coq, Why3 and ACL2, and no exercise corpus exists. There is no Lean benchmark of TAOCP or of *Concrete Mathematics* exercises (A §4.1).
2. **Knuth works with AI and Lean in public.** His note "Claude's Cycles" (2026) solved a problem meant for a later volume with Claude Opus 4.6, and Kim Morrison proved it in Lean within days. His Christmas lecture on 2026-12-03 is "Claude and The Art of Computer Programming" (1.7).
3. **Knuth has stopped reading error reports for now.** Reports sent after 2026-11-25 are not read until he posts updated errata. The list of books for which errata are welcome is empty (1.7) [P]. This shapes the errata rules of 14.4.
4. **The Lean tools for algorithms are new and strong.** `grind`, `bv_decide` with a verified LRAT checker, `Std.Do` with `mvcgen`, CSLib with `TimeM`, and Iris-Lean all arrived in 2025 and 2026 (1.4).
5. **No prover has a semantics of MIX or MMIX.** The only Lean MMIX code is an executor with no proofs (1.2, 1.4). The project writes both machines (06.5).
6. **The templates for scale exist.** The Anthropic FLT formalization, cslib-frontier (about 2.1 million lines, humans own statements, AI writes proofs) and DeepMind formal-conjectures show how to run a large AI formalization with a small trusted surface (1.5).
7. **Formalization finds errors in textbooks.** A Lean project on Rudin's exercises found 11 false statements among 286 (A §4.2) [S]. A typo in a formal statement weakened an Erdős problem that an AI system then "solved" (A §3) [S]. The statements need the human effort.
8. **The research problems of TAOCP move.** Since the printings, several problems rated 46 to 50 have been solved, some with computers, and one with an AI model in 2026 (1.5, 07.6).

## 1.2 Prior formal work on TAOCP material in other provers

None of this work is organized around the book. Each item is a candidate source of ideas for one node. Isabelle and Coq proofs cannot be imported. They can be read and their structure followed, with credit (05.3).

| Area | Prover | Work | Tag |
|---|---|---|---|
| KMP string matching (Vol 3 errata, 4C future) | Isabelle | Hellauer and Lammich 2017, refined to imperative code; Paulson 2023 | [P] |
| Optimal binary search trees (6.2.2, Knuth 1971) | Isabelle | Nipkow and Somogyi 2018, `Optimal_BST` | [P] |
| Combinatorial generation (7.2.1) | Isabelle | Hofmeier and Karayel 2022, Combinatorial Enumeration Algorithms: sequences, permutations, subsets, compositions, partitions, trees | [P] |
| Asymptotics (1.2.11, Vol 3 analyses) | Isabelle | Eberl: `Landau_Symbols`, `Euler_MacLaurin` (2017), `Akra_Bazzi`, the `real_asymp` procedure | [P] |
| Sorting and selection | Isabelle | median of medians, quicksort comparison counts, the comparison lower bound, heapsort, mergesort | [P] |
| Randomized algorithms (3.4.2, 6.4) | Isabelle | Fisher-Yates shuffle, universal hashing, tabulation hashing, random BSTs | [P] |
| Data structures (2.2 to 2.5, 6.2) | Isabelle | union-find, AVL, B-trees, skew and binomial heaps, splay trees, Huffman, *Functional Algorithms, Verified!* | [P] |
| Knuth-Bendix order | Isabelle | Sternagel and Thiemann 2020 | [P] |
| Program 1.3.2P (primes in MIX) | Coq | Théry, via Bertrand's postulate (TPHOLs 2003) | [P] |
| Sorting networks and the 0-1 principle (5.3.4) | Coq | Théry 2022 (arXiv 2203.01579), with Knuth's odd-even networks | [P] |
| Algorithm 1.3.3I, Program P, tortoise and hare | Why3 | the TAOCP gallery of Toccata | [P] |
| MIX programs as written | Why | Filliâtre, "Formal verification of MIX programs" (`demixify`): the only verification of TAOCP machine code found | [P] |
| Dancing links (7.2.2.1) | ACL2 | Hardin 2023 (EPTCS 393), a Rust implementation | [P] |
| Schorr-Waite marking (2.3.5) | Isabelle and others | Mehta and Nipkow 2003, and many later proofs; a standard challenge of pointer program verification | [U] |
| Robinson-Schensted-Knuth and the hook length formula (5.1.4) | Coq | Hivert's Coq-Combi library (Littlewood-Richardson rule, hook length formula) | [U] |
| Optimal sorting networks $s(11)$, $s(12)$ (5.3.4) | Isabelle | Harder 2020: a SAT certificate checked by an Isabelle-verified checker | [S] |

**Not found** (A §1.2, searched by title and topic): Dancing Links in Isabelle, Lamé's theorem on Euclid's worst case, the spectral test, and any formal semantics of MIX or MMIX. An absence found by search is [U].

## 1.3 Mathlib at the pin

The pin is Lean v4.36.0 with Mathlib v4.36.0 (`fc4f59e577`) (09.3). The sibling projects are on v4.35.0. The details of what the project uses are in 05.1. The state in short (A §1.6) [P]:
- **Enumerative combinatorics:** `Mathlib/Combinatorics/Enumerative/` has Bell, Catalan, compositions, double counting, Dyck words, inclusion-exclusion, partitions with generating functions, pentagonal numbers, Schröder numbers and Stirling numbers (`Nat.stirlingFirst`, `Nat.stirlingSecond`).
- **Generating functions:** `Mathlib/RingTheory/PowerSeries/` has formal power series with substitution, inverse, derivative, `exp`, `log` and the well-known series.
- **Special numbers:** harmonic numbers with bounds and the Euler-Mascheroni constant, Bernoulli numbers and polynomials, Fibonacci numbers, Stirling's formula for $n!$.
- **Asymptotics:** `IsBigO`, `IsLittleO`, `IsTheta`, `IsEquivalent`, superpolynomial decay.
- **Probability:** `PMF`, the standard distributions, independence, martingales, the strong law, a central limit theorem.
- **Number theory:** elementary number theory, quadratic reciprocity, finite fields, the Dirichlet theorem on primes in progressions.
- **Size:** the Mathlib statistics page gives about 142,000 definitions and 297,000 theorems [P].

**The prime number theorem.** Math Inc's Gauss agent wrote a Lean proof of the strong prime number theorem in 2025, about 25,000 lines (A §3) [S]. The Kontorovich and Tao project `PrimeNumberTheoremAnd` works toward Mathlib [U]. Whether a usable form of the PNT is in Mathlib at the pin is not checked (1.12). The book needs only the density of primes and a few estimates (04.5).

**Gaps** (A §1.6) [S, by absence]:
- no Euler-Maclaurin summation (an outside repository exists, of unknown maturity [U]);
- no analytic combinatorics: no singularity analysis, saddle point method or Mellin transform, in any prover;
- no Lagrange inversion in a form for tree counts [U];
- no machine models of the TAOCP kind.

These gaps are the asymptotic toolkit of route R4 (04.5).

## 1.4 CSLib and the Lean tools for algorithms

**Lean.** The latest release is v4.36.0 (2026-11-16) [S]. The project starts at v4.36.0 (Q-14).

| Tool | Since | What it gives the project | Tag |
|---|---|---|---|
| `Std.Do` and `mvcgen` | v4.22 (preview); `mvcgen'` v4.31 (June 2026), reported 100 times faster on some cases | Hoare-style verification conditions for `Id.run do` programs with `for` and `while` loops; the second form of an algorithm (06.2) | [P] |
| `grind` | v4.22.0 (2025-08-14) | congruence closure, E-matching, linear integer arithmetic, Gröbner bases; the default closer of index and sum goals | [P] |
| `bv_decide` | in core | bit-blasting to CaDiCaL with a verified LRAT checker in Lean; the tool for 7.1.3 and for MMIX arithmetic | [P] |
| Iris-Lean | 2026 | separation logic; the core is complete; for the pointer programs of Chapter 2 | [S] |
| Loom and Velvet | CAV 2026 | a Dafny-like verifier in Lean | [S] |
| Plausible | | random testing of a statement before a proof (F2, 06.6) | [P] |
| LeanHammer, Duper, lean-auto | | premise selection and external provers | [P] |
| Verso | | Lean-native books with checked examples (Q-13) | [P] |
| LeanArchitect | ITP 2026 | blueprints from `@[blueprint]` attributes | [S] |

**CSLib** (A §2.4) [P]:
- A Lean library for computer science, "a Mathlib for CS", Apache-2.0, launched in July 2025.
- Scope: λ-calculus, Turing machines, automata, transition systems and bisimulation, Hoare and separation logic, elementary sorting, and the Boole verification language.
- Cost: the `TimeM` monad with `tick`. Merge sort is proved within $n\lceil\log_2 n\rceil$ comparisons. The ticks are placed by hand, and the framework does not prove lower bounds (arXiv 2602.04846).
- Governance: human review is mandatory, and AI review is advisory.
- **cslib-frontier** (from March 2026): about 2.1 million lines, 78,663 theorems, query models for comparison counts, and a registry that links 164 theorems to 130 papers. The rule is that humans own the statements and AI writes the proofs [S, as reported, not recounted].

**Lean work that touches TAOCP** (A §1.4):
- `exaspec/leanexe` (Apache-2.0, May 2026): a verified compiler from a Lean subset. Its library has about 78 files whose comments cite TAOCP: Shellsort, insertion sort, radix sort, union-find, AVL, heapsort, topological sort, next permutation, linear congruential generators, Miller-Rabin [P]. It is the closest thing to a Lean TAOCP algorithm library. It is organized around the compiler.
- `facebookresearch/atlas-lean`: sorting networks (bubble, odd-even, bitonic) on CSLib [P].
- `alok/knuth-mmix` (MIT): an MMIX assembler and executor on `BitVec`, with no proofs [P].
- Lean core proves `List.mergeSort` stable, sorted and a permutation [P].
- Sail RISC-V in Lean (Nethermind) shows the pattern for a machine: a state structure, a step function, `BitVec` arithmetic and `bv_decide` [P].

**Cost models.** TAOCP gives exact counts, such as a MIX time of the form $11A+4B+\cdots$ units. No Lean library states such counts for a machine. CSLib's `TimeM` counts what the author ticks. Query models count oracle calls and give lower bounds. The project needs both, plus a machine with a clock (06.4, 06.5).

## 1.5 AI provers, large formalizations, and the research problems

**Large AI formalizations** (A §3):

| Effort | Scale | What the project copies | Tag |
|---|---|---|---|
| Anthropic, Fermat's Last Theorem (2026-09-04) | 60,475 modules; `nanoda` replayed 1,052,234 declarations | a pinned toolchain; a comparator against `Challenge.lean`; `#print axioms` under `#guard_msgs`; a list of banned constructs | [P] |
| Kim Morrison, `KnuthClaudeLean` (2026-03) | about 1,600 lines | the same trust model at the scale of one TAOCP problem: `Challenge.lean` and the comparator in a sandbox, `nanoda` optional | [P] |
| cslib-frontier | about 2.1M lines | humans own statements | [S] |
| Math Inc Gauss | strong PNT, about 25k lines in 3 weeks; sphere packing about 200k lines | a blueprint drives the agent | [S] |
| DeepMind formal-conjectures | 5,107 statements, 1,909 open; 258 tagged textbook | `answer(sorry)` for "find the value" problems; categories as attributes; frozen benchmark versions, fixes in the next version | [P] |
| Sequencelib | about 25,000 OEIS sequences in Lean | bridges for TAOCP sequences (Q-21) | [S] |
| Equational Theories Project | 22 million implications | one dashboard over a huge generated space | [P] |

**AI provers** (A §3) [S]:
- PutnamBench (672 problems): Aleph Prover 668, at an average of about 68 dollars per problem and up to 1,400 dollars. Seed-Prover 1.5: 581. AxiomProver: 12 of 12 Putnam 2025 problems.
- Open-weight provers (Goedel-Prover-V2, DeepSeek-Prover-V2) reach 82% to 88% on miniF2F. They are candidates for easy exercises at low cost (10.6).
- The cost figures set the ceiling of 10.6 for hard exercises.

**Research problems of TAOCP, as of 2026-11-30** (B §4). The full list is the job of the indexer (07.6). The ones with public status:

| Problem | Where | State | Tag |
|---|---|---|---|
| Middle levels conjecture, and Knuth's symmetric form | 7.2.1.3, rated 49 | solved: Mütze 2014; short proof 2018; symmetric form Merino, Mička and Mütze 2020 | [S] |
| Sigma-tau Gray code for odd $n$ | 7.2.1.2, rated 48 | solved: Sawada and Williams, SODA 2018 and TALG 2020 | [S] |
| Minimum comparison sorting $S(n)$ | 5.3.1 | $S(16)=46$, $S(17)=50$, $S(18)=54$ (Stober and Weiß 2023), against Knuth's conjecture $S(16)=45$; $S(23)$ to $S(25)$ open | [S] |
| Optimal size of sorting networks | 5.3.4 | $s(11)=35$, $s(12)=39$ (Harder 2020, Isabelle-checked certificate); $s(13)$ open | [S] |
| Optimal depth of sorting networks | 5.3.4 | known to $n=17$ by SAT (2014, 2015) | [S] |
| Dedekind number $D(9)$ | 7.1.1 [U location] | computed in 2023 by two groups; $D(10)$ open | [S] |
| Langford pairs | 7 (opening) | $L(27)$, $L(28)$ computed in 2015 | [S] |
| Minimum Boolean chains of 6 variables | 7.1.2 | open | [S] |
| Scholz-Brauer conjecture | 4.6.3 | open; verified for $n<5{,}784{,}689$ | [S] |
| Claude's cycles | Pre-fascicle 8a, 7.2.2.4 | solved in 2026: odd $m$ by Claude Opus 4.6 and Knuth, Lean by Morrison; even $m$ by others with GPT models | [P] |
| $SB(3,n)$ has no Hamiltonian cycle for even $n$ | 7.2.2.4-224, rated 46, draft of 2026-04-10 | claimed solved, arXiv 2605.09489 (May 2026); not yet in Knuth's text | [P] for the claim |
| Van der Waerden $W(3,k)$ | 7.2.2.2 | exact to $k=21$; a "Lean-checked" claim for $k=21$ | [U] |

What this means: the status of a problem rated 46 to 50 changes from month to month. A research node keeps `status_checked_on` and its literature (07.6). Several of these are finite computations with certificates that Lean can check: SAT proofs through LRAT, counts through `decide` or compiled evaluation (route R8, 04.9).

## 1.6 Informal solutions

**`tamnd/taocp-solver`** (public, Go) is the owner's earlier work. It drafts answers with several model providers, selects among them and judges them with models. Its output is in the public `tamnd/brain`, under `content/en/practice/maths/taocp/`:
- about 3,858 solution pages;
- about 1,628 marked "verified", which means that model judges agreed, not that a person or a proof checked them;
- about 2,229 marked unverified.

The project uses these pages as drafts for the `drafter` role and as hints for the `prover` (04.11, 10.3). It never shows the "verified" mark as a status (14.1). The pages quote the exercise statements word for word, which is a copyright question for the owner (14.6, Q-02).

**Other informal work** (A §1.5, B §3.2) [S]: QuantamHD (Chapter 1, LaTeX), mnaoumov (1.1 to 1.2.8), LACSRG (aims at all exercises rated below 40), Schinkenkoenig (Volumes 1 to 4B, Markdown and Odin; cites only exercise numbers), the "little book of" TAOCP solutions (CC BY-NC-SA). None is machine-checked. Their licences differ, and the project reads them only as a person reads a reference.

**The book's own answers.** Knuth gives answers to almost all exercises. They "will often be quite short", and sometimes give more than was asked (Volume 1, Notes on the Exercises) [P]. Volume 4B and Fascicle 7 add answers to puzzles inside the answers. The answers are copyrighted text (1.9).

## 1.7 Knuth and AI in 2026

From Knuth's pages (B §0, A §1.1) [P]:
- **"Claude's Cycles"** (2026-02-28, revised 2026-03-02 and 2026-04-14). The problem is to split the arcs of the digraph on $\mathbb{Z}_m^3$ with steps $e_0,e_1,e_2$ into three Hamiltonian cycles. Claude Opus 4.6, coached by Filip Stappers, found a construction for odd $m$ after 31 guided explorations. Knuth wrote the proof. Even $m \ge 8$ followed from GPT models and other people. $m=2$ is impossible (1982).
- **The Christmas lecture** of 2026-12-03, the 30th, is "Claude and The Art of Computer Programming". Its content is not known at the date of this spec. The owner should watch it before S0 ends, because it may say how Knuth wants AI work on his exercises reported (1.12).
- **The confirm list.** Knuth asks readers to confirm that specific exercises and answers are fully correct: MPR-28, -29, -50, -59 (four functions theorem), -61 (FKG inequality), -99, -103, -104, -121, -122, -127, -130, -131; 7.2.2-79; 7.2.2.1-29, -30; 7.2.2.2-6, -57, -165, -212, -306 to -308, -318, -322, -335, -339, -347, -356 (clique local lemma), -363, -442 to -444, -518; 7.2.2.3-483, -484. Reports go to taocp@cs.stanford.edu. These are the targets of experiment E10 (13.4).
- **The moratorium** of 2026-11-25. Error reports submitted after that date are not read until updated errata are posted. After it ends, reports must be checked by a person and sent in plain ASCII. The list of books for which errata are welcome is empty.
- **Mail.** A "Help, I'm drowning!" notice about the volume of mail. Knuth asks people not to involve him in AI follow-ups unless he asks (claude-cycles.pdf).
- **Other AI items on his news page:** progress on a Dijkstra problem with SMT, Mathlib and LLMs; a bug in one of his programs found with Claude; GPT-5.4 improvements to a note.

What this means for the project:
1. Knuth welcomes checked results, but his time is the scarce resource. The errata rules of 14.4 send nothing during the moratorium and one batch per volume after it.
2. The confirm list is a direct request from the author. It is the one place where the project can serve him early, by his own instructions.
3. A Lean proof is the kind of check that Knuth has already accepted (Morrison's proof of Claude's cycles).

## 1.8 Benchmarks and textbook companions

- **No TAOCP benchmark exists in any prover** (A §4.1). The nearest are CombiBench (100 combinatorics problems, 42 from Brualdi's textbook, 45% "find the value"), formal-conjectures' textbook category (258), Lean-GAP (430 of 1,966 Dummit and Foote exercises) and Compfiles. A TAOCP set is new for three reasons: it needs program semantics, it has Knuth's graded ratings, and many answers are closed forms that suit `answer(sorry)`. The project's benchmark is in 13.7.
- **miniF2F has misformalizations** (miniF2F-v2, arXiv 2511.03108) [S]. A benchmark is only as good as its statements, and a fixed release stays fixed (13.7).
- **Companion projects** (A §4.2, B §5.1):
  - Tao's *Analysis I* companion: one Lean file per section, exercises as `sorry`, no official solutions, own definitions first and then bridges to Mathlib [P].
  - Axler's *Linear Algebra Done Right* companion: exercises as `sorry` [S].
  - *Mathematics in Lean*: one source with markup gives the text, the exercise files and the solution files [P].
  These set the split of `Problems/` and `Solutions/` (09.1) and the learner kit (11.6).

## 1.9 Copyright and licences

(A §5) This is research, not legal advice.
- **US law.** 17 U.S.C. §102(b) excludes ideas, procedures, methods and discoveries from copyright. The Copyright Office says that mathematical formulas and algorithms are not protected, and their textual expression is (Circular 31; Compendium §313.3(A)) [P].
- **The books.** "Copyright © Pearson Education, Inc. All rights reserved", with permission needed for reproduction [P]. The copy of Volume 1 in the private repository says "Copyright © 1997 by Addison-Wesley" [P]. No statement by Knuth or Pearson about exercises or answers in derived works was found. The project treats this as no permission (14.6).
- **MMIXware and the Stanford GraphBase.** The licence lets anyone copy the files, but forbids distributing changed versions except as change files or under new names (SPDX `MMIXware`). Debian calls it non-free [P]. A Lean MMIX translated from `mmix-sim.w` could be a changed version. So the Lean MMIX is written from the published specification, and MMIXware runs unchanged as an oracle (13.1).
- **Knuth's CWEB programs** (DLX, SAT, BDD and others): many carry the same boilerplate. Each file is checked before use (13.1) [S].
- **Lean.** Mathlib, CSLib, formal-conjectures and Verso are Apache-2.0. Code that goes upstream must be Apache-2.0, so the Lean code of the project is Apache-2.0 (14.6).

## 1.10 Books, courses and handbook models

(B §2, §3.1, §5) [P] unless marked.
- **Knuth's companions:** *Concrete Mathematics* (Graham, Knuth, Patashnik, 2nd ed. 1994), the mathematics of Volume 1 at length, with answers to all exercises except research problems; *Mathematics for the Analysis of Algorithms* (Greene and Knuth, 3rd ed. 1990), half notes and half exam problems with solutions; *Selected Papers*; the Stanford GraphBase; the *MMIX Supplement* (Ruckert 2015).
- **Analytic companions:** Sedgewick and Flajolet, *An Introduction to the Analysis of Algorithms*; Flajolet and Sedgewick, *Analytic Combinatorics*, with a free booksite and Coursera courses.
- **Courses:** MIT 6.1200J (mathematics for computer science), the Coursera courses on the analysis of algorithms and analytic combinatorics, Stanford's history of *Concrete Mathematics* [S]. No current course uses Volume 4 as its main text (B §3.1).
- **Knuth's lectures:** the Christmas lectures from 2015 (commafree codes, Hamiltonian paths, dancing links, dancing cells, knight's tours, and others; none in 2020 and 2021) and the Computer Musings are free primary sources for the handbook's Notes and history.
- **Handbook models:** Knuth's own ratings and answer section; GKP's exercise classes (warmups, basics, homework, exam, bonus, research) and margin graffiti; Pólya and Szegő's chains of problems; Spivak's separate answer book; Tao's Lean companion; *Mathematics in Lean*. The handbook takes from each (11.2, 11.4).

## 1.11 What this means for the project

1. **The statements are the product.** The tools can prove most of what is stated. The risk is a wrong statement (14.1). So the human time goes to the vocabulary, the fidelity battery and the F6 signatures (06.6).
2. **The machines are new work.** No MIX or MMIX semantics exists. The project writes both, MIX first (Q-08), from the books and the MMIX fascicle, never from MMIXware (06.5, 14.6).
3. **Copy the trust model of FLT and KnuthClaudeLean.** Pinned statements, a comparator, two more kernels, an axiom check (09.6, 14.1).
4. **Copy the statement design of formal-conjectures.** `answer` for "find the value", frozen benchmark versions (06.3, 13.7).
5. **Respect the author's process.** No errata during the moratorium; the confirm list first and by Knuth's instructions; one letter per volume (14.4).
6. **The asymptotic toolkit is the gap.** Euler-Maclaurin, singularity analysis and the saddle point method exist in no prover in a usable form (04.5). This is the largest risk of the plan (15.1).
7. **The research problems are a moving list.** Several have been solved by computer and by AI since the printings. The research route checks the literature before it starts work (04.10).

## 1.12 Items to recheck

| Item | Why | When |
|---|---|---|
| The content of the Christmas lecture of 2026-12-03 | it may state Knuth's wishes about AI work on TAOCP | S0 |
| Knuth's news page and moratorium page | the confirm list and the errata state change | monthly, by the `linker` role (10.3) |
| Whether the PNT or a usable prime density bound is in Mathlib at the pin | 04.5 | S1 |
| An Euler-Maclaurin library in Lean | the outside repository of A §1.6 | S1 |
| Schorr-Waite and RSK proofs (1.2) | both [U] | before the R2 and R6 work on them |
| The printing of each PDF in the private repository | the pins of 07.3 | S0 |
| The CWEB licence of each Knuth program used in the lab | 13.1 | before the first use |
| The "Lean-checked" claim for $W(3,21)$ and the Ford-Johnson claim at $n=26$ | 07.6 | before they enter R9 |
| The counts of cslib-frontier | as reported, not recounted | before Q-06 |
