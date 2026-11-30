# 09. tamnd/taocp-lean: the Lean package

## 9.1 Layout and the root name

The root namespace is `TAOCP`. No Lean package of the field uses it (research/sources/A). The short form follows the style of `FLT` and `MinimalModel`.

```
taocp-lean/
├── README.md  CHANGELOG.md  CONTRIBUTING.md  CITATION.cff  SECURITY.md  LICENSE
├── lakefile.toml  lean-toolchain  lake-manifest.json
├── TAOCP.lean                       # imports every module outside WIP/
├── TAOCP/
│   ├── Notation/                    # 06.1: kmod, binom, iverson, stirling1/2, harmonicPow, fibInt, eulerian, BigOWith
│   ├── Library/                     # by topic, shared by all sections
│   │   ├── Sums.lean  PolyIdentity.lean  Binomial.lean  Harmonic.lean  Fibonacci.lean
│   │   ├── GeneratingFunction.lean  NumberTheory.lean  Permutation.lean  Multiset.lean
│   │   ├── Tree.lean  Graph.lean  Lattice.lean  FiniteField.lean  Polynomial.lean
│   │   ├── BooleanFunction.lean  BitTricks.lean  BDD.lean  Probability.lean
│   │   └── Asymptotics/  BigOWith.lean  EulerMaclaurin.lean  SaddlePoint.lean  Mellin.lean  Transfer.lean
│   ├── Algorithm/                   # 06.2: CompMethod, knuth_algorithm, runs, counts, Floyd, refinement, mems/oops
│   ├── Memory/                      # 04.3 step 2: linked nodes, AVAIL, list and tree predicates
│   ├── MIX/                         # 06.5: Word, Machine, Timing, Assembler (MIXAL), Logic, Simulator
│   ├── MMIX/                        # 06.5: State, Semantics, Cost, Assembler (MMIXAL subset), Logic
│   ├── Certificate/                 # 06.7: LRAT, witness lists, networks, chains; verified checkers
│   ├── V1/  V2/  V3/  V4A/  V4B/    # the section files: thin, they name the book's items
│   │   └── S1_2_6.lean              # eq21, theoremA, algorithmE, ... pointing into Library/
│   ├── Problems/                    # 06.8: one file per exercise or part; statement and answer only
│   │   └── S1_2_6/Ex42.lean
│   ├── Solutions/                   # 06.8: one file per solved problem; theorem solved : statement
│   │   └── S1_2_6/Ex42.lean
│   ├── Open/                        # K9 statements, def ... : Prop, never proved here unless solved
│   ├── Fidelity/                    # F1 witnesses, F2 brute force references and runs, F7 bridges
│   │   └── S1_2_6/Ex42.lean
│   ├── Ported/                      # ported files, licence header kept, provenance line
│   └── WIP/                         # unfinished proofs with sorry; not imported by TAOCP.lean
├── Comparator/                      # the comparator config of 9.6
├── manifests/
│   ├── problems.sha256              # one line per file of TAOCP/Problems and TAOCP/Open
│   ├── notation.sha256              # TAOCP/Notation, TAOCP/Algorithm, TAOCP/MIX, TAOCP/MMIX
│   └── ported.yaml                  # source, commit, licence, paths, date, ai_written
├── scripts/  style.sh  forbidden.sh  natsub_lint.lean  Export.lean  shingles.sh
└── .github/workflows/  check.yml  build.yml  trust.yml  bump.yml  heavy.yml
```

The map, the records and the site are in `tamnd/taocp` (08.1).

Each problem is its own module, so a change to one problem rebuilds only its solution. There are about 6,000 problem modules and as many solution modules at the end. Lake builds them in parallel. The build of the whole tree on a 32-core runner is estimated at 2 to 4 hours when complete [U], most of it the HM and K8 solutions. The `build` workflow builds only the modules that a pull request changes and their dependents. The full build runs nightly.

## 9.2 Rules for the Lean code

1. **No `sorry` in the main tree.** `TAOCP.lean` imports everything outside `WIP/`. CI fails on `sorry`, `admit`, a new `axiom`, `opaque` without a body, `implemented_by` and `@[extern]` there. `native_decide` and `bv_decide` are allowed only in `Solutions/` and `Certificate/` files that are listed in `manifests/native.yaml`. Their nodes get `proved-native` (06.7).
2. **Problems import little.** A file of `Problems/` imports `TAOCP.Notation`, `TAOCP.Algorithm`, `TAOCP.MIX`, `TAOCP.MMIX`, the library definitions it needs, and Mathlib. It never imports `Solutions/`. CI checks the import graph.
3. **Hypotheses, not axioms.** A published result that is not yet formalized enters as a named `def ... : Prop` in `TAOCP/Library/Hypotheses.lean` and is a hypothesis of the theorems that use it. Their status is `proved-mod`. The first expected hypotheses are in R4 and R5: analytic facts used by HM exercises, such as a transfer theorem in a general form, or a result of analytic number theory that Mathlib lacks.
4. **Open problems are `Prop`s.** A file of `Open/` defines the statement of a K9 problem. It is never proved in the main tree unless the problem is solved, and then the node changes kind (04.10).
5. **Statement files are small and documented.** Each problem has a docstring with the paraphrase, the reference, the rating and the node tag (06.8). The docstring is in the project's words. The leak guard checks it (08.6).
6. **Mathlib style, Mathlib names** in `Library/` and `Notation/`, so that parts can go upstream (9.5). Section files and problem files follow the book's names (06.8).
7. **Ported files keep their licence** and get a provenance line `-- Ported from <repo>@<commit>:<path>`. A change to a ported file is its own commit with the label `port-change`.
8. **AI-written code is marked.** A file written by a model role has `ai_written: true` in its node or in `manifests/ported.yaml`. This does not change its status. It changes the review rule for definitions (06.6, F6) and the trust row Q10 (14.1).
9. **No truncated arithmetic in statements.** The lint `natsub_lint.lean` flags `-` and `/` on `ℕ` in `Problems/` and `Open/`. A flagged use needs a comment that says why truncation cannot happen (06.9, risk 4).

