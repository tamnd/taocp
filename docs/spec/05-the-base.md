# 05. The base: what the project starts from

This document lists what exists in Lean on 2026-11-30 and what the project takes from it. The sources are report A (§1.4, §1.6, §2) and the sibling specs.

**How the names are checked.** A name in this document is [P] if report A saw it in the source, and [U] if it comes from memory. At S0 the file `TAOCP/Base/Check.lean` runs `#check` on every Mathlib and core name that this spec and 06.1 cite. A name that fails is replaced or added to the gap list of 5.7 before any statement uses it.

The base has five parts:
1. **Mathlib at the pin**: the only dependency of the main library `TAOCP` at the start (5.1).
2. **Lean core and Std**: the program logic, the automation, the bit vectors and the LRAT checker (5.2).
3. **CSLib**: a candidate dependency, decided at S1 (5.3, Q-06).
4. **Small Lean sources to port**: KnuthClaudeLean, leanexe, atlas-lean, formal-conjectures, Sequencelib and others (5.4).
5. **Ideas from other provers**: Isabelle, Coq, Why3 and ACL2 proofs to follow, never to copy (5.5).

## 5.1 Mathlib at the pin

The pin is Lean v4.36.0 with Mathlib tag v4.36.0 (`fc4f59e577`). The sibling projects singularity-lean, langlands-lean and mmp-lean are on v4.35.0 (`56a005855e`). A name that the table cites from v4.35.0 is checked again at v4.36.0 by `TAOCP/Base/Check.lean` (09.3, Q-14).

**What TAOCP uses, and Mathlib has:**

