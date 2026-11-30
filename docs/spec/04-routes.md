# 04. The routes

The work splits into ten routes. Eight of them (R1 to R8) build the known content of the book. R9 is research, and R10 is the informal layer and the errata. Each route has a weight that the agent queue uses (10.4), a list of first nodes and a list of hard nodes. People set the weights in `blueprint/routes.yaml`. The weights below are the start values.

Unlike the sibling projects, this project has few open targets. Most of the work is known mathematics with known answers. So the routes are mostly an order of work, not a set of research bets. The order follows two rules:
- the vocabulary and tools that many nodes use come first (R1, R2, R4);
- a volume is finished in the order of its sections, because the exercises of a section use the text of that section and the earlier sections (3.8).

## 4.1 Summary

| Route | Name | Scope | Weight | First milestone with an exit |
|---|---|---|---|---|
| R1 | Foundations | `TAOCP/Notation`, Section 1.2, the library of sums, binomials, special numbers, generating functions and elementary number theory | 1.0 | S1 |
| R2 | Algorithms and structures | the algorithm model of 06.2, Floyd assertions, Chapter 2 (lists, trees, storage), the clean functions | 0.9 | S2 |
| R3 | Machines | MIX, MIXAL, the program logic, MMIX, the programs of Volumes 1 to 3 | 0.7 | S3 |
| R4 | Asymptotics | the $O$ toolkit, Euler-Maclaurin, the saddle point method, Mellin transforms, singularity analysis; the HM exercises | 0.8 | S3 |
| R5 | Seminumerical | Chapters 3 and 4: random numbers, the spectral test, positional and floating point arithmetic, multiple precision, gcd, factoring, polynomials, power series | 0.6 | S5 |
| R6 | Sorting and searching | Chapters 5 and 6 | 0.6 | S6 |
| R7 | Combinatorial | Chapter 7: Boolean functions, bitwise tricks, BDDs, generation, backtracking, dancing links, SAT | 0.7 | S3 (7.1.3), then S7 |
| R8 | Computation and certificates | certificate formats, verified checkers, the lab runs behind K8 exercises (06.7, 13) | 0.5 | S3 |
| R9 | Research problems | the K9 nodes, the rating 46 to 50 exercises, the open problems of the answers | 0.2 | none fixed |
| R10 | Informal layer and errata | the informal drafts of `taocp-solver`, the F3 comparisons with Knuth's answers, the errata letters | 0.3 | S1 |

## 4.2 R1: foundations

**Scope.** Everything of Section 1.2 and the general library behind it. This route carries Target T (4.12).

**Steps.**
1. `TAOCP/Notation/` (06.1) with bridges to Mathlib: `kmod`, `binom` on any commutative ring with integer lower index, the Iverson bracket, Stirling numbers, harmonic numbers of order $r$, Fibonacci numbers on `ℤ`, Eulerian numbers.
2. The sum calculus of 1.2.3: the rules (a) to (d) of manipulation of sums with finite support, interchange of order, and the "perturbation" method, as lemmas on `finsum` and `Finset.sum`.
3. The binomial table of 1.2.6: every numbered identity, on `binom` with real upper index. Most follow from the polynomial identity principle: both sides are polynomials in $r$ that agree on the natural numbers. The library proves this principle once (`TAOCP.Library.PolyIdentity`), and most identities become one or two lines after it.
4. Harmonic numbers (1.2.7), Fibonacci numbers (1.2.8), with Binet's formula and the matrix forms.
5. Generating functions (1.2.9): operations on `PowerSeries`, the table of 1.2.9, convolution, and the bridge between formal and analytic series.
6. The analysis of Algorithm M (1.2.10): probability generating functions on finite spaces, mean and variance from derivatives at 1.
7. Elementary number theory of 1.2.4: congruences, the Chinese remainder theorem, Fermat's theorem, the Euler function, Möbius inversion. Mathlib has most of this, so the work is bridges.

**Hard nodes.** Stirling's approximation with Knuth's error terms (1.2.5-(7) and 1.2.11.2) needs R4. The gamma function identities of 1.2.5 need Mathlib's `Real.Gamma` and `Complex.Gamma`, which exist. The identities of 1.2.6 with many parameters need the polynomial identity principle and patience.

**Exit (S2).** Section 1.2 at the level of Target T, except the HM exercises that wait for R4.

## 4.3 R2: algorithms and structures

