# A. Formalization Landscape for a Lean 4 TAOCP Project

Research date: 2026-11-30. Scope: prior formalizations of material from Knuth's *The Art of Computer Programming* (TAOCP), AI work applied to TAOCP or *Concrete Mathematics*, MIX/MMIX semantics, the Lean 4 verification tooling available in late 2026, large AI-driven formalization efforts that could serve as templates, exercise-level benchmarks and how textbook projects lay out exercises, and licensing. Every factual claim has a URL. **unverified** marks anything I could not confirm from a primary source, or that I saw only through secondary citations.

Conventions:
- "AFP" is the Isabelle Archive of Formal Proofs.
- "Mathlib" means `leanprover-community/mathlib4` master as checked through the GitHub API on the research date.
- All numbers are as reported by the cited source. Vendor numbers are flagged as vendor-reported.

---

## 0. Executive summary

1. **Nobody has formalized TAOCP systematically, in any prover.** The existing work is scattered: individual algorithms (KMP, Knuth's prime sieve, Knuth-Bendix order, optimal BSTs, sorting networks, DLX in ACL2), a few small TAOCP galleries (Why3), and one 2000s-era attempt to verify MIX programs (Why front-end). There is no TAOCP exercise corpus and no *Concrete Mathematics* corpus in any prover.
2. **Knuth himself is now engaged with AI and Lean, in public.**
   - "Claude's Cycles" (Feb-Apr 2026) is a problem meant for a future TAOCP volume. Claude Opus 4.6 found the construction, Knuth wrote the proof, and at least two independent Lean 4 formalizations followed. One of them is Kim Morrison's, with a comparator-checked `Challenge.lean`.
   - Knuth's Christmas lecture on 3 Dec 2026 is titled "Claude and The Art of Computer Programming".
   - He has also posted an **error-report moratorium**: reports submitted after 25 Nov 2026 will not be read until updated errata appear.
3. **Lean 4 tooling for algorithm verification matured a lot in 2025-2026.** This includes:
   - `mvcgen`/`Std.Do` and the faster `mvcgen'`, and `grind`;
   - `bv_decide` with a verified LRAT checker;
   - Velvet/Loom, Aeneas (Rust), and Iris-Lean;
   - CSLib, with the `TimeM` cost monad and a growing algorithms library.
   
   There is **no MIX or MMIX formal semantics in any prover**. The only Lean MMIX artifact is an unverified executor.
4. **The templates exist and they scale.**
   - The Anthropic FLT formalization (Sep 2026; comparator plus a second kernel over more than 1M declarations).
   - Math Inc's Gauss (Strong PNT; sphere packing).
   - DeepMind `formal-conjectures`, which has a well-designed tag and versioning scheme for statements.
   - cslib-frontier: about 2.1M lines, with AI writing proofs and humans owning statements.
   - The Equational Theories Project.
   - Tao's *Analysis I* companion, which leaves exercises as `sorry`.
5. **Licensing.** Algorithms, mathematical facts and theorems are not copyrightable in the US. Knuth's prose, exercise wording and answer text are, and Pearson's notice is "All rights reserved". MMIXware and the Stanford GraphBase carry a "copy freely, but do not change" license that Debian considers non-free. The project should **paraphrase statements, cite exercise numbers, write all Lean code originally, and not derive anything from MMIXware sources**.

---

## 1. Prior TAOCP formalizations and AI applied to TAOCP / Concrete Mathematics

### 1.1 Knuth, Claude, and Lean (2026)

**"Claude's Cycles"** (Knuth, dated 28 Feb 2026, revised 2 Mar and 14 Apr 2026): https://www-cs-faculty.stanford.edu/~knuth/papers/claude-cycles.pdf
- The problem is to decompose the arcs of the 3-dimensional "cube" digraph on Z_m^3 into three directed Hamiltonian cycles, for all odd m > 1. Knuth intended it for a future TAOCP volume.
- Claude Opus 4.6, coached by Filip Stappers, found a general construction after 31 guided explorations in about an hour. Knuth then wrote the proof.
- For m = 3, the note reports 11,502 Hamiltonian cycles and 4,554 decompositions, of which 760 generalize.

Lean 4 formalizations of the result:
- **Kim Morrison, `kim-em/KnuthClaudeLean`** (Apache-2.0): https://github.com/kim-em/KnuthClaudeLean
  - Main theorem `ClaudesCycles.hamiltonian_arc_decomposition`; the proof is about 1,600 lines in `Basic.lean`.
  - The trusted surface is a separate `Challenge.lean`. The check runs with `leanprover/comparator` (v4.28.0) inside the `landrun` sandbox, with an optional second kernel (`nanoda`).
  - Permitted axioms are `propext`, `Quot.sound` and `Classical.choice`.
  - This is the cleanest small-scale example of the "statement file + comparator" trust model applied to TAOCP material.
- **Mikito Iwamasa, `miwamasa/leanproof_for_claudscycle`**: about 3,389 lines and about 110 lemmas.
  - Built with Claude plus the `lean4-skills` plugin (https://github.com/cameronfreer/lean4-skills, MIT) and the Axiom Lean Engine.
  - Write-up: https://medium.com/@mikito3/how-i-build-a-proof-on-the-prof-donald-knuths-claud-s-cycle-with-opus-4-6-and-lean4-skills-62b99a982f67
  - News summary: https://ai-beat.github.io/news/2026/03/knuth-claude-cycles-proof-assistant/
- **Even case:**
  - `no-way-labs/residue` claims all m > 2, including even m; its Lean part was in progress at last check. https://github.com/no-way-labs/residue
  - `yooeonwoo/claudes-cycles-even-lean` covers the even case and the impossibility for m = 2, in FormalConjectures style. **unverified** (repo seen in search results only).
  - The LEAP paper (arXiv 2606.03303) also treats the even case. **unverified** (abstract-level only).

**Other AI-on-TAOCP items:**
- arXiv 2605.09489 resolves exercise 7.2.2.4-224 of Pre-Fascicle 8a (draft of 10 Apr 2026, rated [46]): SB(3, n) has no Hamiltonian cycle for even n. https://arxiv.org/abs/2605.09489
- Knuth's news page (https://www-cs-faculty.stanford.edu/~knuth/news.html) records several items:
  - a "Help, I'm drowning!" notice about incoming mail volume;
  - the 2026 Christmas lecture **"Claude and The Art of Computer Programming"**, Thursday 3 Dec 2026, 5pm PST, NVIDIA Auditorium;
  - progress on a Dijkstra problem by Keston Aquino-Michaels using SMT, Mathlib and LLMs (https://github.com/no-way-labs/minimum-state-product);
  - a bug in a program of Knuth's ("spider" program) found with Claude's help;
  - GPT-5.4 improvements to the "Signed Skeletons" note;
  - a plea for readers to confirm that specific exercises are 100% correct, e.g. MPR-28/29, MPR-59 (four functions theorem), MPR-61 (FKG inequality), and 7.2.2.2-6, -212, -356 (Clique Local Lemma) and -518. Reports go to taocp@cs.stanford.edu.
  
  **These exercises are natural early targets for Lean verification.**
- **Moratorium on error reports** (https://www-cs-faculty.stanford.edu/~knuth/moratorium.html): reports submitted after 25 Nov 2026 will not be read until updated errata are posted. The "Books for which errata are now welcome" list is currently empty. Secondary coverage: https://dev.to/axrisi/knuths-moratorium-on-error-reports-what-his-page-says-why-repeats-cost-time-and-what-curl-and-2p9a
- The TAOCP home page (https://www-cs-faculty.stanford.edu/~knuth/taocp.html) records several relevant points:
  - rewards of $2.56 per error and $0.32 per valuable suggestion;
  - pre-fascicles 8a (Hamiltonian paths and cycles) and 9b (puzzles) offered for alpha testing;
  - MMIX replacing MIX in future editions;
  - Martin Ruckert's *MMIX Supplement*, which already rewrites the Vol. 1-3 MIX programs in MMIX.

### 1.2 Isabelle/HOL (AFP)

The AFP has the densest coverage of Knuth-adjacent material. It is all scattered by topic, though, and none of it is organized around TAOCP.

- **Knuth-Morris-Pratt:**
  - Hellauer & Lammich (2017), via the Refinement Framework and Sepref, down to imperative code: https://www.isa-afp.org/entries/Knuth_Morris_Pratt.html
  - Paulson's independent version (2023): https://isa-afp.org/entries/KnuthMorrisPratt.html
- **Algorithms topic** (57 entries at time of check): https://www.isa-afp.org/topics/computer-science/algorithms/
  - Recent entries: Aho-Corasick and LexBFS (2026), Burrows-Wheeler (2025), suffix arrays, Karatsuba, Alpha-Beta pruning (2024).
  - **Combinatorial Enumeration Algorithms** (Hofmeier & Karayel, 2022) covers generation of sequences, permutations, subsets, compositions, partitions, derangements and trees, which is close to TAOCP 7.2.1.
  - Also: median-of-medians, QuickSort comparison counts, the comparison-sort lower bound, ROBDD algorithms (2016), Floyd's tortoise-and-hare (2015), selection and heap sort, efficient mergesort, and verified SAT solvers (2008).
- **Data structures topic** (76 entries): https://www.isa-afp.org/topics/computer-science/data-structures/
  - van Emde Boas trees, B-trees, skip lists, treaps, randomized BSTs.
  - **Optimal BSTs** (Nipkow & Somogyi 2018, following Knuth 1971, Yao and Mehlhorn): https://www.isa-afp.org/entries/Optimal_BST.html
  - Pairing, skew and binomial heaps; splay trees; "Amortized Complexity Verified"; Huffman; AVL; finger trees; union-find.
- **Randomized algorithms** (https://www.isa-afp.org/topics/computer-science/algorithms/randomized/): simple tabulation hashing 3-independence (2026), CVM distinct-elements (2025), universal hash families, Fisher-Yates shuffle (2016), probabilistic primality testing, random BSTs, list update.
- **Mathematical algorithms** (https://www.isa-afp.org/topics/computer-science/algorithms/mathematical/): Schönhage-Strassen, Karatsuba, Gray codes, NTT, LLL, FFT.
- **Combinatorics** (https://www.isa-afp.org/topics/mathematics/combinatorics/): the Twelvefold Way, Catalan numbers, Bell numbers / Spivey's identity, set and number partitions, derangements, discrete summation, Latin squares, the Lovász Local Lemma, Boustrophedon/Entringer, Rogers-Ramanujan, tree enumeration, Hall's theorem.
- **Asymptotics infrastructure (Manuel Eberl)** matters for TAOCP's heavy use of O-notation and asymptotic expansions:
  - Landau symbols: https://isa-afp.org/entries/Landau_Symbols.html
  - Akra-Bazzi: https://isa-afp.org/entries/Akra_Bazzi.html
  - **Euler-MacLaurin** (2017): https://isa-afp.org/entries/Euler_MacLaurin.html
  - The `real_asymp` decision procedure: http://cl-informatik.uibk.ac.at/users/meberl//formalisations.html
- **Knuth-Bendix order** (Sternagel & Thiemann 2020): https://www.isa-afp.org/entries/Knuth_Bendix_Order.html
- **Amortized analysis:**
  - Nipkow, "Amortized Complexity Verified": https://www21.in.tum.de/~nipkow/pubs/itp15.pdf
  - Theses on binomial and Fibonacci heaps: https://ulb-dok.uibk.ac.at/download/pdf/9740519.pdf and https://mediatum.ub.tum.de/doc/1595566/1595566.pdf
- **Books and surveys:**
  - *Functional Algorithms, Verified!* (Nipkow et al., free PDF): https://functional-algorithms-verified.org
  - "Verified Textbook Algorithms" survey (ATVA 2020): https://link.springer.com/chapter/10.1007/978-3-030-59152-6_2
- **Not found in the AFP** (searched topic pages and titles): Dancing Links / Algorithm X, the 0-1 principle for sorting networks, Lamé's theorem (worst case of Euclid), and the spectral test for LCGs. Treat these as **not found / unverified absence**.

### 1.3 Coq/Rocq, Why3, ACL2, others

- **Laurent Théry:**
  - Knuth's prime-generation program (TAOCP Vol. 1, Program 1.3.2P) proved correct via Bertrand's postulate (TPHOLs 2003): https://github.com/rocq-community/bertrand and https://www-sop.inria.fr/marelle/Laurent.Thery/coq.html (which also lists Huffman coding).
  - Sorting networks in Coq/SSReflect, including the 0-1 principle and Knuth's odd-even exchange networks: https://arxiv.org/abs/2203.01579
- **Why3 "TAOCP" gallery:** inverse of a permutation in place (Algorithm 1.3.3I), Knuth's prime numbers, tortoise-and-hare. https://toccata.gitlabpages.inria.fr/toccata/gallery/taocp.en.html
- **J.-C. Filliâtre, "Formal Verification of MIX Programs":** `demixify` translates annotated MIX into the Why intermediate language. This is the only work found that verifies TAOCP *machine code* as written. https://usr.lmf.cnrs.fr/~jcf/publis/verifmix.pdf
- **ACL2:** David Hardin verified a Rust implementation of Knuth's Dancing Links (DLX) through RAC/ACL2 (EPTCS 393, 2023). https://arxiv.org/abs/2311.08862
- **Older or small repos:**
  - `pirapira/taocp_in_coq` (2013, small): https://github.com/pirapira/taocp_in_coq
  - `AlainLich/BitHack-SMT-Coq` (bit tricks, 7.1.3 flavor): https://github.com/AlainLich/BitHack-SMT-Coq
- **VeGo** (a Go verifier, arXiv 2608.22630). A search snippet claimed it covers "16 TAOCP algorithms", but the abstract I read does not mention TAOCP. **unverified**.

### 1.4 Lean 4 work touching TAOCP

- **`exaspec/leanexe`** (Apache-2.0, created May 2026): a verified compiler from a first-order Lean subset to Wasm, C and AArch64. https://github.com/exaspec/leanexe
  - Its `Library` has roughly 78 files whose doc comments cite TAOCP, e.g. Shellsort as "Algorithm D of TAOCP §5.2.1", straight insertion, radix sort, union-find, AVL, heapsort, topological sort, next-permutation, LCG and Miller-Rabin.
  - This is the closest thing to a Lean "TAOCP algorithms" library, but it is organized around the compiler, not around the book.
- **`facebookresearch/atlas-lean`** (ATLAS v2 / AutoformBot, Lean v4.36.0, Apache-2.0): has `CSLibExt/Algorithms/Lean/SortingNetworks` (bubble, odd-even, bitonic, odd-even depth). https://github.com/facebookresearch/atlas-lean
- **`alok/knuth-mmix`** (MIT): a BitVec-backed MMIX subset assembler and executor in Lean, with **no proofs**. https://github.com/alok/knuth-mmix
- Lean core `List.mergeSort` is proved to be a stable sorted permutation (`sorted_mergeSort`, `mergeSort_perm`, `mergeSort_zipIdx`). https://lean-lang.org/doc/api/Init/Data/List/Sort/Lemmas.html
- **No Lean TAOCP benchmark and no Lean *Concrete Mathematics* corpus exists.** Searches of GitHub code (`gh search code --language Lean`) and the web found only incidental citations (e.g. a statistics repo citing *Concrete Mathematics*).

### 1.5 Informal TAOCP solution repositories (non-formal, for context)

| Repo | License | Notes |
|---|---|---|
| QuantamHD TAOCP solutions | MIT | worked answers |
| dkettlestrings TAOCP | GPL-3.0 | worked answers |
| theartofcomputerprogramming/exercises | MIT | worked answers |
| little-book-of/taocp-solutions | CC BY-NC-SA 4.0 | non-commercial |
| Schinkenkoenig/taocp | none | cites exercise numbers only, does not copy statements |
| LACSRG/TAOCP, ricbit/taocp | various | programs/notes |

(Repo licenses were read from GitHub metadata during research. Individual URLs follow the `github.com/<owner>/<repo>` pattern.) None of these is machine-checked. The user's own Go `taocp-solver` (https://pkg.go.dev/github.com/tamnd/taocp-solver) belongs to the same informal or computational category.

### 1.6 Mathlib coverage relevant to TAOCP Vol. 1 Ch. 1 and *Concrete Mathematics*

Checked on master:
- `Mathlib/Combinatorics/Enumerative/` has Bell, `Catalan/` (Basic, Tree), Composition, DoubleCounting, DyckWord, IncidenceAlgebra, InclusionExclusion, `Partition/` (GenFun, Glaisher, YoungDiagram), Pentagonal, Schroder and **Stirling**.
  - `Stirling.lean` defines `Nat.stirlingFirst` and `Nat.stirlingSecond`, with `pow_eq_sum_stirlingSecond_mul_descFactorial`.
  - Browse: https://github.com/leanprover-community/mathlib4/tree/master/Mathlib/Combinatorics/Enumerative
- `Mathlib/RingTheory/PowerSeries/` has Catalan, Schroder, WellKnown, Exp, Log, Substitution, Binomial, Derivative and Inverse, which gives formal power series for generating-function arguments. https://github.com/leanprover-community/mathlib4/tree/master/Mathlib/RingTheory/PowerSeries
- `Mathlib/NumberTheory/Harmonic/` has Defs, Bounds, EulerMascheroni and ZetaAsymp; harmonic numbers H_n are central to TAOCP 1.2.7. https://github.com/leanprover-community/mathlib4/tree/master/Mathlib/NumberTheory/Harmonic
- `Mathlib/NumberTheory/Bernoulli.lean` and `BernoulliPolynomials.lean` exist, and so do `Data/Nat/Fib` and `Analysis/SpecialFunctions/Stirling.lean`.
- `Mathlib/Analysis/Asymptotics/` has big-O/little-o (`Defs`), Theta, AsymptoticEquivalent, SuperpolynomialDecay and ExpGrowth.
- `Mathlib/Probability/` has PMF, standard distributions, martingales, the strong law, a CLT, independence and binomial random graphs.
- **Gaps:**
  - No `Mathlib/NumberTheory/EulerMaclaurin.lean` (404). An Euler-Maclaurin development exists outside Mathlib: https://github.com/WikdSolvemProbler/Euler-Maclaurin (referenced from a `girving/interval` PR, Oct 2026; **unverified** maturity).
  - No analytic combinatorics (Flajolet-Sedgewick singularity analysis or saddle point) was found in any prover.
  - These gaps matter most for TAOCP 1.2.11 (asymptotic representations) and the analysis of algorithms throughout Vols. 1-3.
- **Size:**
  - Mathlib stats page: 142,410 definitions, 297,400 theorems, 772 contributors (no date shown on the page). https://mathlib.org/mathlib_stats.html
  - Math Inc describes Mathlib as roughly 2M lines and 350k theorems plus definitions (vendor-reported). https://www.math.inc/gauss

---

## 2. MIX/MMIX semantics and Lean 4 verification tooling (late 2026)

### 2.1 MIX / MMIX

- **No full formal semantics of MIX or MMIX was found in Lean, Isabelle, Coq, HOL4 or ACL2.**
  - The only formal MIX work is Filliâtre's verification-condition approach above (https://usr.lmf.cnrs.fr/~jcf/publis/verifmix.pdf).
  - The only Lean MMIX code is `alok/knuth-mmix`, which is unverified (https://github.com/alok/knuth-mmix).
- **The reference is MMIXware**, Knuth's literate CWEB implementation (simulator `mmix-sim`, assembler `mmixal`, pipeline `mmmix`).
  - Its license allows copying but forbids distributing modified versions except via change files (see §5). **A Lean MMIX semantics should therefore be written from the published specification (the MMIX fascicle, Vol. 1 Fascicle 1), not translated from MMIXware source.**
- Analogues for ISA semantics in Lean or other provers:
  - Sail RISC-V translated to Lean (Nethermind): https://github.com/NethermindEth/sail-riscv-lean
  - Metamath Zero's x86 model: https://arxiv.org/pdf/1907.01283
  - Both show the pattern "machine state as a structure + step function + BitVec arithmetic + bv_decide for bit-level lemmas", which fits MMIX (64-bit, 256 registers, simple load/store) well.
- Knuth's TAOCP page says MMIX will replace MIX in future editions (https://www-cs-faculty.stanford.edu/~knuth/taocp.html). Ruckert's MMIX Supplement already gives MMIX versions of the Vol. 1-3 programs (cited on the same page).

### 2.2 Lean 4 program-verification stack

The latest Lean release is **v4.36.0, 16 Nov 2026**, as shown by the Lean Wikipedia infobox (https://en.wikipedia.org/wiki/Lean_(proof_assistant)) and the ATLAS repo badge.

| Tool | What it gives a TAOCP project | Source |
|---|---|---|
| `mvcgen` / `Std.Do` | Hoare-style VC generation for monadic Lean programs (`Id`, `StateM`, `ExceptT`, loops via `for`/`while` with invariants). Previewed in v4.22. v4.31 (Jun 2026) added the experimental `mvcgen'`, SymM-based and reported 100x+ faster on some benchmarks, and generalized assertions to complete lattices. v4.32 added `mvcgen' until`. | https://lean-lang.org/doc/tutorials/latest/mvcgen/ ; https://lean-lang.org/doc/reference/latest/The--mvcgen--tactic/Overview/ ; https://lean-lang.org/doc/reference/latest/releases/v4.31.0/ |
| `grind` | SMT-style saturation tactic (congruence closure, E-matching, cutsat linear integer arithmetic, Gröbner bases); about 40k lines. Shipped in v4.22.0 (2025-08-14). | https://lean-lang.org/doc/reference/latest/releases/v4.22.0/ ; https://link.springer.com/content/pdf/10.1007/978-3-032-32589-1_7.pdf |
| `bv_decide` (LeanSAT) | Bit-blasting to CaDiCaL with a **verified LRAT checker** in core. Ideal for 7.1.3 bitwise tricks and MMIX arithmetic. | https://dl.acm.org/doi/10.1145/3763167 ; https://github.com/leanprover/leansat (archived, merged into core) |
| LRAT-Catcher | Fuzzing and testing of LRAT checkers (arXiv 2607.00815). | https://arxiv.org/abs/2607.00815 (abstract-level, **unverified** details) |
| Loom / Velvet | Foundational multi-modal verifier framework (Loom, ACM 10.1145/3776719) and a Dafny-like verifier built on it (Velvet, CAV 2026). Related AI-for-verification work: LeetProof (arXiv 2604.16584), WybeCoder (arXiv 2603.29088). | https://github.com/verse-lab/loom ; https://github.com/verse-lab/velvet ; https://ilyasergey.net/assets/pdf/papers/velvet-cav26.pdf |
| Aeneas | Rust-to-Lean translation. Used for SymCrypt: 237 KLOC of Lean verifying 16.7 KLOC of Rust. | https://arxiv.org/pdf/2609.15648 ; https://github.com/AeneasVerif/aeneas ; https://www.microsoft.com/en-us/research/blog/verifying-rust-cryptography-in-symcrypt-from-standards-to-code/ |
| Iris-Lean | Port of the Iris separation logic. The core is complete and more than 80% of HeapLang is done; integration with CSLib and Std.Do is planned. Relevant to pointer-heavy Vol. 1 Ch. 2 (linked lists, trees, garbage collection). | https://arxiv.org/abs/2609.24252 ; https://github.com/leanprover-community/iris-lean |
| LeanHammer | Premise selection + ATP + reconstruction hammer. | https://arxiv.org/abs/2506.07477 ; https://github.com/JOSHCLUNE/LeanHammer |
| Duper, lean-auto | Superposition prover; ATP/SMT bridge. | https://github.com/leanprover-community/duper ; https://github.com/leanprover-community/lean-auto |
| Plausible | Property-based testing (QuickCheck-style) to sanity-check statements before proving them. | https://github.com/leanprover-community/plausible |
| SciLean | Numerics in Lean; possibly relevant to Vol. 2 floating point. | https://github.com/lecopivo/SciLean |
| Verso | Lean-native documentation and book authoring (used for the Lean reference manual); Apache-2.0. Natural fit for handbooks. | https://github.com/leanprover/verso |
| LeanArchitect / leanblueprint | `@[blueprint]` attribute that extracts blueprints from Lean (ITP 2026), and the classic LaTeX blueprint. | https://arxiv.org/abs/2601.22554 ; https://github.com/hanwenzhu/LeanArchitect ; https://github.com/PatrickMassot/leanblueprint |

Two industrial precedents for "verification-guided development" in Lean:
- **Cedar** (AWS): 4 bugs were found by proofs and 21 by differential and property testing against the Lean model. https://arxiv.org/html/2407.01688v1 ; https://github.com/cedar-policy
- **SampCert** (AWS): a verified discrete Gaussian sampler of more than 12k lines, deployed in AWS Clean Rooms. https://github.com/leanprover/SampCert ; https://arxiv.org/abs/2412.01671

Third-party SAT certificate checking outside Lean: cake_lpr, a CakeML-verified LPR checker. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7984575/

### 2.3 Cost models and complexity

TAOCP's distinctive feature is **exact operation counts** (e.g. "the running time is 11A + 4B + ... u"), not just big-O.

- **CSLib `TimeM`:**
  - A writer-style monad with `tick`; merge sort is proved within n·⌈log₂ n⌉ comparisons.
  - Known limitations: ticks are placed by hand, and the framework cannot prove lower bounds.
  - Source: https://arxiv.org/abs/2602.04846
- **cslib-frontier** has query-model files such as `Algorithms/Lean/Query/Sort/Merge/CountBound.lean`. Query models (counting oracle calls) are the right way to get comparison lower bounds. https://github.com/cslib-community/cslib-frontier
- Other approaches:
  - `tanaeem-moosa/amort` (instrumented counts and amortized analysis): https://github.com/tanaeem-moosa/amort
  - arXiv 2607.22524, a bit-complexity analysis of Kannan-Bachem Smith normal form in Lean. **unverified** details.
- For MIX/MMIX programs, a machine semantics with a cycle (u for "oops", v for "mems" in MMIX) counter is the faithful option. Knuth's MMIX timing model is specified in the MMIX fascicle.

### 2.4 CSLib

- **What it is.** A Lean 4 library for computer science, positioned as a "Mathlib for CS".
  - Paper (Barrett, Chaudhuri, Montesi, Grundy, Kohli, de Moura, Rademaker, Yingchareonthawornchai): https://arxiv.org/abs/2602.04846
  - Repo (Apache-2.0): https://github.com/leanprover/cslib
- **Scope:** λ-calculus, Turing machines, concurrency, labelled transition systems and bisimulation, Hoare and separation logic, automata, and elementary sorting.
  - It also includes **Boole**, a Strata-based intermediate verification language with `#prove_vcs`.
- **Governance** (https://www.cslib.io/governance/):
  - Human review is mandatory and AI review is advisory only.
  - Steering committee: Barrett, Chaudhuri, Grundy, Kohli, de Moura, and Montesi (lead maintainer).
  - Launched July 2025; presented at Lean Together on 20 Jan 2026.
- **Funding:** the CSLib Initiative is a Renaissance Philanthropy fund with an anchor grant from Coefficient Giving. https://www.renaissancephilanthropy.org/insights/cslib-initiative-qanda
- **cslib-frontier** (formerly complexitylib; Sam Schlesinger; started Mar 2026; Apache-2.0): https://github.com/cslib-community/cslib-frontier
  - Reported scale: about 2.1M lines in 8,469 files, 78,663 theorems, 28,555 definitions, 156 subareas and 2,976 PRs.
  - A results registry links 164 theorems to 130 papers.
  - Policy: **humans own statements, AI writes proofs**, documented in an Operator's Manual.
  - The initiative estimates about $10M of need.
  - Source: Renaissance Philanthropy Q&A of 20 Nov 2026, https://renaissancephilanthropy.substack.com/p/kalils-corner-new-frontiers-for-cslib
  - Repo numbers are as reported there and in the README; **not independently recounted**.

---

## 3. Large AI-driven formalization efforts usable as templates

| Effort | Scale (as reported) | Trust / process features worth copying | Sources |
|---|---|---|---|
| **Anthropic, Fermat's Last Theorem** (4 Sep 2026) | Build of 60,475 modules. The `nanoda` second kernel re-checked 1,052,234 declarations. Secondary reports say about 13M lines in 11 days (**unverified** primary). | Pinned toolchain (Lean 4.33.1, Mathlib v4.33.0). Comparator checks that `Challenge.lean` matches the proved statement. `FinalCheck.lean` uses `#guard_msgs` on `#print axioms`. Bans `axiom`, `sorry`, `native_decide`, `unsafe`, `extern`, `implemented_by`, `partial def` and `#eval` in the proof tree. | https://github.com/anthropics/fermats-last-theorem ; https://thenextweb.com/news/anthropic-claude-fermat-last-theorem-lean-buzzard ; blog https://www.anthropic.com/research/formalizing-fermats-last-theorem (seen via citations only: **unverified**) |
| Buzzard's FLT project (human-led) | Ongoing, target 2029. | Blueprint-driven, crowd-sourced, Mathlib-upstreaming. | https://github.com/ImperialCollegeLondon/FLT |
| **Math Inc, Gauss** | Strong PNT: about 25k lines and more than 1,000 theorems in 3 weeks (Sep 2025). Sphere packing in dimensions 8 and 24: about 200K LOC, reduced from a 450K original (Feb/Mar 2026). Vendor-reported. | Autoformalization agent driven by a human-written blueprint. | https://github.com/math-inc/strongpnt ; https://github.com/math-inc/Sphere-Packing-Lean ; https://www.math.inc/gauss ; https://x.com/mathematics_inc/status/2028542388717986135 ; third-party caveat note https://tomrochette.com/agents/automated-research/math-inc-gauss/ |
| **DeepMind formal-conjectures** | 5,107 statements: 1,909 open, 3,198 solved, 1,250 formally proved. Tags: Textbook 258, Test 2,895, API 679. Erdős: 1,024 files / 3,570 statements. OEIS: 360 files / 2,657 statements. | `@[category research open/solved, textbook, test, API]`, `@[formal_proof using ...]`, `@[AMS n]`, `answer(sorry)` for fill-in-the-blank answers. **Benchmark versions are immutable; misformalization fixes go into vN+1.** Apache-2.0 code / CC-BY content. | https://google-deepmind.github.io/formal-conjectures/ ; arXiv 2605.13171 |
| **Equational Theories Project** (Tao et al.) | 22,028,942 implications settled; 10,657 generating Lean proofs; more than 50 contributors; completed 14 Apr 2025. | Huge auto-generated statement space, mixed ATP and human proofs, a single dashboard. | https://arxiv.org/abs/2512.07087 |
| **Sequencelib** (OEIS in Lean) | About 25,000 sequences via an autoformalization pipeline, plus an OEIS-LT server. | Directly relevant: many TAOCP sequences are in OEIS. | https://arxiv.org/abs/2601.11757 |
| **cslib-frontier** | About 2.1M lines, 78,663 theorems (see §2.4). | Humans own statements, AI writes proofs; results registry. | https://github.com/cslib-community/cslib-frontier |
| **Harmonic Aristotle** | IMO 2025 gold with formal proofs. Erdős #728 (Jan 2026, with GPT-5.2 Pro). | Caveat: on Erdős #124, a typo in the formal statement weakened the target. **Statement auditing matters.** | https://arxiv.org/abs/2510.01346 ; https://arxiv.org/abs/2601.07421 |
| **AxiomProver** | 12/12 Putnam 2025 (8 within the time limit); Lean 4.21; MIT; AXLE engine. | Public per-problem artifacts. | https://github.com/AxiomMath/Putnam2025 ; arXiv 2606.26442 |
| AlphaProof (Nature, Nov 2025) | IMO-level RL prover. | none | https://www.nature.com/articles/s41586-025-09833-y |
| Seed-Prover 1.5 | 581/672 PutnamBench. | none | https://arxiv.org/abs/2512.17260 |
| Aleph Prover | 668/672 PutnamBench at up to $1,400 per problem (avg about $68). | Useful **cost data point** for budgeting hard exercises. | https://arxiv.org/html/2602.24273 ; leaderboard https://trishullab.github.io/PutnamBench/leaderboard.html |
| Goedel-Prover-V2-32B / DeepSeek-Prover-V2 | 88.1% / 82.4% on miniF2F. | Open-weight provers usable for bulk easy exercises. | https://arxiv.org/abs/2508.03613 ; https://arxiv.org/abs/2504.21801 |

Takeaways for scale:
- A strong frontier agent pipeline produced about 25k lines in 3 weeks (Strong PNT, vendor-reported).
- One produced on the order of 10^6 declarations with machine-checked trust boundaries (FLT).
- TAOCP's roughly 4,000+ pages and several thousand exercises, many rated [M20]-[M30] or harder, are within that envelope for statements and easy or medium proofs. Rated [46]-[50] problems are research-level and will mostly stay open; formal-conjectures already handles exactly this distinction.
- The exercise count is from general knowledge of the books; I did not find an exact official count, so **unverified**.

---

## 4. Exercise-level benchmarks and textbook exercise structures

### 4.1 Benchmarks

- **miniF2F**: the standard high-school olympiad benchmark. A critique shows substantive misformalizations (miniF2F-v2): https://arxiv.org/abs/2511.03108
- **PutnamBench**: 672 problems with a public leaderboard. https://trishullab.github.io/PutnamBench/leaderboard.html
- **CombiBench**: 100 combinatorics problems, 42 of them from Brualdi's textbook. 45% are fill-in-the-blank, and known formalization issues exist. It is the nearest analogue to TAOCP's combinatorial exercises. https://arxiv.org/abs/2505.03171
- **MathOlympiadBench**: 360 problems. https://huggingface.co/datasets/Goedel-LM/MathOlympiadBench
- **Compfiles**: a competition-problem library in Lean; some solutions are co-authored by Kimi K3. https://github.com/dwrensha/compfiles
- **formal-conjectures** `textbook` category: 258 statements (see §3).
- **TheoremBench**: arXiv 2606.09450 (abstract-level, **unverified** details).
- **Lean-GAP**: 430 of 1,966 Dummit & Foote exercises formalized. https://arxiv.org/abs/2606.02588
- **There is no TAOCP benchmark and no Concrete Mathematics benchmark in any prover.** A TAOCP exercise suite would be new, and distinctive for three reasons:
  1. it is heavily algorithmic and needs program semantics, not just mathematics;
  2. Knuth's difficulty ratings (00-50, with M and HM tags) give graded difficulty out of the box;
  3. many answers are explicit closed forms, which suits `answer(sorry)`.

### 4.2 How textbook companion projects structure exercises

- **Tao, *Analysis I* Lean companion**: https://github.com/teorth/analysis ; announcement https://terrytao.wordpress.com/2025/05/31/a-lean-companion-to-analysis-i/
  - One Lean file per book section.
  - Definitions follow the book, with a later bridge to Mathlib equivalents.
  - Exercises are stated as `sorry` with `/-- Exercise X.Y.Z -/` docstrings.
  - **Solutions are deliberately not in the main repo.**
- **Axler, *Linear Algebra Done Right* companion**: exercises left as `sorry`. https://github.com/rkirov/linear-algebra-done-right-lean
- **Rudin exercises**: 286 resolutions, with 11 statements found false and corrected. This is direct evidence that **formalization finds errors in textbook exercises**. https://github.com/narumiruna/lean-proofs ; see also https://github.com/derekblair/rudin-lean
- **Mathematics in Lean**: source files carry markup (`TEXT:`, `QUOTE:`, `SOLUTIONS:`) from which separate exercise and solution files are generated. https://github.com/avigad/mathematics_in_lean_source
- **formal-conjectures**: attribute-based categories plus `answer(sorry)` for problems whose answer is a value, and immutable versioning (see §3).
- **LeanArchitect / blueprints**: a dependency graph from statements to proofs, rendered to the web (see §2.2).

---

## 5. Licensing and copyright

- **US law, ideas vs. expression:** 17 U.S.C. §102(b) excludes "any idea, procedure, process, system, method of operation, concept, principle, or discovery" from copyright. The Copyright Office states that mathematical principles, formulas, algorithms and the like are not copyrightable, while their particular textual or code expression is.
  - Circular 31: https://www.copyright.gov/circs/circ31.pdf
  - Compendium (Third) §313.3(A): https://www.copyright.gov/comp3/docs/compendium-12-22-14.pdf
- **TAOCP books:** the publisher notice is "Copyright © ... Pearson Education, Inc. All rights reserved. ... permission must be obtained from the publisher prior to any prohibited reproduction ...".
  - Example: InformIT sample of Vol. 4 Fascicle 6, https://www.informit.com/content/images/9780134397603/samplepages/9780134397603.pdf
  - Also the Vol. 4 Fascicle 7 sample, https://ptgmedia.pearsoncmg.com/images/9780135328248/samplepages/9780135328248_Sample.pdf
- **Knuth's own policy:** I found no explicit statement from Knuth or Pearson about reproducing exercises or answers in derivative works. His FAQ (https://www-cs-faculty.stanford.edu/~knuth/faq.html) has nothing on copyright, and his programs page (https://www-cs-faculty.stanford.edu/~knuth/programs.html) has no blanket license statement. Treat this as **no permission granted**.
- **MMIXware and Stanford GraphBase:**
  - The license allows copying freely but forbids distributing changed versions, except via CWEB change files or renamed files.
  - SPDX identifier `MMIXware`: https://spdx.org/licenses/MMIXware.html
  - The GraphBase boilerplate uses the same wording: https://ctan.math.illinois.edu/support/graphbase/boilerplate.w
  - Debian-legal treats it as non-free: https://lists.debian.org/debian-legal/2002/03/msg00161.html
  - Consequences: a Lean port that mechanically translates `mmix-sim.w` is arguably a modified version, and the license is GPL- and Apache-incompatible in spirit.
- **Knuth's CWEB programs** (DLX1-6, SSXCC/dancing cells, SAT0-13, BDD14/15, SIMPATH, HAMDANCE, GARSIA-WACHS, RANARRAY, ...) are listed on https://www-cs-faculty.stanford.edu/~knuth/programs.html. Individual files often carry the same boilerplate, e.g. https://cs.stanford.edu/~knuth/programs/ssxcc.w (Pre-Fascicle 7A §7.2.2.3, "dancing cells"). Per-file license text varies; check each one, and mark it **unverified** unless read.
- **Existing companions:**
  - Tao's companion is released by the author of the book, so the case is different.
  - Unofficial TAOCP solution repos use MIT, GPL or CC BY-NC-SA (§1.5), and some (e.g. Schinkenkoenig) deliberately cite only exercise numbers.
- **Lean ecosystem defaults:** Mathlib, CSLib, formal-conjectures (code) and Verso are all Apache-2.0. Upstreaming requires Apache-2.0.

*This is research, not legal advice.*

---

## 6. Implications for the project

### 6.1 Foundations and architecture

1. **Build on Mathlib + CSLib, not a private foundation.**
   - Mathlib already covers most of Vol. 1 §1.2: binomials, Stirling numbers of both kinds, harmonic numbers with Euler-Mascheroni, Fibonacci, Bernoulli, Catalan, formal power series and Landau notation.
   - CSLib provides `TimeM`, query models, Hoare and separation logic, and the community channel for algorithm results.
   - Pin one Lean/Mathlib toolchain (e.g. v4.36.x) per release. Upstream general lemmas to Mathlib and CSLib, and keep TAOCP-specific material in the project repo.
2. **Three semantic layers per algorithm**:
   - (a) a high-level functional Lean spec with exact counts in `TimeM` or query models, matching Knuth's step-level analysis;
   - (b) an imperative or monadic implementation verified with `mvcgen`/`mvcgen'` (or Velvet for Dafny-style loops);
   - (c) **optionally** the MMIX program, against a project-owned MMIX semantics.
   
   Do (a) and (b) first. TAOCP's math and analysis are the bulk of the value; machine-level proofs are expensive and new.
3. **MMIX semantics:**
   - Write them from scratch from the published MMIX specification, using `BitVec 64`, a structure for machine state and a step function, with `bv_decide` for arithmetic lemmas.
   - Follow the sail-riscv-lean pattern.
   - Do not translate MMIXware (license, §5). Cross-test against the unmodified MMIXware simulator as a black-box oracle (differential testing, as Cedar did).
   - Defer MIX, or treat it as a thin layer, because Knuth is migrating to MMIX.
4. **Fill the asymptotics gap early.** Euler-Maclaurin, asymptotic expansions with explicit error terms, and basic singularity analysis are prerequisites for TAOCP 1.2.11 and for most "average case" analyses in Vols. 1-3. Port ideas from Eberl's Isabelle entries (Euler_MacLaurin, Landau_Symbols, real_asymp) and coordinate with the external Euler-Maclaurin Lean work so it is not duplicated.

### 6.2 Statements, exercises, trust

5. **Adopt the formal-conjectures statement discipline.**
   - Give each exercise attributes for TAOCP identifier (e.g. `taocp "1.2.4-35"`), Knuth rating (`rating 25`, flags `M`/`HM`/`▶`), status (`proved`/`open`/`refuted`/`misformalized`) and edition/printing.
   - Use `answer(sorry)` for closed-form answers.
   - **Freeze released statement sets (vN) and fix misformalizations only in vN+1.** That keeps a usable benchmark.
6. **Use the Tao/MIL layout.**
   - One Lean file per TAOCP section.
   - Exercise statements with `sorry` in a "statements" package.
   - Proofs in a separate package or branch, generated from a single source with MIL-style markup, so the statement set can serve as a clean benchmark.
7. **Trust boundary like FLT and KnuthClaudeLean.**
   - Keep a human-reviewed `Challenge`/statements layer and a machine-checked proof layer.
   - In CI: `comparator` (statement equality), `#guard_msgs` on `#print axioms` (only `propext`, `Quot.sound`, `Classical.choice`), and a ban list (`sorry`, `axiom`, `native_decide`, `implemented_by`, `extern`, `unsafe`, `partial def` in proofs).
   - Run an independent second kernel (`nanoda`) on releases.
   - Follow CSLib and cslib-frontier: **humans own and review statements, AI writes proofs.** The Aristotle Erdős #124 incident shows why.
8. **Statement auditing is the bottleneck, not proving.** Budget human review per statement. Use Plausible and `#eval`/`decide` on small instances to catch false statements before proof attempts, and cross-check numeric sequences against OEIS and Sequencelib.
9. **Errata handling.**
   - Expect the Rudin precedent (11 of 286 statements wrong) to repeat: some TAOCP exercises or answers will be found wrong.
   - Check against Knuth's posted errata first, and record findings in the repo.
   - **Respect the moratorium** (no reports after 25 Nov 2026 until new errata appear): queue findings, deduplicate them against errata, and submit in batches only once Knuth reopens.
   - Exception: the specific exercises Knuth publicly asked readers to confirm (MPR-28/29, -59, -61; 7.2.2.2-6, -212, -356, -518). Formal proofs of these are high-value and fit an explicit request. Check his news page for current status before sending anything.

### 6.3 Copyright-safe content policy

10. **Never copy Knuth's text.**
    - Statements are Lean formalizations, which express the mathematical idea, plus a short original paraphrase and a citation (volume, section, exercise number, rating). No reproduced exercise wording, answer text, figures or MIX/MMIX listings.
    - Handbooks are original prose that explains the formal development and cites TAOCP by section.
    - Algorithms themselves (e.g. "Algorithm 5.2.1D") can be implemented freely (§102(b)). Name and cite them; do not copy the step-by-step English.
    - License the original Lean as Apache-2.0 for Mathlib/CSLib compatibility. Handbooks could be CC-BY-4.0.
    - Consider asking Knuth/Pearson for permission to quote exercise statements. Until that is granted, assume no permission.

### 6.4 AI pipeline

11. **Pipeline template:**
    - Blueprint (LeanArchitect `@[blueprint]`) per section;
    - human-approved statements;
    - an agent proving loop (frontier model plus `lean4-skills`-style tooling, `grind`, LeanHammer, `bv_decide`, Duper);
    - comparator-gated merge.
    
    Route easy and numeric exercises ([00]-[20], `decide`-able instances) to cheap open provers first (Goedel-Prover-V2, DeepSeek-Prover-V2), and escalate to frontier agents.
12. **Budgeting.** Use the Aleph data point (average about $68, up to $1,400 per Putnam-level problem) and Gauss throughput (about 25k lines in 3 weeks) as rough envelopes. Rated [40]+ exercises should go into an `open` category rather than burning budget.

### 6.5 Prioritization

13. **Phase 1: Vol. 1 Ch. 1 mathematics** (1.2.1-1.2.11: induction, sums, binomials, harmonic and Fibonacci numbers, generating functions, asymptotics), plus *Concrete Mathematics*-style identities. These need the least new infrastructure and have the strongest Mathlib coverage.
14. **Phase 2: functional algorithm correctness and exact counts** for Vol. 3 sorting and searching. Reuse the AFP ideas (optimal BSTs, sorting networks, median-of-medians), Théry's 0-1 principle, core `List.mergeSort` lemmas and the CSLib sorting library.
15. **Phase 3: Vol. 4 combinatorial algorithms.**
    - 7.1.3 bitwise tricks via `bv_decide`.
    - 7.2.1 generation algorithms, with AFP "Combinatorial Enumeration Algorithms" as the model.
    - 7.2.2 backtracking, Dancing Links and SAT, with LRAT certificates for SAT-based claims.
    - Kim Morrison's Claude's Cycles formalization is a ready-made first Vol. 4 artifact pattern.
16. **Phase 4: MMIX semantics and selected program-level proofs** (Ruckert's MMIX Supplement can guide which programs; code must be original).
17. **Handbooks in Verso** (Lean-native, Apache-2.0, executable examples), with links into the blueprint graph.

### 6.6 Open risks

- No asymptotics or analytic-combinatorics library in Lean; this is a large, uncosted dependency.
- Exact operation-count proofs (Knuth's A, B, C… frequency variables) have no established Lean methodology beyond `TimeM` and manual ticks.
- The copyright position on paraphrased exercise statements is untested; there is no permission from Pearson or Knuth.
- The Lean toolchain churns (v4.22→v4.36 in about 15 months). Pinning and periodic migrations are mandatory.
- A Vol. 4B+ moving target: Knuth keeps issuing pre-fascicles. Version statements by printing or fascicle date.

---

## Appendix: items marked unverified

- Anthropic FLT blog post and the "13M lines, 11 days" figures (seen via secondary sources only).
- VeGo's "16 TAOCP algorithms" claim.
- `yooeonwoo/claudes-cycles-even-lean` contents; LEAP (arXiv 2606.03303) details; TheoremBench details; LRAT-Catcher details; arXiv 2607.22524 details.
- Maturity of the external Euler-Maclaurin Lean development.
- The total number of TAOCP exercises (no official count found).
- The absence of Dancing Links, the sorting-network 0-1 principle, Lamé's theorem and the spectral test from the AFP (based on topic and title searches only).
- cslib-frontier and Mathlib statistics, which are taken from project pages and were not recounted.