| Book | Topic | Mathlib (directory or name) | Use | Tag |
|---|---|---|---|---|
| 1.2.1 | induction, well-founded recursion | `Nat.rec`, `WellFounded`, `Nat.strong_induction_on` | proofs of every chapter | [P] |
| 1.2.2 | logarithms, powers, real numbers | `Real.log`, `Real.logb`, `Real.rpow`, `Nat.log`, `Nat.clog` | $\lg n$, $\lceil\lg n\rceil$ | [U] names |
| 1.2.3 | sums and products | `Finset.sum`, `Finset.prod`, `Finset.sum_range_succ`, `Finset.sum_comm`, the `BigOperators` notation | Knuth's $\sum$ notation with conditions (06.1) | [P] |
| 1.2.4 | floor, ceiling, mod, gcd | `Int.floor`, `Int.ceil`, `Int.fract`, `Int.emod`, `Nat.gcd`, `Int.gcd`, `ZMod` | $\lfloor x\rfloor$; Knuth's $x \bmod y$ for real $x,y$ is defined anew (06.1) | [P] |
| 1.2.4 | primes, totient | `Nat.Prime`, `Nat.totient`, `Nat.ModEq`, Fermat and Euler theorems | the number theory of 1.2.4 and 4.5 | [P] |
| 1.2.5 | factorials | `Nat.factorial`, `Nat.descFactorial`, `Nat.ascFactorial`, `Real.Gamma` | $n!$, $x^{\underline{k}}$, $x^{\overline{k}}$, $\Gamma(x)$ | [P] |
| 1.2.5 | Stirling's formula | `Analysis/SpecialFunctions/Stirling.lean` | $n! \sim \sqrt{2\pi n}(n/e)^n$; the full series is R4 work | [P] |
| 1.2.6 | binomial coefficients | `Nat.choose`, `Ring.choose` for binomial rings, Vandermonde (`Nat.add_choose_eq`) | $\binom{r}{k}$ for integer $k$ and real $r$: `Ring.choose` covers $\mathbb{Q}$-algebras if the instance exists at the pin, else a new definition (06.1) | [U] instance |
| 1.2.6 | Stirling numbers | `Nat.stirlingFirst`, `Nat.stirlingSecond`, `pow_eq_sum_stirlingSecond_mul_descFactorial` | ${n \brack k}$, ${n \brace k}$; Knuth's first kind is unsigned (06.1) | [P] |
| 1.2.7 | harmonic numbers | `NumberTheory/Harmonic/` with bounds, `Real.eulerMascheroniConstant` | $H_n$, $H_n = \ln n + \gamma + O(1/n)$ | [P] |
| 1.2.8 | Fibonacci numbers | `Nat.fib`, `Real.goldenRatio`, Binet's formula | $F_n$, $\phi$ | [P] |
| 1.2.9 | generating functions | `RingTheory/PowerSeries/`: substitution, inverse, derivative, `exp`, `log`, the well-known series, the Catalan series | the formal side of 1.2.9 and 2.3.4.4 | [P] |
| 1.2.10 | probability on finite spaces | `PMF`, `ProbabilityTheory` (expectation, variance, independence), `Finset.expect` | means and variances of algorithm counts (06.4) | [P] |
| 1.2.11 | asymptotics | `Asymptotics.IsBigO`, `IsLittleO`, `IsTheta`, `IsEquivalent`, `Filter.atTop` | $O$, $o$, $\Theta$, $\sim$; Knuth's $O$ inside equations needs a convention (06.1) | [P] |
| 1.2.11 | Bernoulli numbers | `bernoulli`, `bernoulli'`, `Polynomial.bernoulli` | Euler-Maclaurin, when it exists (5.7) | [P] |
| 1.3.3, 5.1 | permutations | `Equiv.Perm`, `Equiv.Perm.cycleType`, `Equiv.Perm.sign`, `Fintype.card_perm` | cycles, inversions, involutions | [P] |
| 2.3 | trees | `Tree` (binary trees), `Catalan` with the tree count | the binary tree of 2.3, the natural correspondence | [P] |
| 2.3.4 | graphs | `SimpleGraph`, `Walk`, `SimpleGraph.IsTree`, Kirchhoff's matrix tree theorem [U] | oriented trees, the matrix tree theorem | [U] for the last |
| 3.2, 4.3 | modular arithmetic | `ZMod n`, `ZMod.pow_totient`, `orderOf` | linear congruential generators, the period theorems | [P] |
| 4.5.4 | primality | `Nat.Prime`, `Nat.primeCounting`, Lucas-Lehmer (`LucasLehmer`) | factoring and testing | [P] |
| 4.6 | polynomials | `Polynomial`, `Polynomial.divByMonic`, `EuclideanDomain.gcd`, `GaloisField`, `Polynomial.Irreducible` | polynomial arithmetic, factoring over finite fields | [P] |
| 5.1.2, 7.2.1.4 | partitions | `Nat.Partition`, the partition generating function, Glaisher, Young diagrams | multisets, partitions, the hook formula setting | [P] |
| 7.1 | bits | `Nat.testBit`, `Nat.xor` (`^^^`), `Nat.land`, `Nat.shiftLeft`, `BitVec` | Boolean basics, bitwise tricks | [P] |
| 7.1.1 | Boolean functions | `Bool`, `Finset.univ : Finset (Fin n → Bool)`, `Fintype.card` | truth tables, counts | [P] |
| 7.2.2 | graph search | `SimpleGraph.Walk.IsHamiltonian`, `SimpleGraph.Coloring` | Hamiltonian cycles, colorings | [U] names |

**What the totals mean.** Mathlib gives the vocabulary of most of Chapter 1 and of the number theory, algebra and combinatorics of Volumes 2 to 4B. It does not give the machines, the algorithms in Knuth's form, the cost models or the analytic tools of the HM exercises (5.7).

## 5.2 Lean core and Std

All of these come with the toolchain. They need no dependency.

| Tool | What the project uses it for | Where |
|---|---|---|
| `Std.Do` and `mvcgen` (and `mvcgen'` from v4.31) | the second form of an algorithm: an `Id.run do` program with loops and invariants, verified by generated conditions; the refinement theorem to the step form (06.2) | R2, R3 |
| `grind` | sums with index shifts, inequalities on indices, finite case analysis; the default closer the `prover` tries first (10.3) | all routes |
| `omega` | linear arithmetic over `Nat` and `Int`, the bulk of index goals | all routes |
| `decide` and `native_decide` | small finite facts in the kernel; larger ones by compiled evaluation, only in files listed in `manifests/native.yaml` (06.7) | R8 |
| `bv_decide` with the LRAT checker | bit-level facts of 7.1.3 and of MMIX arithmetic; the LRAT checker also checks outside SAT proofs (04.9) | R3, R7, R8 |
| `BitVec`, `UInt64` | MMIX registers and memory (06.5) | R3 |
| `List.mergeSort` with `sorted_mergeSort` and `mergeSort_perm` | a reference sort for the specifications of Chapter 5 | R6 |
| `Array`, `HashMap`, `ByteArray` | executable versions for the differential tests of the lab (13.3) | R2, lab |
| `lean4checker`, `comparator` | the trust rows Q3 and Q4 (14.1) | CI |

