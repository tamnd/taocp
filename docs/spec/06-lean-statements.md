# 06. The Lean statements and how to trust them

The project has one hard problem: to write about 6,000 Lean statements that say what the book says. A proof of a wrong statement is worse than no proof, because the site would show a green mark on it. The kernel checks proofs. Nothing checks statements except the fidelity battery of 6.6 and people. So this document has the most rules of the spec.

The structure:
- 6.1 is the vocabulary: Knuth's notation in Lean.
- 6.2 is the algorithm model.
- 6.3 is the classification of nodes and of exercises into kinds, with the Lean shape of each kind.
- 6.4 is the cost and probability models.
- 6.5 is the MIX and MMIX machines.
- 6.6 is the fidelity battery.
- 6.7 is the policy for computation inside proofs.
- 6.8 is the file and naming scheme.
- 6.9 ranks the risks of misformalization.
- 6.10 gives worked examples.

## 6.1 The vocabulary

`TAOCP/Notation/` defines Knuth's notation once. Each definition has a docstring with the place in the book where Knuth defines it, and a bridge lemma to the Mathlib object when one exists. A statement file uses this vocabulary and Mathlib, nothing else.

| Knuth | Book | Lean | Note |
|---|---|---|---|
| $\lfloor x \rfloor$, $\lceil x \rceil$ | 1.2.4 | `Int.floor`, `Int.ceil` | Mathlib |
| $x \bmod y$ for real $x, y$ | 1.2.4-(1) | `TAOCP.kmod x y := x - y * ⌊x / y⌋`, with `kmod x 0 = x` | Knuth's convention for $y = 0$ differs from `Int.emod` on negative $y$; bridge lemmas to `Int.emod` and `Int.fmod` |
| $x^{\underline{k}}$, $x^{\overline{k}}$ | 1.2.5, 1.2.6 | `descPochhammer`, `ascPochhammer` evaluated, and `Nat.descFactorial` | negative exponents, where the book uses them, get their own definition |
| $\binom{r}{k}$, real or complex $r$, integer $k$ | 1.2.6-(3) | `TAOCP.binom (r : R) (k : ℤ) : R`, zero for $k < 0$ | bridges to `Nat.choose` and `Ring.choose`; the many identities of 1.2.6 hold for this function, not for `Nat.choose` with truncated subtraction |
| $[P]$ | 1.2.3 | `TAOCP.iverson P := if P then 1 else 0` | decidable `P` |
| $\sum_{R(j)} a_j$ | 1.2.3 | `finsum` with a finite support hypothesis, or `Finset.sum` over an explicit `Finset` | Knuth sums over infinite index sets with finite support; the statement says which |
| ${n \brack k}$, ${n \brace k}$ | 1.2.6 | `TAOCP.stirling1`, `TAOCP.stirling2`, with bridges to Mathlib's versions when present (05.1) | Knuth's first kind is unsigned |
| $H_n$, $H_n^{(r)}$ | 1.2.7 | `harmonic` (Mathlib) and `TAOCP.harmonicPow r n` | |
| $F_n$ | 1.2.8 | `Nat.fib`, and `TAOCP.fibInt` for negative $n$ | |
| $B_n$ | 1.2.11.2 | `bernoulli` (Mathlib) | Knuth uses $B_1 = -\frac12$; Mathlib's `bernoulli` agrees, `bernoulli'` does not |
| $\binom{n}{k}$-style Eulerian numbers $\left\langle {n \atop k} \right\rangle$ | 5.1.3 | `TAOCP.eulerian` | |
| $O$, $\Omega$, $\Theta$ | 1.2.11.1 | `Asymptotics.IsBigO` with an explicit filter; `TAOCP.BigOWith` for Knuth's "$|f| \le M|g|$ for $n \ge n_0$" with explicit constants | Knuth's $O$ is a set; an equation $f = g + O(h)$ becomes `(f - g) =O[atTop] h`; uniformity in a second variable is stated with an explicit `∀` and a uniform constant (risk 7) |
| generating functions | 1.2.9 | `PowerSeries R`; `TAOCP.ogf`, `TAOCP.egf` from a sequence | formal by default; an analytic statement says so and uses `HasFPowerSeriesOnBall` |
| random permutation, random input | 1.2.10, 5.1 | uniform measure on a `Fintype`: averages as finite sums divided by the cardinality; `PMF.uniformOfFintype` when a law is needed | 6.4 |

Two conventions apply everywhere:
- **Natural numbers.** A statement that uses subtraction or division on `ℕ` must say why truncation cannot occur, or it is written on `ℤ` or `ℚ`. CI runs a lint that flags `-` and `/` on `ℕ` in statement files (6.9, risk 4).
- **Indices.** Knuth's arrays start at 1 unless he says otherwise. Statements use `Fin n` with an explicit shift, or a function on `ℕ` restricted to `1 ≤ i ≤ n`. The docstring says which.

## 6.2 The algorithm model

Section 1.1 defines a computational method as a quadruple $(Q, I, \Omega, f)$: a set of states $Q$, inputs $I \subseteq Q$, outputs $\Omega \subseteq Q$, and a function $f : Q \to Q$ that fixes $\Omega$. An algorithm is a computational method that terminates on every input. The project uses this definition as its base.

```lean
/-- A computational method in the sense of TAOCP 1.1. -/
structure CompMethod where
  Q : Type
  I : Set Q
  Ω : Set Q
  f : Q → Q
  fixes : ∀ q ∈ Ω, f q = q

