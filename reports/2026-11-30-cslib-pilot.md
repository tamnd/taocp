# The CSLib pilot (spec 05.3, Q-06)

Date: 2026-11-30. Milestone: S1. The code is in `pilot/cslib` of tamnd/taocp-lean (tamnd/taocp-lean#12).

## The question

Q-06 asks if the project depends on CSLib for its model of algorithms. The rule of the spec is: choose (a) if `TimeM` and the CSLib program logic can state the exact step counts of the book with no loss, and choose (b) otherwise. This report gives the result of the pilot and a recommendation. The owner makes the decision.

## What the pilot did

The pilot is a separate Lake package. It depends on Mathlib v4.36.0, CSLib v4.36.0 and the main package by path. The main `lakefile.toml` did not change. The package builds with no errors on Lean v4.36.0. The workflow `pilot` builds it in CI.

The pilot wrote three programs in two forms each. The form without CSLib uses the command `knuth_algorithm` of spec 06.2, which makes one transition for each step of the book. The form with CSLib uses `TimeM` (a cost monad with `tick`) or `FreeM (LEQuery α)` (a query monad that counts comparisons).

| Program | Without CSLib | With CSLib |
|---|---|---|
| Algorithm 1.1E | `TAOCP.S1_1.E` of the main tree. General proofs of termination, of the result `gcd m n`, of the number of steps and of the count of step E1. | `euclidT` in `TimeM`, one tick for each run of step E1. General proofs that the result is `gcd m n` and that the time is the count of step E1 of the main form. |
| Algorithm 5.2.1S | `S` with five steps. A kernel check on one input: the result is sorted and step S3 runs 2 times. | `straight` in `FreeM (LEQuery α)`. General proofs that the result is a sorted permutation of the input and that the number of comparisons is at most `n (n - 1) / 2`. |
| Program 1.3.2M | `M` with one step for each line of the program, and a MIX time for each line. A kernel check on one input of size 8: the line counts and the total time 48. | `programT` in `TimeM`, with the MIX time of each line as ticks. General proofs that the time is `5 n + 3 A + 5` and that the result is the maximum and its index. |

## Findings

1. A tick in `TimeM` is trusted. The author of the program places each tick, and Lean does not check that a tick matches a step or a line of the book. The time of `euclidT` equals the count of step E1 only because the pilot proves it against the main form. The time of `programT` is `5 n + 3 A + 5`, but the link from each tick to a line of Program M is a comment. So `TimeM` can state the exact count, but it does not prove that the count is the count of the book. The form of `knuth_algorithm` has no such gap: a step count is a count of transitions of the method that is the algorithm.

2. The query model `FreeM (LEQuery α)` has no such gap for comparisons. The count is a function of the program, and CSLib gives simp lemmas for it. This is the strongest part of CSLib for the project. It fits the comparison counts of Chapter 5.

3. The sorting library of CSLib does not follow the book. `Cslib.Query.insertionSort` compares from the smallest key, but Algorithm 5.2.1S compares from the largest key. On the input `[2, 1, 3]` it makes 3 comparisons, but Algorithm S makes 2. The pilot had to write its own `straight`. For each sorting algorithm of Volume 3 the project needs its own program anyway, so the library saves little.

4. The general proofs are cheaper in the CSLib form. A program in `TimeM` or `FreeM` is a recursive function, and a proof by induction on the input is short (about 75 lines for the time and the correctness of Program M). A general proof on a `knuth_algorithm` form must follow the runs of the method, as in `run_from_E1` of Algorithm 1.1E, and it is longer. The pilot did not write the general proofs for `S` and `M` in this form. This cost is real, and the project must reduce it with lemmas on `CompMethod` (a loop rule and a rule for a straight run of steps).

5. The CSLib program logic (Hoare and separation logic) works on small languages that are not the step format and not MIX. The pilot did not use it, and it gives no step count of the book.

6. The module system of CSLib makes some proofs hard. Many definitions of CSLib are not exposed (for example `orderedInsertM` and the internals of `FreeM`), so they do not unfold in an importing file. A proof must use the simp lemmas of CSLib, and `decide` and `rfl` fail on them. A proof that works today can break when CSLib changes a lemma.

7. The cost of the dependency is small but not zero. CSLib has a tag for each Lean release, so the pin of spec 09.3 can follow it. But each monthly bump must wait for the CSLib tag, and the build gets larger.

## Recommendation

Choose (b) for the main package: Mathlib only, with `knuth_algorithm` and `CompMethod` as the model. The reason is finding 1. The rule of Q-06 asks for exact counts with no loss, and the count of a `TimeM` program is only as good as the placement of its ticks, which nothing checks. The step format gives counts that are true by construction.

Keep the pilot package as the place where the project uses CSLib. Use its query model for the comparison counts of Chapter 5 there, and prove that the count of each `FreeM` program equals the count of the steps of the `knuth_algorithm` form. If that link becomes common, add CSLib to the main package at that time, which is choice (a) for the query model only.

In both cases, offer `knuth_algorithm` to CSLib (spec 09.5), and use the CSLib names where the two overlap. The next work for the step format is the loop rule of finding 4, so that the general proofs of `S` and `M` are as short as the proofs in `TimeM`.

## Open points for the owner

- Accept (b) for the main package, or choose (a) with the trust gap of finding 1 as a known limit.
- Keep or remove the `pilot` workflow. It costs one more build of Mathlib from the cache on each change to `pilot/`.