## 5.3 CSLib

CSLib (`leanprover/cslib`, Apache-2.0) is the Lean library for computer science (01.4). What it offers the project:
- `TimeM`, a cost monad with `tick`, and merge sort with its comparison bound;
- automata, Turing machines, transition systems;
- Hoare and separation logic for small languages;
- the sorting library and, in cslib-frontier, query models for comparison counts.

**The question (Q-06).** The project needs exact counts that match Knuth's: step frequencies, MIX units, comparisons, mems. `TimeM` counts the ticks that the author places. That fits the step frequencies if the `knuth_algorithm` elaborator places one tick per step (06.2). It does not give a machine clock. The S1 pilot writes Algorithm 1.1E, insertion sort (5.2.1S) and Program 1.3.2M in both forms, with CSLib and without, and compares the statements. Q-06 is decided by that comparison.

**Either way:**
- the step-format elaborator is offered to CSLib (09.5);
- the project follows CSLib names where the two overlap, so that a later move is a rename;
- cslib-frontier is read for its query models and its rule that humans own statements (10.3), and its proofs are ported by the rule of 5.6 if they fit.

## 5.4 Small Lean sources to port

| Source | Licence | What it has | Use in the project | Tag |
|---|---|---|---|---|
| `kim-em/KnuthClaudeLean` | Apache-2.0 | Claude's cycles for odd $m$, about 1,600 lines; `Challenge.lean` and the comparator setup | the model of the trust setup (09.6); a port into the 4C watch list if Knuth puts the problem in a released fascicle (07.4) | [P] |
| `exaspec/leanexe` | Apache-2.0 | about 78 files that cite TAOCP: Shellsort, insertion sort, radix sort, union-find, AVL, heapsort, topological sort, next permutation, LCGs, Miller-Rabin | executable reference versions and specification ideas for R2, R5 and R6; ported only where the statement fits the book | [P] |
| `facebookresearch/atlas-lean` | Apache-2.0 | sorting networks on CSLib: bubble, odd-even, bitonic, depth | a start for 5.3.4; its toolchain is v4.36.0 | [P] |
| `alok/knuth-mmix` | MIT | an MMIX assembler and executor on `BitVec`, no proofs | a test oracle beside MMIXware for E2 (13.4); its code is read, the semantics is written from the specification | [P] |
| `google-deepmind/formal-conjectures` | Apache-2.0 code, CC BY content | `answer(sorry)`, the category attributes, OEIS-linked statements | the statement conventions of K3 and K9 (06.3); the place to send open statements (Q-21) | [P] |
| Sequencelib | [U] | about 25,000 OEIS sequences in Lean | bridges for the sequences of the book (F7, 06.6) | [S] |
| Euler-Maclaurin outside Mathlib | [U] | a development referenced from a 2026 pull request | read at S1; ported if its statement has an explicit remainder (5.7) | [U] |
| `PrimeNumberTheoremAnd` | Apache-2.0 [U] | the prime number theorem and estimates | only the density bounds the book needs (04.5) | [U] |
| The sibling projects | Apache-2.0 | the `Statements` and `Hypotheses` patterns, the bridge package, the CI and trust workflows | copied at S0 (09) | [P] |

## 5.5 Ideas from other provers

Isabelle, Coq, Why3 and ACL2 proofs cannot be imported. They show which invariants work and how long a proof is. The project reads them and follows their structure where it helps, and the Lean file names the source in its docstring.

