# 13. The computation lab

TAOCP is a book about computation, and many of its exercises ask for a number that a computer finds: the count of some objects for $n \le 20$, the best sorting network for 10 elements, the period of a generator, the number of solutions of a puzzle. Knuth found many of these numbers with his own programs. The lab does four jobs:
- **Oracles.** It runs the MIX and MMIX simulators and the reference programs against which the Lean machine models and the Lean algorithms are tested (differential testing, 06.5).
- **Fidelity data.** It gives the F2 runs of the fidelity battery (06.6): the small cases of each statement, computed by an independent brute force.
- **Certificates.** It finds the objects and the counts that K8 exercises ask for, and it writes them as certificates that Lean checks (13.5).
- **Handbook data.** It gives the handbook its tables, its traces and the plots of 12.4.

Its results are data, not proofs. A result becomes a theorem only when Lean checks it, by kernel computation or through a certificate.

## 13.1 Tools

| Tool | Use | Licence and rule |
|---|---|---|
| MMIXware (`mmix`, `mmixal`) | the oracle for the Lean MMIX semantics and for the MMIX programs of the book | Knuth's licence allows copies, not changed versions (research/sources/A, 5). The lab uses the unchanged release, pinned by its version and hash. The Lean semantics is written from the published specification (the MMIX fascicle), not from MMIXware's code. |
| A MIX simulator | the oracle for the Lean MIX model | a free simulator with a clear licence (GNU MDK is the first candidate [U]); its version pinned; differences from the book's definition of MIX recorded in `lab/mix-notes.md` |
| Knuth's CWEB programs | reference counts for Volume 4 (dancing links, SAT solvers, BDD programs) | run unchanged; the licence of each file checked before use [U]; the output is data, never code in the Lean tree |
| CaDiCaL, Kissat | SAT solving for K8 exercises and for searches | MIT; proofs in DRAT or LRAT |
| `drat-trim`, `cake_lpr` | proof checking outside Lean; `cake_lpr` is verified in CakeML | used as a second check next to the Lean LRAT checker (06.7) |
| SageMath, PARI/GP, FLINT | number theory, polynomial factoring, exact arithmetic for Volume 2 | GPL; data only |
| Python with `sympy` | brute-force references of the `tester` role (10.3) | the tester writes them; they run in the container |
| `taocp-lab` (Rust or C) | project code for the inner loops: enumerations, exhaustive searches, step counts of algorithms on random inputs | written by the project, in `taocp-agent/lab/` |
| Lean | checks certificates and runs `decide` | |

## 13.2 Data sources

| Source | Use | Rule |
|---|---|---|
| OEIS | F7 cross-checks of sequences; the `linker` role links each sequence | data under CC BY-SA; the link records the A-number and the date |
| Sequencelib (OEIS in Lean, research/sources/A, 3) | Lean definitions of the same sequences, for F7 bridge theorems | used where its licence and pin fit |
| Knuth's errata files and the published answers | F3 comparisons; 07.3 pins | private copy in `tamnd/taocp-book` |
| Sorting network records | the optimal sizes and depths for small $n$, for 5.3.4 | the literature, with the papers that prove optimality by computer |
| The Stanford GraphBase | the graphs of Volume 4 examples | run unchanged; outputs as data |

## 13.3 Specs and runs

A lab job is a spec file in `tamnd/taocp/lab/specs/<name>.yaml`:

```yaml
name: s5-3-4-network-size-n9
question: For n = 9, list a sorting network with the least number of comparators known, and check that it sorts all 2^9 inputs of zeros and ones.
tool: taocp-lab
inputs: { n: 9 }
outputs: [the network as a list of comparator pairs, the 0-1 check result, a certificate file for Lean]
node: TA...                 # the exercise or theorem node this run supports
limit: { core_hours: 1 }
```

`taocp lab run` runs it in a container with pinned images and no network. It writes `lab/runs/<id>/` with the spec hash, the image digests, the seed, the time, the outputs, the certificates and a short summary. A run is reproducible from its record. A run that changes a number in the handbook or on the site makes the builder fail until a person accepts the new number.

## 13.4 The first experiments