/-- An algorithm: every computation sequence from an input reaches an output. -/
def CompMethod.IsAlgorithm (M : CompMethod) : Prop :=
  ∀ x ∈ M.I, ∃ k, M.f^[k] x ∈ M.Ω
```

The book writes algorithms in step format. A step-format algorithm is a computational method whose state is a pair of a step label and a store. The project gives it a surface syntax that a reader can match with the book line by line:

```lean
knuth_algorithm E (m n : ℕ) (hm : 0 < m) (hn : 0 < n) : ℕ where
  var r : ℕ
  E1 "Find remainder."  r := m % n
  E2 "Is it zero?"      if r = 0 then halt n
  E3 "Reduce."          m := n; n := r; goto E1
```

The elaborator `knuth_algorithm` (in `TAOCP/Algorithm/Syntax.lean`) produces:
- the label type (`E1 | E2 | E3`), the store and the transition function, as a `CompMethod`;
- `E.run (fuel)` and the relation `E.Reaches`;
- `E.count (label) (input) : ℕ`, the number of times a step runs; this is the frequency of 3.7;
- a `Decidable` run for small inputs, used by F2 (6.6).

Three theorems belong to each algorithm node:

1. **Termination**: `E.IsAlgorithm`, often with a measure.
2. **Correctness**: the output satisfies the specification. For Euclid: `E.output m n = Nat.gcd m n`. The proof method of the book is Floyd's inductive assertions (1.2.1). The library has a lemma that turns an assertion for each label, with one check per transition, into correctness. So a proof can follow the book's own proof.
3. **Refinement**: the algorithm computes the same function as a clean Lean function (`Nat.gcd`, `List.mergeSort`, a functional exact cover solver). Later nodes use the clean function, and the step-format version stays as the faithful record of the book.

The step format is the faithful form. A Lean `Id.run do` program with `while` loops and mutable variables is allowed as a second form, verified with `Std.Do` and `mvcgen` (05.1), when the proof is easier there. A refinement theorem then links it to the step form.

Some algorithms are not in step format. Examples are the recursive descriptions of 7.2.1 and the "coroutine" algorithms of 1.4.2 and 7.2.1.1. They get a Lean function and a theorem that the text's description and the function agree on the order of outputs.

## 6.3 Kinds of nodes and kinds of exercises

**Node kinds.** `definition`, `theorem` (including numbered equations), `algorithm`, `program` (MIX or MMIX), `analysis` (a cost theorem), `exercise`, `exercise-part`, `open` (a problem that is open in the literature), `informal`, `example`, `certificate`.

**Exercise kinds.** Each exercise, or each part of a multi-part exercise, has exactly one kind. The `classifier` role proposes the kind, and a person accepts it (10.3). The kind fixes the Lean shape.

| Kind | The exercise asks to | Lean shape | Example |
|---|---|---|---|
| K1 prove | prove a stated fact | `def statement : Prop := ...` and a theorem `solved : statement` | "Prove (17)." |
| K2 decide | decide whether a claim holds, or answer yes or no | `def answer : Bool := ...` and `def statement : Prop := (Claim ↔ answer = true)` | "Does the converse of an equation of the section hold?" |
| K3 find a value | compute a number, a set, a closed form or a formula | `def answer : α := ...` with the value, and `statement : quantity = answer`; F4 checks that `answer` is in closed form (6.6) | "Find a closed form for $\sum_k k\binom{n}{k}$." |
| K4 find an estimate | find an asymptotic form or a bound | `answer` is the main term; `statement : (quantity - answer) =O[atTop] (error term)` or `IsEquivalent`; explicit constants when the book gives them | most HM exercises |
| K5 design an algorithm | give a method that does a task, often with a cost bound | the algorithm as a `knuth_algorithm` or a Lean function, and `statement` = its specification plus its cost bound in the model of 3.7; the cost bound is part of the statement, because "find an $O(n)$ method" is not solved by an $O(n^2)$ one | "Design an algorithm that generates all derangements, with constant time per output." |
| K6 write a program | write a MIX or MMIX program | the program in MIXAL or MMIXAL syntax (6.5), and `statement` = correctness for every byte size plus the running time formula, when the exercise asks for one | "Write a MIX program for Algorithm T." |
| K7 analyze | find the mean, the variance or the distribution of a quantity of an algorithm | the quantity as a Lean function of the input; the probability model of 6.4; `statement` = the formula | "Find the variance of the number of changes in Algorithm M." |
| K8 compute by machine | find a number or an object by a large computation | `answer` and a certificate; `statement` as for K3; the proof checks the certificate by the rules of 6.7 | "How many 5-variable Boolean functions have cost 12?" |
| K9 research | a rating of 46 to 50, or a problem that the answer calls open | `def statement : Prop` of the open problem, never a theorem and never an axiom; status `open`; if the literature solved it, the node says so and becomes K1 to K8 with a source | "Find the minimum number of comparisons to sort 23 elements." |
| informal | discuss, give an opinion, recall history, run a program on the reader's own computer, or anything with no formal content | no Lean; a reason in the node; the handbook gives an answer in words | "What is the most important algorithm?" |

Rules of the classification:
- **The default is formal.** An exercise is `informal` only when no faithful statement exists. Two people accept each `informal` class. The class may never be chosen because a statement is hard.
- **Mixed exercises split.** "Write a program, then prove its running time" is two parts, a K6 and a K7 node. "Explain why, and find the value" gives a K3 node, and the explanation goes to the handbook.
- **Machine dependent questions get a model.** An exercise about "your computer" usually has a formal core about MIX or MMIX, and that core is the node.
- **Puzzles and jokes are kept.** Knuth's humorous exercises usually have a precise answer. They are formal when the answer is.
- **The answer value comes from three places.** The `stater` writes `answer` from the exercise and the book's answer (private, 07.1). F2 and F3 check it against brute force and against Knuth's answer independently (6.6). If they disagree, the node gets the flag `erratum-candidate` and goes to a person (14.4).

## 6.4 Cost and probability models

**Cost.** Each algorithm has a cost function per model of 3.7: `count` for step frequencies, `mixTime` for MIX programs, `mems` and `oops` for Volume 4, `comparisons` for Volume 3. A cost function comes from the semantics, never from a separate hand count. For the step format, `count` comes from the elaborator. For MIX, the time comes from the machine model of 6.5. For the mems and oops model, the elaborator of `knuth_algorithm` has a mode that tags each memory read or write. So a cost theorem is a theorem about the program, not about a model that a person wrote next to it.

**Average case.** Most analyses average over a finite set: all $n!$ permutations, all $\binom{n}{k}$ subsets, all $m^n$ hash sequences. The statement is a finite sum divided by the cardinality. This needs no measure theory and is decidable for small $n$, so F2 can test it. When the book uses a continuous model (uniform reals in $[0,1)$, 5.2.5 and 6.4), the statement uses Mathlib's `MeasureTheory` with `volume` on the unit cube, and the docstring says so. Volume 4B's Mathematical Preliminaries Redux uses expectation, martingales and tail bounds. These use Mathlib's `ProbabilityTheory` directly.

**The model is part of the statement.** "A random binary search tree" means a tree built by inserting a uniformly random permutation (6.2.2). The statement says that, and a fidelity check (F5) asks whether the book means the same thing. Risk 6 of 6.9 is about this.

## 6.5 MIX and MMIX

**MIX** (1.3.1).
- `MIX.Byte b` is a natural number less than the byte size `b`. Knuth requires that a byte holds at least 64 and at most 100 distinct values. Every MIX statement quantifies over `b` with `64 ≤ b ≤ 100`. A proof for `b = 64` only fails F1 (risk 3).
- A word is a sign and five bytes. The machine has rA, rX, rI1 to rI6 (sign and two bytes), rJ, the overflow toggle, the comparison indicator, 4000 words of memory and the I/O units.
- Each instruction has the time of the table of 1.3.1, in units $u$. The semantics adds the time to a counter in the state.
- `TAOCP/MIX/Assembler.lean` gives a MIXAL syntax as a Lean elaborator, so a program in the book can be typed in almost as printed. The symbol table, local symbols (`2H`, `2F`), literal constants and `ORIG` are supported.
- The program logic is a Hoare logic over machine states with the time counter, with a frame rule for memory regions. A program proof states a precondition on registers and memory, a postcondition, and the exact time as a function of the input. Programs that the book derives from a step-format algorithm get a simulation lemma: one MIX loop corresponds to one step, and the step counts of 6.2 then give the time.
- The I/O units are modelled as streams of words with Knuth's timing left as a parameter. The book treats I/O time as device dependent, and so does the model.
- The MIX simulator of 1.4.3.1 (written in MIX) is a program like any other. Its proof is a large example: the simulator simulates the machine model.
- **Oracle.** The model is tested against an existing MIX simulator on the programs of the book (13.1). A difference is a bug in the model or a bug in the simulator. A person decides which.

**MMIX** (Volume 1 Fascicle 1, 7.1.3, Volume 4).
- `MMIX.State` has 256 general registers, 32 special registers and a memory map of octabytes, with `BitVec 64` words. The instruction set is that of the MMIX documentation in MMIXware.
- The model is tested against Knuth's MMIX simulator `mmix` from MMIXware on random instruction sequences (13.1). This differential test is the fidelity check of the machine. A machine statement passes F2 only after the test runs on that instruction.
- The cost is $\mu$ and $\upsilon$ as Knuth defines them for each instruction. The pipeline simulator `mmmix` is out of scope.
- Volume 4 uses MMIX mostly for short broadword code. `bv_decide` proves most of these facts at fixed width (6.7).

## 6.6 The fidelity battery

Each statement passes checks by class before its status becomes `faithful`. The classes are the kinds of 6.3. The battery is run by `taocp fidelity run` (10.1), and its results are in `records/fidelity.json`.

| Check | What it does | Who | Applies to |
|---|---|---|---|
| F1 | **Not trivial.** The statement builds. Automation (`decide`, `simp`, `omega`, `grind`, `aesop`) does not prove it in 30 seconds, unless the rating is 00 to 10. Automation does not prove its negation. The hypotheses are satisfiable: a witness instance is in the file. Each universally quantified parameter that the book allows to vary is not fixed (byte size, $n$, the field) | tool | all formal kinds |
| F2 | **Small cases.** The statement is evaluated by `decide` or `#eval` for small parameters (by default $n \le 8$, or the size the lab spec gives), and the answer agrees with a brute-force computation written separately, by another role, from the English statement. Algorithms run on random inputs against their clean function. Machine statements run against the simulator oracle | tool, with the lab | K2, K3, K5 to K8, algorithms, programs, identities |
| F3 | **Knuth's answer.** The `answer` of the statement agrees with the answer in the book. A model reads both (the private text never leaves the machine of the run, 14.6), and a disagreement goes to a person as an `erratum-candidate` | model, then a person | K2 to K8 |
| F4 | **Closed form and no leak.** For K3 and K4, `answer` uses only the functions of an allowed list for the exercise (by default: arithmetic, powers, factorials, `binom`, harmonic numbers, Fibonacci numbers, floor and ceiling, logarithms, finite sums of fixed length). The `answer` does not unfold to the quantity it is meant to give. A sum over $n$ terms is not a closed form of a sum over $n$ terms | tool | K3, K4 |
| F5 | **Round trip.** The `explainer` role writes the statement in English from the Lean code alone. A second model compares it with the book's statement and lists the differences. A person reads the list | model, then a person | all formal kinds |
| F6 | **Human review.** A person who knows the section reads the statement and signs it. For K9 and for the `informal` class, two people sign. For other kinds, a person signs all statements of a section as a batch, after reading a random sample of at least 20% and every statement that F3 or F5 flagged | people | all |
| F7 | **Cross check.** The same fact in another source agrees: a Mathlib theorem, an OEIS sequence (the first 20 terms), an Isabelle AFP or Rocq development, or a value from Knuth's own programs. The check is a bridge theorem or a recorded comparison | tool and role `linker` | where a source exists |

