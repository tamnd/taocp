# 03. The book, as an object to formalize

This document describes TAOCP from the side of a formalizer. It lists what each chapter contains, which kinds of objects appear, which cost models the analyses use, and where the hard parts are. Document 06 turns these objects into Lean shapes. Document 04 turns the hard parts into routes. Section numbers such as 1.2.6 are those of the book. Equation references such as 1.2.6-(21) follow Knuth's style.

## 3.1 The objects of the book

TAOCP has seven kinds of objects. Every node of the map is one of them (06.3 gives the Lean kinds).

1. **Definitions.** Some are formal ("a *computational method* is a quadruple $(Q, I, \Omega, f)$", 1.1). Most are given in running text ("the *Stirling numbers of the second kind*", 1.2.6). Knuth fixes notation once and uses it in all volumes: $\lfloor x \rfloor$, $x \bmod y$ for real $y$, $x^{\underline{n}}$ and $x^{\overline{n}}$, the Iverson bracket $[P]$, $\binom{r}{k}$ for real or complex $r$, ${n \brack k}$ and ${n \brace k}$, $H_n^{(r)}$, $F_n$, $B_n$, the $O$, $\Omega$ and $\Theta$ notations.
2. **Theorems.** Numbered theorems, lemmas and corollaries are few (about 300 in five volumes, 07.2). Most mathematical facts of the book are numbered equations, such as 1.2.6-(21), the Vandermonde convolution. A numbered equation that claims an identity is a theorem node.
3. **Algorithms.** About 200 to 250 algorithms in Knuth's step format: a capital letter, a name, an input and output description and labelled steps (`A1. [Initialize.]`, `A2. [...]`) with explicit `go to` transfers. Each algorithm has a flowchart in the book or could have one.
4. **Programs.** About 100 MIX programs in Volumes 1 to 3, with a column of execution counts and a total running time such as $(5A + 4B + 2)u$. Volume 4 uses MMIX fragments, mostly in 7.1.3, and counts mems and oops (3.4).
5. **Analyses.** The analysis of an algorithm gives the exact number of times each step runs, as a function of the input, then the mean, the variance and often the full distribution, then asymptotic forms. 1.2.10 is the model: Algorithm M (find the maximum), with the number of changes of the maximum, its generating function and its moments.
6. **Exercises.** About 5,360 in Volumes 1 to 4B (07.2), each with a rating (3.6), and an answer at the end of the volume for almost all of them.
7. **Prose with claims.** History, remarks and the "it is not difficult to see" sentences. A claim in prose that a later item uses becomes a node. Other prose stays prose.

## 3.2 Volume 1: Fundamental Algorithms

**Chapter 1, Basic Concepts.**
- 1.1 Algorithms. Euclid's algorithm, the five properties of an algorithm, and the set-theoretic definition of a computational method as a quadruple $(Q, I, \Omega, f)$. This definition is the root of the algorithm model of 06.4. Exercise 1.1-8 asks for Euclid's algorithm as a Markov algorithm, so string rewriting is also needed.
- 1.2 Mathematical Preliminaries (Target T, 04.12). Induction, and Floyd's method of inductive assertions on a flowchart (1.2.1, with the extended Euclid Algorithm E). Numbers, powers and logarithms (1.2.2). Sums and products, with the manipulation rules (1.2.3). Floor, ceiling, mod and elementary number theory (1.2.4). Permutations, factorials, Stirling's approximation and the gamma function (1.2.5). Binomial coefficients with real upper index and the large table of identities (1.2.6). Harmonic numbers (1.2.7). Fibonacci numbers (1.2.8). Generating functions (1.2.9). The analysis of Algorithm M with probability generating functions (1.2.10). The $O$-notation, Euler's summation formula with its remainder, and asymptotic calculations such as Ramanujan's $Q(n)$ (1.2.11).
- 1.3 MIX. The machine (1.3.1), the assembly language MIXAL (1.3.2) and permutations with cycle notation, products and inverses, with Algorithms A, B, I and J (1.3.3).
- 1.4 Some fundamental programming techniques. Subroutines, coroutines, interpretive routines with a MIX simulator written in MIX (1.4.3.1), trace routines, input and output with buffering (1.4.4).