**Scope.** The algorithm model of 06.2 and Chapter 2.

**Steps.**
1. `TAOCP/Algorithm/`: `CompMethod`, the `knuth_algorithm` elaborator, runs, counts, the Floyd assertion lemma, the refinement lemma. Euclid (1.1E) and extended Euclid (1.2.1E) are the first tests.
2. A memory model for linked structures: a heap of nodes with fields (`LINK`, `INFO`, `LLINK`, `RLINK`, `TAG`), the `AVAIL` stack, and Knuth's $\Leftarrow$ notation for allocation. Separation logic style predicates for lists, circular lists, doubly linked lists and threaded trees.
3. Chapter 2.2: stacks, queues, deques; Garwick's reallocation; topological sorting (Algorithm 2.2.3T) with correctness and step counts; polynomial addition on circular lists; sparse matrices.
4. Chapter 2.3: traversals and threaded trees; the natural correspondence; the tree enumeration results (Cayley, Catalan, Lagrange inversion through R1 and R4); path length and Huffman's algorithm with its optimality; the matrix tree theorem and the BEST theorem (Mathlib has the matrix tree theorem in part, 05.1); the infinity lemma.
5. Schorr-Waite marking (2.3.5). This is a classic challenge of program verification, with proofs in Isabelle and other systems (01.2). It is the showcase proof of R2.
6. Dynamic storage allocation (2.5): first fit, best fit, boundary tags, the buddy system, and the fifty-percent rule as a K7 statement under its stated model.

**Exit (S4).** Chapters 1 and 2 algorithms `proved` with correctness and counts.

## 4.4 R3: machines

**Scope.** MIX and MMIX (06.5) and every program of the book.

**Steps.**
1. MIX words, bytes over every byte size from 64 to 100, field specifications $(L{:}R)$, the instruction set, the timing table.
2. MIXAL as a Lean elaborator, tested on every program of Volume 1.
3. The program logic, with the time counter and a frame rule.
4. First programs: 1.3.2 Program M (maximum), with its time formula in $n$ and $A$ in the form of the book; 1.3.2 Program P (primes); 1.3.3 Programs A and B (permutation products).
5. The differential test against a MIX simulator (13.1).
6. The MIX simulator in MIX (1.4.3.1).
7. MMIX: the state, the instruction semantics, the differential test against MMIXware `mmix`, the $\mu$ and $\upsilon$ counts; then the broadword programs of 7.1.3.
8. Programs of Volumes 2 and 3, as R5 and R6 reach their sections.

**Hard nodes.** Byte size polymorphism makes `decide` useless on whole words. The program logic must handle self-modifying code, because Knuth uses it (for example, a stored return address in a `JMP` field in 1.4.1). The model supports it: code is memory. The logic adds a rule for it.

**Exit (S3).** The MIX model, MIXAL, the program logic and five programs of Volume 1, with exact times (G2).

## 4.5 R4: asymptotics

**Scope.** The tools that the HM exercises and the analyses need. Mathlib has `IsBigO`, `IsLittleO`, `IsEquivalent`, Stirling's formula and the Euler-Maclaurin pieces that exist at the pin (05.1, research/sources/A).