| Id | Question | Route | Why it matters |
|---|---|---|---|
| E1 | The MIX simulator against the Lean MIX model: random programs and the programs of Chapter 1, step by step, all registers and memory compared | R3 | the machine model is right before any program proof (06.5) |
| E2 | The same for MMIX against MMIXware, instruction by instruction, with the $\mu$ and $\upsilon$ counts | R3 | the same for MMIX |
| E3 | F2 for Target T: the small cases of every K1 to K4 exercise of Section 1.2, with the tester's brute force | R1 | the fidelity data of the first pilot |
| E4 | Step counts of the algorithms of 1.1, 1.2.10, 5.2.1 to 5.2.4 and 6.2.1 on random inputs, against the exact means and variances of their Lean theorems | R2, R4 | an early check that the cost statements are right |
| E5 | The bit tricks of 7.1.3: every identity checked on all 16-bit inputs and on random 64-bit inputs before `bv_decide` | R7 | cheap F2 for the second pilot |
| E6 | Sorting and merging networks of 5.3.4 for small $n$: the 0-1 check, and the known optimal sizes as certificates | R6, R8 | the first certificates of R8 |
| E7 | Volume 2 numbers: spectral test values of the generators of 3.3.4, periods of the generators of 3.2, the tables of 4.5 and 4.6 | R5 | F2 and F3 for Volume 2 |
| E8 | Volume 4 counts: the counts of 7.2.1 objects for small $n$, exact covers of 7.2.2.1 puzzles, BDD sizes of 7.1.4 | R7, R8 | the K8 exercises of Volume 4 |
| E9 | SAT instances of 7.2.2.2: the unsatisfiable ones with LRAT proofs, checked by Lean and by `cake_lpr` | R8 | the trust model of 06.7 for large certificates |
| E10 | The exercises Knuth asked readers to confirm (07.6, about 35 exercises from MPR-28 to 7.2.2.3-484): brute force and SAT checks of their finite parts, beside the Lean proofs | R1, R7 | a direct service to the book; early targets for the `prover` |

## 13.5 Certificates: from computation to Lean

A K8 exercise asks for a fact that only a computation shows. The rule of 06.7 holds: kernel computation first, a certificate with a checker written in Lean next, compiled evaluation last.

- **Witnesses.** "There is an object with property $P$" needs only the object. Lean checks $P$ of it by `decide` or by a short proof.
- **Counts.** "There are exactly $N$ objects" needs an enumeration that Lean can trust. For small $N$, `decide` on a `Finset` filter. For larger $N$, a recursive count with a proved correct enumerator, evaluated by `decide` if feasible, by `native_decide` otherwise (status `proved-native`, with the recount by an independent program in the lab record).
- **Nonexistence.** "No object of size $n$ has property $P$" becomes a SAT instance with a proved encoding theorem, and its LRAT proof is checked by the verified LRAT checker in Lean. The instance and the proof are in `Certificate/` with their hashes.
- **Optimality of networks.** A lower bound on the size of a sorting network for small $n$ is a large search. The lab uses the published method with its certificates, where they exist [U], and the node is `proved-native` or `proved-mod` until a Lean check of the certificate fits the build budget.
- **Asymptotic constants.** A numerical value such as a constant in an HM exercise is checked by interval arithmetic in Lean to the printed digits.

The `refuter` role turns a lab counterexample into a Lean theorem that refutes a node (10.3). An erratum found this way follows 14.4.

## 13.6 Machine time

| Experiment | Estimate | Machine |
|---|---|---|
| E1, E2 | under 50 core hours each, then nightly in CI | the lab machine |
| E3, E5 | under 20 core hours | the lab machine |
| E4, E7 | under 100 core hours | the lab machine |
| E6, E8 | 10 to 1,000 core hours, by the size of the cases [U] | the lab machine, then rented time after a measurement |
| E9 | by instance; large proofs need a machine with 256 GB of memory [U] | rented time |
| Lean certificate checks | the `heavy` workflow (09.4) | CI |

The lab machine has 32 cores, as in the sibling projects. Each spec has a core hour limit, and `taocp lab run` stops at the limit.

## 13.7 The benchmark

The problem files are a benchmark: a TAOCP exercise set in Lean, graded by Knuth's ratings, with algorithms and programs, which no prover has yet (research/sources/A, 4.1). `taocp bench export -milestone Sn` writes a release:
- the problem files of the nodes that are `faithful` at that milestone, with their tags, ratings, markers and kinds;
- the axioms allowed and the comparator config;
- no solutions for the problems that the project marks as held out (Q-12), so that the set stays useful to measure provers;
- a version number. **A released version is never changed.** A fixed statement goes into the next version, with a note, as in DeepMind's formal-conjectures.

The benchmark has only the project's own Lean text and summaries, so it has no text of the book (14.6).

## 13.8 What the lab does not do

- It does not decide that a statement is true. A number that the lab computed and Lean did not check is `claimed` data, never a status.
- It does not translate MMIXware or Knuth's CWEB programs into Lean. Their outputs are data. The Lean code is the project's own.
- It does not send an erratum. A lab mismatch with Knuth's answer is an `erratum-candidate` until Lean proves it (14.4).
