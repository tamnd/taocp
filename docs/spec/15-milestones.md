# 15. Milestones

Each milestone has a goal, exit criteria and a release. A tool checks each exit criterion, or a named person signs it. The dates are targets set on 2026-11-30. The levels G1 to G6 are those of 02.3, the routes R1 to R10 those of 04, the kinds K1 to K9 those of 06.3, the experiments E1 to E10 those of 13, and the trust rows Q0 to Q10 those of 14.

The dates after S3 are tentative. The cost measurement of S2 and the pilot report of S3 set them again, and the S3 report publishes the new plan.

| Milestone | Target | Goal | Exit criteria | Release |
|---|---|---|---|---|
| S0 | 2026-12-31 | the repositories, the map, the vocabulary started | the rename of 08.6 done in order, after the owner confirms (00, decision 1); the four public repositories exist with their skeletons; `taocp book index` has written a node for every exercise of Volumes 1 to 4B (5,372) and for the items of Section 1.2, with ratings and markers; the leak guard runs in CI on all public repositories; `TAOCP/Notation` and `TAOCP/Algorithm/CompMethod.lean` build at the pin; the site serves `/book/`, `/map/` and `/trust/`; Q-01, Q-02 and Q-03 decided | taocp v0.1.0, taocp-lean v0.1.0, taocp-agent v0.1.0 |
| S1 | 2027-02-28 | the vocabulary and the first statements | the monthly `bump` workflow runs (09.3); the `knuth_algorithm` elaborator works, and Algorithm 1.1E is proved correct with its step count; the CSLib decision (Q-06); every exercise of Section 1.2 classified (06.3), with the `informal` reasons signed by two people; 100 exercises of Section 1.2 `stated` and through F1, F2 and F4; the E-state and E-fidelity sets of 10.9 started; E3 run | v0.2.0; handbook P0 and P2 Ch. 1 to 8 drafted |
| S2 | 2027-04-30 | Section 1.2 stated; the first measurement | all 387 exercises of Section 1.2 and the theorems of the section `faithful` or `informal`; 150 of them `proved`; the MIX machine defined and E1 run; the first measurement of cost per `faithful` node and per `proved` node by kind and rating band (10.6), with the new budget plan; the eval sets in use | v0.3.0; X1 Section 1.2 drafted |
| S3 | 2027-07-31 | the pilots (G2) | Target T complete: every node of Section 1.2 is `proved`, `proved-native`, `refuted`, `open` or `informal`, with Q0 to Q5 **yes**; the MIX program logic proved sound, and one program of Chapter 1 and one of Chapter 2 proved correct with their exact running times; Section 7.1.3 complete; E10 done (the exercises Knuth asked about); the pilot report, with the measured costs, the errors found and the new plan for S4 to S9; the first benchmark release (13.7) | v0.4.0; handbook P0 and C1 Section 1.2 with X1 Section 1.2 released |
| S4 | 2027-10-31 | Volume 1 stated (G1 for Volume 1) | every node of Volume 1 (861 exercises and the text items) `faithful` or `informal`; Chapter 1 complete; the MMIX semantics defined and E2 run; the asymptotic toolkit of 04.5 with Euler-Maclaurin and the transfer theorem `proved` or named hypotheses | v0.5.0; P1, P2 released |
| S5 | 2027-12-31 | Volume 1 complete (G3 and G4 for Volume 1) | every node of Volume 1 of kinds K1 to K8 `proved`, `proved-native`, `proved-mod` or `refuted`; the theorems and algorithms of Chapters 1 and 2 `proved` with their cost theorems; the errata batch for Volume 1 ready (14.4) | **v1.0.0**; P7, C1, X1 released |
| S6 | 2028-06-30 | Volumes 2 and 3 | as S4 and S5 for Volumes 2 and 3 together (1,832 exercises) | v1.1.0; C2, P3, P4 released; C3 to C6 drafted |
| S7 | 2028-12-31 | Volume 4A | as S4 and S5 for Volume 4A (1,464 exercises) | v1.2.0; C3 to C6, X2, X3, P5, P6 released |
| S8 | 2029-06-30 | Volume 4B | as S4 and S5 for Volume 4B (1,202 exercises, with the front matter exercises) | v1.3.0; C7, X4, P8 released |
| S9 | 2029-12-31 | G1 to G4 for the whole edition; the living book | every formal node of Volumes 1 to 4B is `faithful`; every K1 to K8 exercise is `proved`, `proved-native`, `proved-mod` or `refuted`; the remaining `proved-mod` nodes listed with a plan; the released fascicles of Volume 4C mapped within three months of release (G6) | v2.0.0; C8, X5 released; the first full edition of the handbook |

G5 has no milestone. The research route R9 runs from S3 on with its weight (04.10), and each milestone report says what it found.

The routes run in parallel:
- R1 (foundations), R2 (algorithms) and R3 (machines) carry S0 to S5.
- R4 (asymptotics) starts at S1 because the HM exercises of Section 1.2 need it.
- R5 (seminumerical) and R6 (sorting and searching) take the larger share from S5 to S6.
- R7 (combinatorial) starts at S1 with 7.1.3 and takes the larger share from S6 to S8.
- R8 (certificates) follows the K8 exercises of each volume.
- R10 (informal and errata) runs throughout.

## 15.1 What can slip and what cannot

- **The rename order (S0) cannot change.** A push of the book text to a public repository cannot be undone (08.6).
- **The vocabulary and the fidelity battery (S0 to S2) cannot slip.** Every later statement depends on them. A statement written on a vocabulary that later changes goes back to `stated`.
- **The pilot report (S3) can slip by one milestone, not more.** The whole plan after it rests on its measurements.
- **The volume milestones can slip, and their order can change.** If 7.1 and 7.2.1 go faster than Volume 2 (the bit tricks suit `bv_decide`), S7 moves before S6.
- **The HM exercises are the largest risk** (02.6). If the asymptotic toolkit is late, the HM exercises of each volume move to the next milestone, and the release notes say so. The M exercises and the others do not wait for them.
- **The MIX and MMIX programs are the second risk.** If a program proof costs more than the limit of 02.6, the programs of a volume are proved through the refinement from the algorithm, and the direct machine proofs are kept for the pilot programs.
- **The handbook can slip, in its own order** (11.10). The Solutions volumes come before the companion volumes when time is short, because they are the main product (11).

## 15.2 The budget

- **Agent budget.** It starts at 200 dollars a day (10.6). The S2 measurement sets the plan. The estimate of 10.6 (about 170,000 to 210,000 dollars at list price for G1 to G4 and the handbook drafts) fits the dates of S0 to S9 at an average of about 200 dollars a day. The owner raises the budget when the measured cost per proved node shows that it pays, or moves the dates.
- **Machines.**
  - The CI runners of `tamnd/taocp-lean` build the changed modules on each pull request and the full tree nightly (09.7). The full build grows to 2 to 4 hours on 32 cores [U].
  - The lab machine (32 cores, 13.6) from S1 on.
  - Rented time for E8 and E9 after a measurement.
- **People.** The statements need people more than the proofs do: the F6 signatures (06.6), the `informal` decisions, the errata checks and the handbook reviews. The plan assumes the owner plus two reviewers for Volume 1 from S1. The letters of Q-19 ask for them at S0. If fewer answer, the statements are signed more slowly, and the milestones move. The exit criteria do not change.
- **First measurements.** The cost per node by kind and rating band (S2) and the pilot report (S3) are exit criteria, so the later plan rests on numbers.