| Book | Source (01.2) | What to take |
|---|---|---|
| 1.2.11, 5.2.2, 6.4 | Eberl's `Euler_MacLaurin`, `Landau_Symbols`, `real_asymp` (Isabelle AFP) | the statement of Euler-Maclaurin with its remainder; the design of a decision procedure for limits |
| 1.3.2 | Théry, Program P in Coq | the invariant of the prime program; a check of the MIX logic of 06.5 |
| 1.3.3 | Why3 TAOCP gallery | the in-place inverse of a permutation, as a test of the step format |
| 1.3 (all programs) | Filliâtre, verification of MIX programs | annotations in the program text, which the `programmer` role can copy |
| 2.3.5 | Schorr-Waite proofs in Isabelle [U] | the invariant of the marking algorithm, for the R2 showcase (04.3) |
| 5.1.4 | Hivert's Coq-Combi [U] | RSK and the hook length formula |
| 5.3.4 | Théry's sorting networks; Harder's certificate checker | the 0-1 principle; the certificate format for $s(11)$ and $s(12)$ |
| 6.2.2 | Nipkow and Somogyi, `Optimal_BST` | Knuth's quadrangle inequality argument |
| 7.2.1 | Hofmeier and Karayel, Combinatorial Enumeration Algorithms | the correctness statements of the generation algorithms |
| 7.2.2.1 | Hardin, DLX in ACL2 | the invariants of dancing links |

## 5.6 The porting rule

From the sibling specs, with one change for TAOCP.
1. **Licence.** Lean code is ported only from Apache-2.0, MIT or BSD sources. The file keeps the original copyright line and adds the project's. Sources with no licence are read, not copied.
2. **Statement first.** A ported theorem is ported only if its statement matches the node's statement after a bridge. If not, the project states the node and uses the port only as a lemma.
3. **Record.** Each port is a row in `manifests/ports.yaml`: source, commit, licence, files, the nodes it serves. `formalization.yaml` lists it with `ports` (14.7).
4. **Upstream first.** A result that belongs in Mathlib or CSLib goes there when the maintainers want it. The project keeps a copy only until the upstream version reaches the pin (09.5).
5. **No book text in a port.** A docstring of a port that quotes TAOCP is rewritten before the merge. The leak guard checks ports like any file (08.6).
6. **No MMIXware.** No code is translated from MMIXware or from Knuth's CWEB programs into the Lean tree. They run unchanged in the lab as oracles (13.1, 14.6).

## 5.7 What the base does not give

| Gap | Needed by | The project's answer | Route |
|---|---|---|---|
| Knuth's notation where it differs from Mathlib: $x \bmod y$ for real $y$, $\binom{r}{k}$ for real $r$ if the instance is missing, unsigned Stirling numbers of the first kind, Iverson brackets, $\sum$ over conditions | 1.2, all M exercises | `TAOCP/Notation` with bridges to Mathlib (06.1) | R1 |
| The step-format algorithm model and its cost | every algorithm | `TAOCP.Algorithm.CompMethod` and the `knuth_algorithm` elaborator (06.2) | R2 |
| MIX and MMIX | Volumes 1 to 3 programs; Volume 4 costs | the machines with byte size as a parameter for MIX, `BitVec 64` for MMIX, a program logic and a clock (06.5) | R3 |
| Euler-Maclaurin with explicit remainder | 1.2.11.2, 5.2.2, 6.4 | written in R4 from Eberl's statement (5.5) | R4 |
| Singularity analysis, transfer theorems, the saddle point method, Mellin transforms | HM exercises of all volumes | written in R4; a general transfer theorem may be a named hypothesis first (06.6, 14.3) | R4 |
| Lagrange inversion for tree counts [U] | 2.3.4.4, 7.2.1.6 | R1, unless the S0 check finds it | R1 |
| Knuth's floating point in base $b$ with excess $q$ | 4.2 | `TAOCP/Float`, not IEEE (03.9) | R5 |
| Random sequences (3.5) | 3.5 | definitions from the text, with the choices of 06.4 | R5 |
| A kernel-reducible checker for large certificates | 5.3.4, 7.1.2, 7.2.2.2 | R8: LRAT through `bv_decide`'s checker; a reflective checker for counts (04.9) | R8 |
| BDD and ZDD libraries | 7.1.4 | written in R7, with the correctness of the reduce and apply algorithms | R7 |
| Matrix tree theorem [U] | 2.3.4.2 | R1, unless the S0 check finds it | R1 |

**The order.** The first port is not a port. It is `TAOCP/Notation` (S0), because every statement of Section 1.2 depends on it, and its bridges to Mathlib are the first fidelity tests (F4, 06.6). The algorithm model follows at S1, then MIX at S2 (15).