**Chapter 2, Information Structures.**
- 2.2 Linear lists. Stacks, queues and deques. Sequential allocation and Garwick's repacking. Linked allocation, with topological sorting (Algorithm T). Circular lists, with polynomial addition. Doubly linked lists, with an elevator simulation. Arrays and orthogonal lists, with sparse pivoting.
- 2.3 Trees. Traversal and threaded trees (2.3.1). The natural correspondence between forests and binary trees (2.3.2). Other representations (2.3.3). The mathematical properties of trees (2.3.4): free trees, oriented trees with the matrix tree theorem and the BEST theorem, the infinity lemma (König), the enumeration of trees (Cayley's formula, Catalan numbers, Lagrange inversion) and path length with Huffman's algorithm. Lists and garbage collection with the Schorr-Waite marking algorithm (2.3.5).
- 2.4 Multilinked structures.
- 2.5 Dynamic storage allocation. First fit, best fit, the boundary tag method, the buddy system and the fifty-percent rule.

## 3.3 Volume 2: Seminumerical Algorithms

**Chapter 3, Random Numbers.**
- 3.2 Generation. The linear congruential method, the choice of modulus and multiplier, the period theorem (Theorem 3.2.1.2A), potency, and other methods such as lagged Fibonacci and inversive generators.
- 3.3 Statistical tests. The chi-square and Kolmogorov-Smirnov tests (3.3.1), empirical tests (3.3.2), theoretical tests with serial correlation and Dedekind sums (3.3.3), and the spectral test with Algorithm S and lattice reduction (3.3.4).
- 3.4 Other distributions, random sampling and shuffling.
- 3.5 What is a random sequence? Knuth's definitions R1 to R6 of randomness, connected with Kolmogorov complexity and Martin-Löf tests. This section has the hardest definitions of the volume, with real analysis and computability together.

**Chapter 4, Arithmetic.**
- 4.1 Positional number systems, including negative and complex bases.
- 4.2 Floating point arithmetic: single and double precision, the accuracy theorems of 4.2.2, and the distribution of leading digits (Benford's law) in 4.2.4.
- 4.3 Multiple precision arithmetic: the classical algorithms with Algorithm D and the bound on the trial quotient (Theorem 4.3.1B); modular arithmetic and the Chinese remainder theorem; fast multiplication (Toom-Cook, Schönhage-Strassen, the FFT).
- 4.4 Radix conversion.
- 4.5 Rational arithmetic: fractions, the greatest common divisor (Euclid, binary gcd, Lehmer), the analysis of Euclid's algorithm (the Gauss-Kuzmin distribution, Wirsing's results, Heilbronn's average and Porter's constant), and factoring into primes (Pollard rho, the continued fraction method, probabilistic primality tests).
- 4.6 Polynomial arithmetic: division, factorization over finite fields (Berlekamp, distinct degree factorization) and over the integers, evaluation of powers with addition chains, evaluation of polynomials with Horner's rule, adaptation of coefficients and the complexity of matrix multiplication.
- 4.7 Manipulation of power series, with reversion and Lagrange inversion.

## 3.4 Volume 3: Sorting and Searching

**Chapter 5, Sorting.**
- 5.1 Combinatorial properties of permutations: inversions (5.1.1), permutations of a multiset and intercalation (5.1.2), runs and Eulerian numbers (5.1.3), tableaux, involutions and the Robinson-Schensted-Knuth correspondence with the hook length formula (5.1.4).
- 5.2 Internal sorting: insertion with Shellsort (5.2.1), exchange with quicksort and Batcher's method (5.2.2), selection with heapsort (5.2.3), merging (5.2.4) and distribution (5.2.5).
- 5.3 Optimum sorting: minimum comparison sorting with merge insertion (5.3.1), merging (5.3.2), selection (5.3.3) and sorting networks with the zero-one principle (5.3.4).
- 5.4 External sorting: replacement selection, polyphase, cascade and oscillating merges, tape and disk methods. The hardware is old. The combinatorics (the snowplow argument, the polyphase distributions with generalized Fibonacci numbers) is not.

**Chapter 6, Searching.**
- 6.1 Sequential searching. 6.2 Comparison of keys: binary and Fibonaccian search (6.2.1), binary search trees with optimum trees (Knuth's algorithm, 6.2.2), balanced trees (6.2.3), B-trees (6.2.4).
- 6.3 Digital searching: tries and Patricia.
- 6.4 Hashing, with the analysis of linear probing, Knuth's first analysis of an algorithm (1962).
- 6.5 Retrieval on secondary keys.

## 3.5 Volume 4A and Volume 4B: Combinatorial Algorithms

**Chapter 7 introduction** (in 4A). Combinatorial searching with examples (Langford pairs, word rectangles), and the basic vocabulary of graphs and hypergraphs that later sections use.

**7.1 Zeros and Ones** (4A).
- 7.1.1 Boolean basics: normal forms, Horn and Krom functions, threshold functions, symmetric functions, monotone functions.
- 7.1.2 Boolean evaluation: Boolean chains, the minimum cost $C(f)$ and depth of all functions of 4 and 5 variables, which Knuth found by computer.
- 7.1.3 Bitwise tricks and techniques: broadword computing, MMIX instructions such as MOR and MXOR, the ruler function, de Bruijn tricks. Most statements are about fixed width words and fit `BitVec` and `bv_decide` (06.7).
- 7.1.4 Binary decision diagrams: BDDs and ZDDs, the algorithms of Bryant, the size of the BDD of a function.

**7.2 Generating All Possibilities** (4A).
- 7.2.1.1 $n$-tuples, Gray codes and de Bruijn cycles. 7.2.1.2 permutations (plain changes, Heap's method). 7.2.1.3 combinations (revolving door, the Kruskal-Katona theorem). 7.2.1.4 partitions. 7.2.1.5 set partitions. 7.2.1.6 trees and Catalan structures. 7.2.1.7 history.

**Mathematical Preliminaries Redux** (front of 4B). Probability theory for the analysis of randomized and backtrack algorithms: inequalities, martingales and tail bounds. These sit on Mathlib's measure-theoretic probability.

**7.2.2 Backtrack Programming** (4B). The basic backtrack (Algorithm B), the estimate of the cost of a backtrack tree by random paths, and many puzzle examples.
- 7.2.2.1 Dancing links: exact cover (Algorithm X), exact cover with colors (Algorithm C), multiplicities (Algorithm M), and the many puzzle encodings.
- 7.2.2.2 Satisfiability: the SAT algorithms A, B, D, L (lookahead) and C (conflict driven), WalkSAT, the local lemma with the Moser-Tardos algorithm, encodings, resolution and proof complexity, and certificates of unsatisfiability.

Volume 4B shares section 7.2.2.2 with Volume 4 Fascicle 6. The fascicle is an earlier version. The project maps only the Volume 4B version and keeps the fascicle as a source of errata (07.2).

**After 4B.** Volume 4C is in progress as pre-fascicles: 7.2.2.3 and later sections (constraint satisfaction, Hamiltonian paths and cycles, cliques and others). The corpus report gives the state of each (07.4, research/sources/B). They enter the map under G6.

## 3.6 Ratings and markers

Each exercise has a rating from 00 to 50 and may have markers. The rating is roughly logarithmic in the time a prepared reader needs:

| Rating | Meaning (Knuth, Volume 1, "Notes on the exercises") |
|---|---|
| 00 | extremely easy, can be answered at once |
| 10 | simple, a minute of thought |
| 20 | average, fifteen or twenty minutes |
| 30 | moderately hard or complex, two hours or more |
| 40 | quite difficult or lengthy, suitable for a term project |
| 50 | a research problem not yet solved satisfactorily |

Ratings between these values interpolate. A rating of 46 to 49 is a hard problem that is solved, or partly solved, at the time of the printing.

| Marker | Meaning | Use in the project |
|---|---|---|
| ▶ | recommended exercise | the handbook gives these a full solution first (11.10) |
| M | mathematically oriented | the Lean statement is the main work |
| HM | needs higher mathematics (calculus, complex analysis) | usually needs the asymptotic toolkit (04.5) |

The extracted corpus has the rating of each exercise as front matter (07.2). Of the 5,372 exercises of Volumes 1 to 4B, 2,301 have M, 615 have HM and 1,110 are recommended. The ratings tell the agent queue how hard an item is likely to be (10.4). They are a prior, not a fact: a rating of 20 for a reader with pencil and paper can be a rating of 40 for a Lean proof, and the reverse holds for many computations.

## 3.7 Cost models

The book uses five cost models. Each is a different Lean function, and a cost theorem says which model it uses (06.4).

| Model | Where | What it counts |
|---|---|---|
| MIX time | Volumes 1 to 3 | the time units $u$ of each MIX instruction (1.3.1), summed over the execution |
| Step frequencies | everywhere | the number of times each step of a step-format algorithm runs; Kirchhoff's law relates them (1.3.3) |
| Comparisons and moves | Volume 3 | the number of key comparisons, and of record moves; the measure of 5.3 is the worst case comparison count |
| Mems and oops | Volume 4 | memory accesses ($\mu$) and other operations ($\upsilon$) of an MMIX-like program; Knuth writes costs as $a\mu + b\upsilon$ |
| Bit operations | 4.3, 7.1.2 | the number of gates of a Boolean chain; the number of single precision operations of a multiple precision method |

An analysis in the book gives an exact count first and an asymptotic form second. The project keeps both. The exact count is a theorem about a Lean function. The asymptotic form is a theorem about the exact count.

## 3.8 The structure of references

The book is a dense graph.
- An exercise cites equations by number ("Prove (17)"), other exercises ("Use exercise 12") and algorithms ("Modify Algorithm T").
- An answer cites other answers and outside papers.
- A section in Volume 3 uses equations of Volume 1 by number ("1.2.6-(21)").
- About one exercise in four refers to another exercise, by a first sample of 1.2 [U].

The map keeps these references as `uses` edges (08.3). The indexer finds most of them in the private text by pattern, and the `reader` role finds the rest (10.3). The edges serve three purposes:
- they give the order of work, because a node waits for the nodes it uses;
- they tell the handbook which earlier result to cite;
- they catch drift, because a change in a statement shows every node that uses it.

## 3.9 Where the hard parts are

| Area | Why it is hard in Lean | Route |
|---|---|---|
| Asymptotics (1.2.11, 5.2.2, 6.4, all HM exercises) | Knuth writes $O(\cdot)$ inside equations with hidden uniformity in other variables, uses Euler-Maclaurin with explicit remainders, and uses the saddle point method, Mellin transforms and singularity analysis; Mathlib has `Asymptotics.IsBigO` and Stirling, and little of the rest | R4 |
| MIX programs (Volumes 1 to 3) | a faithful machine with byte size as a parameter, a program logic, and exact time counts for programs with data dependent loops | R3 |
| Step-format algorithms with `go to` | a state machine is easy; a faithful one that a reader can match line by line with the book, plus a proof that it equals a clean functional version, is work | R2 |
| Average case analyses | "the average over all $n!$ permutations" is a finite sum, which is easy; "a random binary search tree" or "a random hash function" needs a chosen probability model, and the model must match the book | R2, R4 |
| Floating point (4.2) | Knuth's floating point is in base $b$ with excess $q$ and his rounding rules; it is not IEEE 754, so existing IEEE libraries help only in part | R5 |
| Randomness (3.5) | the definitions mix measure, computability and limits; some statements need a model of computable selection rules | R5 |
| Large computations (5.3.1, 5.3.4, 7.1.2, 7.2.2, 7.2.2.2) | facts found by computer search, such as the cost of every 5-variable Boolean function or the optimality of a sorting network; a proof needs a certificate and a checker that the kernel can run, or the compiler (06.7) | R8 |
| Research problems (rating 46 to 50) | the problem is open or was open; the statement must be precise where the book is informal | R9 |
| Informal exercises | questions of taste, history or practice; the risk is to call a hard exercise informal | 06.3 |