A statement is `faithful` when F1 to F5 pass and F6 is signed. F7 is recorded when it applies and raises the trust row Q6 (14.1). A statement that changes after it is `faithful` goes back to `stated`.

## 6.7 Computation inside proofs

Many results of the book come from computation. The project allows computation in proofs under these rules.

1. **Kernel computation is preferred.** `decide`, `decide +kernel` and `rfl` run in the kernel. The Lean kernel has fast natural number arithmetic, so moderately large arithmetic is fine. These proofs use only the three standard axioms, and their status is `proved`.
2. **Certificates over search.** For a search result (an optimal sorting network, the cost of a Boolean function, an unsatisfiable formula), the lab writes a certificate, and a checker written and proved correct in Lean checks it in the kernel. Examples: an LRAT proof for unsatisfiability, a list of witnesses with a proof that the list is complete, a dual solution for an optimization bound.
3. **Compiled computation is a separate status.** A proof that uses `native_decide`, `bv_decide` or another tactic that depends on `Lean.ofReduceBool`, `Lean.trustCompiler` or an auxiliary axiom of `native_decide` (in Lean v4.36.0 its name has the part `_native.native_decide.ax`) trusts the compiler. Its status is `proved-native`, not `proved`. The site and the handbook show the difference (08.3, 14.2). Each `proved-native` node has a lab record of the computation and, when possible, an independent check with another tool (for example, the verified LRAT checker `cake_lpr`).
4. **Size limits.** A kernel computation that takes more than ten minutes in CI moves to the weekly `trust` workflow, with a cached result keyed by the commit. The statement and the proof stay in the main tree.
5. **No hidden computation.** A proof that uses a computation says so in its docstring, with the lab spec and the time.

