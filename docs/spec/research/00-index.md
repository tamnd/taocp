# Research index

Two research reports support spec 2161-taocp. Both were written and checked on 2026-11-30. They are in `research/sources/`, about 95 KB together. The measured counts of the private corpus are not in the reports. They are in 07.1 and 07.2, from the exercise files of the private repository.

The reports use their own tags. The spec maps them to its tags (01):

| Report tag | Spec tag | Meaning |
|---|---|---|
| [V] | [P] | seen in a primary source during the check |
| [V via search], [V via Wikipedia] | [S] | seen in a search summary, a secondary page or a citation |
| [UNVERIFIED], **unverified** | [U] | from one snippet or from memory; check before use |
| [INFERRED] | (none) | the report's own reasoning; the spec decides |

A [P] tag says what a source says. It does not say that the mathematics in it is correct.

| Report | File | Lines | Scope |
|---|---|---|---|
| A | `A-formalization-landscape.md` | 421 | Knuth, Claude and Lean in 2026; prior formal work in Isabelle, Coq, Why3, ACL2 and Lean; Mathlib coverage; MIX and MMIX; the Lean verification stack; cost models; CSLib; large AI formalizations; benchmarks; textbook companions; copyright and licences; implications |
| B | `B-corpus-and-curriculum.md` | 321 | the volumes, fascicles, pre-fascicles and the 4C outline; MIX to MMIX; exercise counts; the rating system; companions and prerequisites; math by chapter; courses; solution resources; errata and rewards; research problems with 2026 status; handbook models; open verification tasks |

## Ten facts that shape the spec

1. **No one has formalized TAOCP as a book** (A §0, §1.4). The prior work is single algorithms in other provers. No exercise corpus or benchmark exists (01.2, 01.8).
2. **Knuth works with AI and Lean in public, and he asks for checks** (A §1.1, B §0). Claude's cycles were found with Claude Opus 4.6 and proved in Lean by Kim Morrison. Knuth asks readers to confirm about 35 specific exercises (07.6).
3. **Knuth has a moratorium on error reports from 2026-11-25** (A §1.1, B §0). The errata rules of 14.4 follow from it.
4. **No prover has MIX or MMIX** (A §2.1). The only Lean MMIX is an executor with no proofs. The project writes both machines (06.5).
5. **MMIXware may not be changed and redistributed** (A §5). So the Lean MMIX is written from the published specification, and MMIXware is an unchanged oracle (13.1, 14.6).
6. **The Lean tools for algorithms are ready** (A §2.2): `Std.Do` with `mvcgen`, `grind`, `bv_decide` with a verified LRAT checker, CSLib with `TimeM` (05.2, 05.3).
7. **The asymptotic toolkit is the gap** (A §1.6). No Euler-Maclaurin in Mathlib and no analytic combinatorics in any prover (05.7, 04.5).
8. **The trust model exists at scale** (A §3). FLT and KnuthClaudeLean use pinned statements, a comparator and a second kernel. formal-conjectures uses `answer(sorry)` and frozen versions (09.6, 13.7, 14.1).
9. **The research problems move** (B §4). Middle levels, sigma-tau, $D(9)$ and $L(27)$, $L(28)$ are solved. $S(16)=46$ refutes Knuth's conjecture. 7.2.2.4-224 is claimed solved in 2026 (07.6).
10. **The text is protected and the facts are not** (A §5). Paraphrase, cite numbers, write all Lean anew (14.6).

## Where each spec document draws on the reports

| Doc | Main sources |
|---|---|
| 01 | A all; B §0, §2, §3, §4, §5.1 |
| 02 | A §0; B §0, §1.7 |
| 03 | B §1, §1.8 |
| 04 | A §1.2, §1.6, §2; B §4 |
| 05 | A §1.4, §1.6, §2 |
| 06 | A §2.2, §2.3, §3 (formal-conjectures), §4.2 |
| 07 | B §1, §1.7, §3.3, §4; the private files |
| 09 | A §2.2, §3 (FLT, KnuthClaudeLean) |
| 10 | A §3 (provers and costs) |
| 11 | B §2, §3.1, §5 |
| 13 | A §2.1, §5 (MMIXware); B §2.1 (CWEB programs), §4 |
| 14 | A §1.1, §3, §4.2, §5; B §0, §3.3 |

## Before the spec goes public

The spec lives in the public `tamnd/taocp` (08.1). Two parts of the reports need a change first:
1. **Report B §1.8 is a paraphrase in this public copy.** The private copy quotes Knuth's definitions of the ratings from Volume 1, pages xv to xvii. The public copy gives them in the project's words with the page reference, so the leak guard does not flag it (08.6).
2. **Report B §0 and A §1.1 quote short lines from Knuth's web pages.** These are short and attributed. They stay, unless the legal opinion of Q-03 says otherwise.

## Open verification tasks

From B §6 and A, Appendix, with the spec document that needs each:

| Task | Needed by |
|---|---|
| Read the printing of each PDF from its copyright page | 07.3, Q-10 |
| Read every rating of 41 or more again from the PDF | 07.2, 07.6 |
| Match the research problems to exercise numbers ($S(n)$, Scholz-Brauer, Dedekind, Boolean chains, Langford, Shellsort) | 07.6 |
| Get the current drafts of pre-fascicles 8a and 9b (the server refused the connection during the research) | 07.4 |
| Check the Ford-Johnson claim at $n=26$ and the Lean claim for $W(3,21)$ | 07.6 |
| Check Schorr-Waite and RSK proofs in other provers | 01.2, 05.5 |
| Check the Euler-Maclaurin repository outside Mathlib and the PNT state at the pin | 01.3, 05.4 |
| Recount the size of cslib-frontier | 01.4, Q-06 |
| Read the licence of each Knuth CWEB program before the lab uses it | 13.1 |
| Watch the Christmas lecture of 2026-12-03 | 01.7, 01.12 |