**Steps.**
1. Knuth's $O$ with explicit constants (`BigOWith`) and the algebra of $O$ terms of 1.2.11.1, including $O$ inside sums and products.
2. Euler's summation formula with the Bernoulli remainder (1.2.11.2), in the form that the book uses, and its corollaries: $H_n$, $\ln n!$, $\sum k^m$ with error terms.
3. The asymptotic calculations of 1.2.11.3: Ramanujan's $Q(n)$ and $R(n)$, by the book's method.
4. Generating function methods: the transfer from the dominant singularity (Flajolet-Odlyzko) for rational and algebraic cases first; the saddle point method for entire functions; Mellin transforms for the digital sums of 5.2.2 and 6.3.
5. The analytic number theory facts the book uses: the mean of $d(n)$, the density of primes (Mathlib's PNT work, 01.3), Porter's constant (4.5.3) as a research grade node.

**Hard nodes.** Mellin transforms and the analysis of tries and radix exchange sort (5.2.2, 6.3), where the answer has periodic fluctuations of small amplitude. These are among the hardest HM exercises. The Gauss-Kuzmin-Wirsing analysis of 4.5.3 is research grade in places.

**Exit (S3).** Steps 1 to 3, enough for every HM exercise of Section 1.2.

## 4.6 R5: seminumerical

**Scope.** Volume 2.

**First nodes.** The period theorem of linear congruential generators (3.2.1.2 Theorem A); the chi-square test definitions; the spectral test (Algorithm 3.3.4S) with lattice reduction; positional number systems; Algorithm 4.3.1D with Theorem 4.3.1B; the Chinese remainder theorem algorithms; binary gcd; addition chains (4.6.3).

**Hard nodes.**
- Floating point (4.2): the project models Knuth's base $b$, excess $q$, $p$-digit floating point with his rounding, and proves the theorems of 4.2.2 for it. A bridge to an IEEE 754 model is optional.
- Randomness (3.5): the definitions R1 to R6 need computable selection rules. The project states them with Mathlib's `Computable` and measure theory, and F6 for these statements needs a person who knows algorithmic randomness.
- Fast multiplication (4.3.3): Schönhage-Strassen is long. The project states it and its cost, and proves it in the order of the book.
- The analysis of Euclid's algorithm (4.5.3), with the Gauss-Kuzmin distribution: parts are R4 research grade.
- Polynomial factorization (4.6.2): Berlekamp's algorithm uses linear algebra over finite fields, which Mathlib has.

## 4.7 R6: sorting and searching

**Scope.** Volume 3.

**First nodes.** Inversions and their generating function (5.1.1); Eulerian numbers (5.1.3); the RSK correspondence and the hook length formula (5.1.4), which other provers have formalized (01.2); insertion sort, Shellsort, quicksort, heapsort, merge sort with their exact comparison counts; the zero-one principle for sorting networks (5.3.4); binary search; optimum binary search trees with Knuth's $O(n^2)$ algorithm (6.2.2); AVL tree bounds (6.2.3); linear probing (6.4).

**Hard nodes.**
- Minimum comparison sorting and selection (5.3): the values of $S(n)$ and $V_t(n)$ known by computer search are K8 nodes with certificates. The open values are K9.
- Shellsort analyses (5.2.1): some are open problems.
- The analysis of quicksort's variance and of radix exchange (5.2.2) needs R4.
- External sorting (5.4): the combinatorics of polyphase and cascade merges, with generalized Fibonacci numbers. The hardware timing models are parameters.

## 4.8 R7: combinatorial algorithms

**Scope.** Volumes 4A and 4B.

**Steps.**
1. 7.1.3 first. Bitwise tricks are statements about `BitVec 64` and fit `bv_decide`, `decide` and `grind`. This is the second pilot of G2. It gives the project a large number of proved nodes early, and it tests the MMIX model.
2. 7.1.1 and 7.1.2: Boolean functions as `(Fin n → Bool) → Bool`; normal forms; Horn and Krom satisfiability in linear time; Boolean chains and their costs; the K8 tables of 7.1.2 as certificates.
3. 7.1.4: BDDs and ZDDs as Lean data, Bryant's algorithms with correctness and size theorems.
4. 7.2.1: generation algorithms (Gray codes, plain changes, revolving door, partitions, set partitions, trees), each with a theorem that the output list is a duplicate-free list of all objects, in the stated order, with the stated cost per object (loopless, constant amortized time).
5. 7.2.2: backtracking with the cost estimate as a K7 statement about the random path estimator; Algorithm X with dancing links, with correctness proved through the clean exact cover function; Algorithm C (colors) and M (multiplicities).
6. 7.2.2.2: resolution and its soundness and completeness; Algorithms A, B, D, L, C, W; the local lemma and Moser-Tardos; the encodings of the section as Lean functions with a correctness theorem each (an encoding is satisfiable exactly when the puzzle has a solution).

**Hard nodes.** The puzzle answers of 7.2.2.1 and 7.2.2.2 are often found by long computations. Many are K8 nodes. The SAT results that say "unsatisfiable" need LRAT certificates and a checker (R8). The analyses of lookahead heuristics are partly empirical. Those parts are `informal`, and the formal part is the algorithm's correctness.

## 4.9 R8: computation and certificates

**Scope.** The rules of 06.7 and the lab of 13.

**Steps.**
1. A certificate format per kind of search: LRAT for SAT, witness lists with completeness proofs for enumerations, comparator networks with zero-one tests, Boolean chains with truth tables.
2. A verified checker in Lean for each format that runs in the kernel at the sizes the book needs. For LRAT, Lean's own LRAT checker from `bv_decide` is the start (05.1). The project adds a kernel-reducible path for small proofs.
3. The lab runs that produce the certificates, with pinned tools.
4. A list of K8 nodes with the expected size and time of the check, so that the queue does not start a check that cannot finish.

## 4.10 R9: research problems

**Scope.** The K9 nodes. The corpus report lists the exercises rated 46 to 50 and the problems that the answers call open, with their state in the literature as of 2026 (research/sources/B, 07.6).

**The rule.** Each K9 node is stated as a `def ... : Prop`. A problem that the literature solved after the printing is not K9: it becomes K1 to K8 with the paper as a source, and it enters the normal flow.

**The bets.** A K9 node is a good bet when:
- it has a finite or computational core, such as a minimum comparison count, a sorting network size, a Boolean chain cost or a covering count;
- the lab can find new values (13.4);
- a value, once found, has a certificate that Lean can check.

**The candidates on 2026-11-30** (07.6, 01.5):
1. **7.2.2.4-224 of the draft of 2026-04-10** (rated 46): $SB(3,n)$ has no Hamiltonian cycle for even $n$. arXiv 2605.09489 claims a proof by the sign of a permutation. The proof is short and finite in spirit, so a Lean check of the claim is a small project. It is a draft exercise, so it waits for Q-17, and its result goes to the author of the paper first, not to Knuth.
2. **Sorting networks (5.3.4).** The known optimal sizes $s(11)$ and $s(12)$ have SAT certificates. A Lean check through the LRAT checker (R8) turns a published result into a `proved` node. $s(13)$ is open, and the lab can try it with a budget (E8, 13.4).
3. **Minimum comparison sorting (5.3.1).** $S(16)=46$ refutes Knuth's conjecture $S(16)=45$. Small values are finite searches with certificates. $S(23)$ is open.
4. **Middle levels and sigma-tau (7.2.1.3-56, 7.2.1.2-71).** Both are solved. Their Lean proofs are large constructions, not bets. They are K1 to K8 nodes by the rule above, with a high cost and a low priority.
5. **Scholz-Brauer (4.6.3).** Open, with a large verified range. A Lean statement and a check of small $n$ only.

The first bets are chosen at S3 from this list and the full list of 07.6, with the experts (16.1). The project does not plan on a result.

## 4.11 R10: informal layer and errata

**Scope.** `taocp-solver` and the comparison with Knuth's answers.

**Steps.**
1. Import the 3,858 informal solutions of `tamnd/brain` as drafts in the private store, never in the map (14.6). The `drafter` role (10.3) uses them as hints for the `stater` and the `prover`.
2. For each formal node, F3 compares the Lean `answer` with Knuth's answer. A disagreement is an `erratum-candidate`.
3. A person checks each candidate. A real error in the book goes to Knuth by his errata process, in batches, and only after his moratorium of 2026-11-25 ends for that volume (14.4). The errata list on the site shows only errors that Knuth has confirmed or that have waited the time of 14.4.
4. For each `informal` exercise, the handbook gets an answer in words.

**Why this route matters.** Every error found in an answer of TAOCP is a concrete, visible result of formalization. It is the most likely way for the project to give back to the book in its first year.

## 4.12 Target T

Target T is Section 1.2, Mathematical Preliminaries, complete:
- every definition of 1.2 is in `TAOCP/Notation` or the library, with a bridge to Mathlib when Mathlib has it;
- every numbered equation of 1.2 that claims something is `proved`;
- Algorithm 1.2.1E and Algorithm 1.2.10M are `proved`, with counts and the mean and variance of 1.2.10;
- each of the 387 exercises of 1.2 is `proved`, `refuted`, `open` or `informal`, with every `informal` class signed by two people.

Why Section 1.2:
1. Every later section uses it. Nothing in the book can be done well before it.
2. It has the largest exercise count of any first-level section of Volume 1 (387 of 874), across all kinds K1 to K9. So it tests the classification and the fidelity battery on a real mix.
3. Its mathematics is in Mathlib or close to it. The cost per exercise measured on it (S2) is a fair base for the plan of the rest.
4. It needs R4 for its HM exercises. So Target T also forces the asymptotic toolkit early, which the later volumes need.

The second pilot is Section 7.1.3 (Bitwise tricks): a different kind of mathematics, the MMIX model and `bv_decide`. If the two pilots give very different costs per exercise, the plan of 15 is set from both.