## 6.8 Files and names

The Lean root is `TAOCP` (09.1). Names follow the book's numbering, so that a reader can find any item from its number.

- A section namespace is `TAOCP.S1_2_6` for Section 1.2.6.
- A numbered equation that claims something is `TAOCP.S1_2_6.eq21`. A theorem is `TAOCP.S5_1_4.theoremA`, an algorithm `TAOCP.S1_1.algorithmE`, a program `TAOCP.S1_3_2.programM`.
- An exercise is the namespace `TAOCP.S1_2_6.Ex42`, with `statement`, `answer` (for K2 to K4 and K8) and `solved`. A part is `TAOCP.S1_2_6.Ex42.a`.
- **Problems and solutions are separate files.** `TAOCP/Problems/S1_2_6/Ex42.lean` has the docstring, `answer` and `statement`. It imports only `TAOCP.Notation`, the library modules and Mathlib. `TAOCP/Solutions/S1_2_6/Ex42.lean` has `theorem solved : statement`. So the problem files are a benchmark that can be published alone (13.7), and the statement is pinned before any proof exists (09.6).
- **The docstring paraphrases.** The docstring of a problem gives the exercise in the project's own words, its number and its rating. It never copies the book's sentence (14.6).
- **The library is by topic, not by section.** The proofs share lemmas in `TAOCP/Library/` (for example `Binomial`, `Harmonic`, `GeneratingFunction`, `Permutation`, `Tree`, `BooleanFunction`). The section files are thin: they name the book's items and point into the library.

