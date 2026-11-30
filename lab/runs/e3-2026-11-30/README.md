# E3, the first run: F2 for the stated exercises of Section 1.2

Experiment E3 of spec 13.4 checks the small cases of every exercise of kind K1 to K4 of Section 1.2 with a brute force. This first run covers the 20 exercises that taocp-lean states at commit 783d668. The other exercises of Section 1.2 have no statement yet, and most have no accepted kind, so they are not in the run.

The spec is `lab/specs/e3-s1-2-f2.yaml`. The program is `lab/tester/s1_2.py`. The record is `record.yaml` and the full output is `output.json`.

## The result

The run has 27 checks: one for each exercise, and one for each part of 1.2.1-8 and 1.2.1-15. All 27 agree, and none disagrees. The arithmetic is exact (fractions of Python, and numbers u + v√2 for 1.2.1-12), except for 1.2.1-4, which uses 100 decimal digits.

| Exercise | Kind | The check | Cases |
|---|---|---|---|
| 1.2.1-1 | K1 | every predicate on {0, ..., N}, N ≤ 10, that meets the hypotheses holds everywhere | 4094 |
| 1.2.1-2 | K3 | the claim for a = p/q with p, q ≤ 12 and n = 1 to 10, against the answer {1} | 144 |
| 1.2.1-3 | K3 | the sum for n = 1 to 40 against the answer | 40 |
| 1.2.1-4 | K1 | F_n ≥ φ^(n-2) for n = 1 to 100 | 100 |
| 1.2.1-5 | K1 | every n = 2 to 3000 is a product of primes in the sense of the exercise | 2999 |
| 1.2.1-6 | K1 | Eqs. (6) before and after E4, on the runs for m, n ≤ 30 and on a box of stores | 17941 |
| 1.2.1-7 | K3 | the alternating sum for n = 0 to 40 against the answer | 41 |
| 1.2.1-8 | K1 | (a) for n = 1 to 40 and (b) for n = 0 to 40 | 81 |
| 1.2.1-9 | K1 | a = p/q in (0, 1) with q ≤ 10, and n = 0 to 30 | 1395 |
| 1.2.1-10 | K1 | n = 10 to 500 | 491 |
| 1.2.1-11 | K3 | the alternating sum for n = 0 to 40 against the answer | 41 |
| 1.2.1-12 | K1 | 400 divisions of the run for m = 1 and n = √2, and r ≠ 0 at each test | 400 |
| 1.2.1-13 | K1 | the clock T ≤ 3n at each step, for m, n = 1 to 40 | 1600 |
| 1.2.1-15 | K1, K2, K3 | the seven parts: small cases, finite sets and the chains of (c) and (e) | 17922 |
| 1.2.2-1 | K2 | half of each positive p/q with p, q ≤ 40 is smaller and positive | 1600 |
| 1.2.2-2 | K2 | the bounds of Eq. (2) for the digits 2, 3, 9, 9, ... and k = 1 to 60 | 60 |
| 1.2.2-3 | K3 | the value against the answer | 1 |
| 1.2.2-4 | K3 | the answer is positive and its cube is 64 | 2 |
| 1.2.2-7 | K1 | the two laws with the power of Eq. (4), six values of b, x and y from -6 to 6 | 1014 |
| 1.2.2-8 | K1 | 25 digits of the root by the method of the exercise, m = 1 to 6 and seven values of u | 1050 |

The run found these facts about the statements:
- 1.2.1-4: the bound fails at n = 0, because F_0 = 0. So the hypothesis 1 ≤ n is needed.
- 1.2.1-10: the bound fails for n = 2 to 9. So the start at 10 is needed. This agrees with the battery.
- 1.2.1-13: the bound 3n is reached, by 73 pairs (m, n) of the range. So the bound is sharp.

## Compared with the battery

The battery of taocp-lean has an F2 theorem for 14 of the 20 exercises, and F2 is n/a for 6: 1.2.1-1, 1.2.1-4, 1.2.1-5, 1.2.1-12, 1.2.2-7 and 1.2.2-8. E3 gives small cases for all 6. The ranges of E3 are also larger: for example n up to 40 in place of 8.

## The planted wrong answers

With `-mutants`, the program runs again with each planted wrong answer of the set E-fidelity of taocp-agent (`eval/e-fidelity.yaml`) in place of the answer.

| Planted error | Exercise | The change | E3 |
|---|---|---|---|
| EF-001 | 1.2.1-3 | off by one | caught |
| EF-002 | 1.2.1-3 | a truncated subtraction | caught |
| EF-005 | 1.2.1-7 | off by one | caught |
| EF-009 | 1.2.2-1 | true in place of false | caught |
| EF-010 | 1.2.2-3 | 1/27 in place of -1/27 | caught |
| EF-011 | 1.2.2-4 | 8 in place of 4 | caught |
| EF-004 | 1.2.1-7 | a leaked answer | agrees, as expected |
| EF-006 | 1.2.1-11 | a leaked answer | agrees, as expected |
| EF-012 | 1.2.1-2 | a leaked answer | agrees, as expected |

`taocp eval fidelity` finds no Lean check that reads the answer of EF-009 and of EF-011, so the battery misses them. E3 catches both. A leaked answer has the right value, so F2 cannot catch it, and only F4 can. `scripts/f4.py` catches EF-004 and EF-006 but not EF-012. That miss is a bug in F4.

## The limits of this run

- **This is not the two-sided check of spec 10.3.** The spec asks for the `tester` role, a model of another provider that sees the question in words and the kind, and never the Lean statement. That role has no prompt yet, and `agent.yaml` lists no provider for it, so it did not run. A worker session of the project (Claude Opus 5.5) wrote the references. It worked from the docstrings of the problem files, which are in the project's own words, but it had seen the Lean statements and the F2 theorems. So a wrong statement that the worker also got wrong in the same way can pass. Run E3 again with the `tester` role when it exists.
- No book text was read for this run, and the files have none.
- For a K2 or K3 exercise, the program has a copy of each answer in Python. Before it runs, it checks that the Lean text of each answer at the commit is the text next to the copy. It refuses to run when the text differs.
- A finite check is data, not a proof (spec 13.8). For 1.2.1-15 (c) and (e) and for 1.2.2-1 and 1.2.2-2, the check supports the answer and does not prove it. No status changes because of this run.