## 9.3 The toolchain pin

The project starts on Lean `v4.36.0` with the Mathlib tag `v4.36.0` (`fc4f59e577`), the latest release on 2026-11-30. The sibling projects are on `v4.35.0`. The project has no large Lean dependency, so it can stay on the latest release, and mmp cannot, because its bridge is held at the AxiomMath/MMP pin.

- The `bump` workflow runs once a month: it opens a pull request with the new `lake-manifest.json`, the `porter` role fixes what breaks, and a person merges.
- A bump that breaks more than 2% of the solution modules is held for one month, and the CHANGELOG says why.
- Problem files rarely break on a bump, because they use few lemmas. A problem file that changes on a bump goes back to `stated` (06.6) unless the change is a rename only, which the `porter` role shows with a diff of the elaborated types.

**Dependencies.** Mathlib only, at the start. CSLib (01.4) is a candidate dependency for the algorithm model and for the machine models if its design fits (Q-06). The decision is made at S1, after the pilot of 06.2. If CSLib is not a dependency, the project ports what it needs and offers its own parts to CSLib (9.5).

## 9.4 Performance rules

TAOCP needs computation in proofs more than the sibling projects do. These rules keep the build in budget.
- A `decide` or `rfl` computation in a solution that takes more than 60 seconds is moved into a `Certificate/` file and its result is cached as a theorem.
- A solution module that takes more than 10 minutes moves to the `heavy` workflow, which runs nightly and weekly with a cache keyed by the commit. Its node shows the build time on the site.
- `maxHeartbeats` may be raised per declaration, never globally. The raised value is in the docstring.

## 9.5 Upstream

Three upstreams receive work:
- **Mathlib**: general identities (binomials with real upper index, Stirling numbers, Eulerian numbers), generating function lemmas, asymptotic tools (Euler-Maclaurin with remainder, transfer theorems), combinatorics (RSK, the hook length formula, Gray codes as objects).
- **CSLib**: the algorithm model, the step-format elaborator if the CSLib maintainers want it, the machine models, verified data structures (01.4).
- **Batteries and Lean core**: tactics or `BitVec` lemmas that the bit trick proofs need.

The project writes in the style of each upstream and sends parts when they are stable, with the authors listed. It never waits for upstream. A module that upstream accepts becomes a thin file of aliases.

## 9.6 Pinned statements and the comparator

- `manifests/problems.sha256` has the SHA-256 of each file of `Problems/` and `Open/`. `manifests/notation.sha256` covers `Notation/`, `Algorithm/`, `MIX/` and `MMIX/`, because a change there changes the meaning of many problems.
- A change to a pinned file fails CI unless the same pull request changes the manifest and has the label `statement-change`. That label needs one approval for one problem, and two for a file of `Notation/`, `Algorithm/`, `MIX/` or `MMIX/`, or for a K9 problem.
- `lake comparator` checks that each `solved` theorem has exactly the type `statement` of its pinned problem file, and that the set of axioms is the allowed one for its status. The weekly `trust` workflow runs the comparator on every solution, and replays in `lean4checker`, lean4lean and nanoda as in the sibling projects.
- The problem files can be released as a benchmark at each milestone, with the solutions held back for a set of problems that the project marks as "held out" (13.7, Q-12).

## 9.7 CI

| Workflow | When | What |
|---|---|---|
| `check` | each pull request and push | style; forbidden words; the leak guard (08.6); the import rule of 9.2; the natural number lint; `zizmor` on workflows |
| `build` | each pull request and push | `lake exe cache get`; build of the changed modules and their dependents; `Export.lean` writes the declaration record; `taocp index` in check mode; `#print axioms` on the changed solutions |
| `heavy` | nightly | the modules of 9.4; the K8 certificate checks |
| `trust` | weekly, by hand | full build; comparator on all solutions; `lean4checker --fresh`; lean4lean and nanoda replay; the native list and the independent rechecks of 06.7 |
| `bump` | monthly, by hand | the toolchain bump of 9.3 |

The actions are pinned by commit hash, as in the sibling projects.