A problem file looks like this:

```lean
import TAOCP.Notation

/-!
# Exercise 1.2.10-? [M20] (paraphrase)
Under the uniform distribution on the orderings of `n` distinct keys, find the mean
of the number `A` of changes of the current maximum in Algorithm 1.2.10M.
Node: TA5Q3K7N2D. Kind: K7.
-/
namespace TAOCP.S1_2_10.ExMeanA

/-- The book's answer: `H_n - 1`. -/
def answer (n : ℕ) : ℚ := harmonic n - 1

def statement : Prop :=
  ∀ n, 1 ≤ n →
    (∑ σ : Equiv.Perm (Fin n), (S1_2_10.algorithmM.changes (fun i => (σ i : ℕ)) : ℚ))
      / n.factorial = answer n

end TAOCP.S1_2_10.ExMeanA
```

The exercise number is a question mark here because this mean is in the text of 1.2.10, not in an exercise. The real file is named by the equation number. The indexer fixes the numbers (07.5).

## 6.9 Misformalization risks, ranked

| Rank | Risk | Example | Defence |
|---|---|---|---|
| 1 | The pinned answer is wrong, and the proof proves the wrong answer for a weaker statement | the stater copies a misprint from the answer pages | F2 brute force from the English statement, written by another role; F3 |
| 2 | The answer leaks: the "closed form" is the quantity itself | `answer n := ∑ k in range n, ...` | F4 |
| 3 | A parameter is fixed that the book leaves free | MIX proofs for byte size 64 only; a Boolean statement for $n = 4$ only | F1 parameter check; the MIX statements quantify over `b` by rule |
| 4 | Natural number subtraction or division truncates | $\binom{n}{k}$ identities with `n - k` on `ℕ` | the lint of 6.1; use `TAOCP.binom` on `ℤ` |
| 5 | A hypothesis is too strong | the book says $n \ge 0$, the statement says $n \ge 1$; a hypothesis makes the claim vacuous | F1 witness; F5; F6 |
| 6 | The probability model differs from the book's | random trees by shape instead of by insertion order | the model is named in the statement; F5 |
| 7 | The $O$ is not uniform as the book means | $O(1/n)$ with a constant that depends on $k$ | `BigOWith` with explicit constants; F6 for every K4 statement |
| 8 | The algorithm is not the book's algorithm | a clean functional version instead of the step format, which hides the step counts | the step-format rule of 6.2; refinement theorems |
| 9 | The cost model is not the book's | counting comparisons where the book counts MIX time | the cost function comes from the semantics (6.4) |
| 10 | The edition changed | a new printing changed the exercise | the printing and errata date in the node (07.3) |

## 6.10 Worked examples

These examples set the style. They are sketches. The `stater` role writes the real files, and F1 to F6 check them.

**Algorithm 1.1E is Euclid's algorithm.**

```lean
theorem TAOCP.S1_1.algorithmE_correct (m n : ℕ) (hm : 0 < m) (hn : 0 < n) :
    algorithmE.output m n hm hn = Nat.gcd m n

theorem TAOCP.S1_1.algorithmE_count_E1_le (m n : ℕ) (hm : 0 < m) (hn : 0 < n) :
    (algorithmE.count .E1 m n hm hn : ℝ) ≤ Real.logb goldenRatio (Real.sqrt 5 * n) + 2
```

The second is Lamé's theorem as the book uses it (4.5.3). It is a K4-style bound with an explicit constant.

**A binomial identity of 1.2.6.**

```lean
/-- Vandermonde's convolution, 1.2.6-(21), for real upper indices. -/
theorem TAOCP.S1_2_6.eq21 (r s : ℝ) (n : ℤ) :
    ∑ᶠ k : ℤ, binom r k * binom s (n - k) = binom (r + s) n
```

**A K2 exercise.**

```lean
namespace TAOCP.S5_1_2.Ex3
def answer : Bool := ...   -- the value is fixed by the stater and checked by F2 and F3
def statement : Prop :=
  (∀ α β : Multiperm ℕ, α ⊺ β = β ⊺ α → Disjoint α.letters β.letters) ↔ answer = true
end TAOCP.S5_1_2.Ex3
```

The value of `answer` is not shown here on purpose. The existing informal solution in `brain` says "No" with a one-letter counterexample. That answer depends on whether a one-letter multiset permutation counts, so it is exactly the kind of answer that F3 must check against the book.

**A K8 computation.** A count found by exhaustive search, such as the number of 5-variable Boolean functions of each minimum cost in 7.1.2, becomes `answer` plus a kernel or native proof, with a lab record (6.7).

**A K9 research problem.**

```lean
/-- The number of comparisons needed to sort `n` elements, 5.3.1. -/
noncomputable def S (n : ℕ) : ℕ := ...  -- min over comparison trees of the depth

/-- Is merge insertion optimal for all `n`? Open in general; false for some `n`
(the literature of 07.6 lists the known cases). -/
def mergeInsertionOptimal : Prop := ∀ n, S n = F n
```

The value of each known $S(n)$ is a separate K8 node with its certificate.
