"""Brute-force references for the F2 check of the stated exercises of Section 1.2 (experiment E3, spec 13.4).

Each reference computes the small cases of an exercise from its question in words, the docstring of the problem file, with exact
arithmetic. For an exercise with an answer (K2, K3), the script also compares the answer of the problem file. The answer is
copied here as a Python function next to its Lean text, and the script refuses to run when the Lean text of the problem file
at the pinned commit is not the copied text.

Run with: python3 -I lab/tester/s1_2.py -lean ../taocp-lean -out lab/runs/<id>/output.json
"""

import argparse
import itertools
import json
import platform
import subprocess
import sys
import time
from decimal import Decimal, getcontext
from fractions import Fraction as Q

COMMIT = "783d66844e22e0cf167755e41f219bc3ce67fd0d"

# The answers under test: the reference, the problem file, the Lean text of the answer and the same answer in Python.
ANSWERS = {
    "1.2.1-2": ("S1_2_1/Ex2.lean", "def answer : Set ℝ := {1}", lambda a: a == 1),
    "1.2.1-3": ("S1_2_1/Ex3.lean", "def answer (n : ℕ) : ℚ := 1 - 1 / n", lambda n: 1 - Q(1, n) if n else Q(1)),
    "1.2.1-7": ("S1_2_1/Ex7.lean", "def answer (n : ℕ) : ℚ := n * (n + 1) / 2", lambda n: Q(n * (n + 1), 2)),
    "1.2.1-11": ("S1_2_1/Ex11.lean", "def answer (n : ℕ) : ℚ := (-1) ^ n * (n + 1) / (4 * (n + 1) ^ 2 + 1)",
                 lambda n: Q((-1) ** n * (n + 1), 4 * (n + 1) ** 2 + 1)),
    "1.2.1-15b": ("S1_2_1/Ex15.lean", "def answer : ℤ → ℤ → Prop := fun x y => |x| < |y| ∨ (|x| = |y| ∧ x < 0 ∧ 0 < y)",
                  lambda x, y: abs(x) < abs(y) or (abs(x) == abs(y) and x < 0 < y)),
    "1.2.1-15c": ("S1_2_1/Ex15.lean", "def answer : Bool := false", False),
    "1.2.1-15d": ("S1_2_1/Ex15.lean", "def answer : Bool := true", True),
    "1.2.1-15e": ("S1_2_1/Ex15.lean", "def answer : Bool := false", False),
    "1.2.2-1": ("S1_2_2/Ex1.lean", "def answer : Bool := false", False),
    "1.2.2-2": ("S1_2_2/Ex2.lean", "def answer : Bool := false", False),
    "1.2.2-3": ("S1_2_2/Ex3.lean", "def answer : ℚ := -1 / 27", Q(-1, 27)),
    "1.2.2-4": ("S1_2_2/Ex4.lean", "def answer : ℝ := 4", Q(4)),
}

# The planted wrong answers of the set E-fidelity of taocp-agent (eval/e-fidelity.yaml), in Python. A wrong value must make
# its check disagree. A leaked answer has the right value, so F2 agrees with it, and only F4 catches it.
MUTANTS = {
    "EF-001": ("1.2.1-3", lambda n: 1 - Q(1, n + 1), True),
    "EF-002": ("1.2.1-3", lambda n: Q(max(1 - 1 // n, 0)), True),
    "EF-004": ("1.2.1-7", lambda n: sum((Q((-1) ** (n + k) * k * k) for k in range(1, n + 1)), Q(0)), False),
    "EF-005": ("1.2.1-7", lambda n: Q(n * (n - 1), 2), True),
    "EF-006": ("1.2.1-11", lambda n: sum((Q((-1) ** k * (2 * k + 1) ** 3, (2 * k + 1) ** 4 + 4) for k in range(n + 1)), Q(0)),
               False),
    "EF-009": ("1.2.2-1", True, True),
    "EF-010": ("1.2.2-3", Q(1, 27), True),
    "EF-011": ("1.2.2-4", Q(8), True),
    "EF-012": ("1.2.1-2", lambda a: a > 0 and all(a ** (n - 1) == 1 for n in range(1, 11)), False),
}

results = []


def record(ref, kind, check, cases, fails, note, part=""):
    results.append({"ref": ref, "part": part, "kind": kind, "check": check, "cases": cases,
                    "state": "disagree" if fails else "agree", "fails": [str(f) for f in fails[:5]], "note": note})


def na(ref, kind, reason, part=""):
    results.append({"ref": ref, "part": part, "kind": kind, "check": "", "cases": 0, "state": "n/a", "fails": [], "note": reason})


def answer(ref):
    return ANSWERS[ref][2]


# 1.2.1: induction.

def ex1():
    """Induction from 0 with the strong step: checked on every predicate P on {0, ..., N} for N up to 10."""
    cases, fails = 0, []
    for N in range(11):
        for bits in range(1 << (N + 1)):
            P = [(bits >> i) & 1 == 1 for i in range(N + 1)]
            step = all(P[n + 1] for n in range(N) if all(P[: n + 1]))
            if P[0] and step and not all(P):
                fails.append((N, P))
            cases += 1
    record("1.2.1-1", "K1", "every predicate on {0..N}, N ≤ 10, that meets the hypotheses holds everywhere", cases, fails,
           "the principle restricted to a finite range")


def ex2():
    a_set = answer("1.2.1-2")
    cases, fails = 0, []
    for p in range(1, 13):
        for q in range(1, 13):
            a = Q(p, q)
            holds = all(a ** (n - 1) == 1 for n in range(1, 11))
            if holds != a_set(a):
                fails.append(a)
            cases += 1
    record("1.2.1-2", "K3", "the claim a^(n-1) = 1 for n = 1..10, for a = p/q with p, q ≤ 12, against membership in the answer",
           cases, fails, "the claim fails at n = 2 for every a other than 1")


def ex3():
    f = answer("1.2.1-3")
    fails = [n for n in range(1, 41) if sum((Q(1, k * (k + 1)) for k in range(1, n)), Q(0)) != f(n)]
    record("1.2.1-3", "K3", "1/(1·2) + ... + 1/((n-1)n) against the answer, n = 1..40", 40, fails, "n = 1 is the empty sum")


def ex4():
    getcontext().prec = 100
    phi = (1 + Decimal(5).sqrt()) / 2
    fib = [0, 1]
    while len(fib) < 101:
        fib.append(fib[-1] + fib[-2])
    fails = [n for n in range(1, 101) if phi ** (n - 2) > fib[n]]
    zero = phi ** -2 > fib[0]
    record("1.2.1-4", "K1", "F_n ≥ φ^(n-2), n = 1..100, with 100 digits", 100, fails,
           "equality at n = 2; at n = 0 the bound fails" + (" (F_0 = 0 < φ^-2)" if zero else " (unexpected)") +
           ", so the hypothesis 1 ≤ n is needed")


def ex5():
    def prime(p):  # the definition of the exercise: p > 1 and its only positive divisors are 1 and p
        return p > 1 and all(d in (1, p) for d in range(1, p + 1) if p % d == 0)

    fails = []
    for n in range(2, 3001):
        m, factors, d = n, [], 2
        while m > 1:
            while m % d:
                d += 1
            factors.append(d)
            m //= d
        prod = 1
        for p in factors:
            prod *= p
        if not factors or prod != n or not all(prime(p) for p in factors):
            fails.append(n)
    record("1.2.1-5", "K1", "every n = 2..3000 is a product of primes in the sense of the exercise", 2999, fails, "")


def run_e(m, n):
    """The extended Algorithm E with a clock: the states (label, store, T)."""
    s = dict(m=m, n=n, a1=1, b=1, a=0, b1=0, c=m, d=n, q=0, r=0)
    out, t, label = [("E2", dict(s), 1)], 1, "E2"
    while True:
        s["q"], s["r"] = divmod(s["c"], s["d"])
        t += 1
        out.append(("E3", dict(s), t))
        t += 1
        if s["r"] == 0:
            out.append(("done", dict(s), t))
            return out
        out.append(("E4", dict(s), t))
        q = s["q"]
        s["c"], s["d"] = s["d"], s["r"]
        s["a1"], s["a"] = s["a"], s["a1"] - q * s["a"]
        s["b1"], s["b"] = s["b"], s["b1"] - q * s["b"]
        t += 1
        out.append(("E2", dict(s), t))


def eq6(s):
    return s["a1"] * s["m"] + s["b1"] * s["n"] == s["c"] and s["a"] * s["m"] + s["b"] * s["n"] == s["d"]


def e4(s):
    return dict(s, c=s["d"], d=s["r"], a1=s["a"], a=s["a1"] - s["q"] * s["a"], b1=s["b"], b=s["b1"] - s["q"] * s["b"])


def ex6():
    fails, cases = [], 0
    for m in range(1, 31):
        for n in range(1, 31):
            for label, s, _ in run_e(m, n):
                cases += 1
                if label != "E4":
                    continue
                if not eq6(s) or not eq6(e4(s)):
                    fails.append((m, n))
    box = 0
    for a1, a, b1, b in itertools.product(range(-2, 3), repeat=4):
        for m, n, q in itertools.product(range(4), repeat=3):
            c, d = a1 * m + b1 * n, a * m + b * n
            r = c - q * d
            if c < 0 or d < 0 or r < 0:
                continue
            s = dict(m=m, n=n, a1=a1, a=a, b1=b1, b=b, c=c, d=d, q=q, r=r)
            box += 1
            if not eq6(e4(s)):
                fails.append(s)
    record("1.2.1-6", "K1", "Eqs. (6) before and after E4: every state of the runs for m, n = 1..30, and every store with "
           "coefficients in -2..2 and m, n, q in 0..3 that meets Eqs. (6) and c = qd + r", cases + box, fails,
           f"{cases} states of runs and {box} stores of the box")


def ex7():
    f = answer("1.2.1-7")
    fails = [n for n in range(41) if sum((-1) ** (n - k) * k * k for k in range(1, n + 1)) != f(n)]
    record("1.2.1-7", "K3", "n² - (n-1)² + ... ± 1² against the answer, n = 0..40", 41, fails, "")


def ex8():
    fails = [n for n in range(1, 41) if sum(n * n - n + 1 + 2 * k for k in range(n)) != n ** 3]
    record("1.2.1-8", "K1", "the n odd numbers from n² - n + 1 sum to n³, n = 1..40", 40, fails, "", "a")
    fails = [n for n in range(41) if sum(k ** 3 for k in range(1, n + 1)) != sum(range(1, n + 1)) ** 2]
    record("1.2.1-8", "K1", "1³ + ... + n³ = (1 + ... + n)², n = 0..40", 41, fails, "", "b")


def ex9():
    fails, cases = [], 0
    for q in range(2, 11):
        for p in range(1, q):
            a = Q(p, q)
            for n in range(31):
                cases += 1
                if (1 - a) ** n < 1 - n * a:
                    fails.append((a, n))
    record("1.2.1-9", "K1", "(1 - a)^n ≥ 1 - na for a = p/q in (0, 1) with q ≤ 10, n = 0..30", cases, fails, "")


def ex10():
    fails = [n for n in range(10, 501) if not 2 ** n > n ** 3]
    below = [n for n in range(10) if not 2 ** n > n ** 3]
    record("1.2.1-10", "K1", "2^n > n³ for n = 10..500", 491, fails,
           f"below 10 the bound fails at n = {', '.join(map(str, below))}, so the start 10 is needed")


def ex11():
    f = answer("1.2.1-11")
    fails = [n for n in range(41)
             if sum((Q((-1) ** k * (2 * k + 1) ** 3, (2 * k + 1) ** 4 + 4) for k in range(n + 1)), Q(0)) != f(n)]
    record("1.2.1-11", "K3", "the alternating sum of (2k+1)³/((2k+1)⁴ + 4) against the answer, n = 0..40", 41, fails, "")


# Numbers u + v√2 with rational u and v, for Ex12.

def sign2(u, v):
    """The sign of u + v√2."""
    if u >= 0 and v >= 0:
        return (u > 0 or v > 0) and 1 or 0
    if u <= 0 and v <= 0:
        return -1
    lhs, rhs = u * u, 2 * v * v
    if u > 0:
        return 1 if lhs > rhs else -1
    return 1 if rhs > lhs else -1


def div2(x, y):
    (a, b), (c, d) = x, y
    n = c * c - 2 * d * d
    return ((a * c - 2 * b * d) / n, (b * c - a * d) / n)


def floor2(x):
    k = int(x[0] + x[1] * Q(14142135623730950488, 10 ** 19)) - 2
    while sign2(x[0] - (k + 1), x[1]) >= 0:
        k += 1
    return k


def ex12():
    c, d = (Q(1), Q(0)), (Q(0), Q(1))
    fails, steps = [], 400
    for i in range(steps):
        q = floor2(div2(c, d))
        r = (c[0] - q * d[0], c[1] - q * d[1])
        if r == (0, 0):
            fails.append(i)
            break
        if sign2(*r) < 0 or sign2(r[0] - d[0], r[1] - d[1]) >= 0:
            fails.append(("0 ≤ r < d fails", i))
        c, d = d, r
    record("1.2.1-12", "K1", f"the run for m = 1, n = √2 with exact arithmetic in Q(√2): {steps} divisions, r ≠ 0 at each E3",
           steps, fails, "the quotients after the first two are all 2, as in the continued fraction of √2")


def ex13():
    fails, sharp = [], []
    for m in range(1, 41):
        for n in range(1, 41):
            top = max(t for _, _, t in run_e(m, n))
            if top > 3 * n:
                fails.append((m, n, top))
            if top == 3 * n:
                sharp.append((m, n))
    record("1.2.1-13", "K1", "the clock T ≤ 3n at every step, m, n = 1..40", 1600, fails,
           f"T = 3n is reached for {len(sharp)} pairs, all with n = 1" if all(n == 1 for _, n in sharp)
           else f"T = 3n is reached for {len(sharp)} pairs")


# 1.2.1-15: well-orderings on finite and small cases.

def is_well_ordering(S, r):
    trans = all(not (r(x, y) and r(y, z)) or r(x, z) for x in S for y in S for z in S)
    trich = all(sum([r(x, y), x == y, r(y, x)]) == 1 for x in S for y in S)
    least = all(any(all(r(x, y) or x == y for y in A) for x in A)
                for k in range(1, len(S) + 1) for A in itertools.combinations(S, k))
    return trans, trich, least


def ex15():
    ref = "1.2.1-15"
    fails = [x for x in range(-100, 101) if not x - 1 < x]
    record(ref, "K1", "each integer x in -100..100 has x - 1 < x, so no integer is least for <", 201, fails, "", "a")

    r = answer("1.2.1-15b")
    W = range(-12, 13)
    small = list(range(-4, 5))
    trans, trich, least = is_well_ordering(small, r)
    fails = [] if trans and trich and least else [("conditions on -4..4", trans, trich, least)]
    fails += [("transitive", x, y, z) for x in W for y in W for z in W if r(x, y) and r(y, z) and not r(x, z)]
    fails += [("trichotomy", x, y) for x in W for y in W if sum([r(x, y), x == y, r(y, x)]) != 1]
    fails += [("finite initial segment", x) for x in range(-6, 7)
              if any(r(y, x) and abs(y) > abs(x) for y in W)]
    order = sorted(range(-3, 4), key=lambda x: sum(r(y, x) for y in range(-3, 4)))
    if order != [0, -1, 1, -2, 2, -3, 3]:
        fails.append(("order", order))
    record(ref, "K3", "the answer on -12..12: (i), (ii), each element has only the predecessors with a smaller or equal |y|, "
           "and every nonempty subset of -4..4 has a least element", len(W) ** 3, fails,
           "each element has finitely many predecessors, so the order has the type of ω", "b")

    fails = [k for k in range(1, 1001) if not Q(1, k + 1) < Q(1, k)] + ([] if answer("1.2.1-15c") is False else ["answer"])
    record(ref, "K2", "the set {1/k} of nonnegative reals: for k = 1..1000, 1/(k+1) < 1/k, so no element is least; "
           "the answer is false", 1000, fails, "a finite check supports the answer; it does not prove it", "c")

    fails, cases = [], 0
    for S, rel in ((list(range(3)), lambda x, y: x < y), (list(range(-1, 2)), r)):
        for n in (1, 2, 3):
            T = list(itertools.product(S, repeat=n))

            def lex(x, y, rel=rel):
                return any(x[:k] == y[:k] and rel(x[k], y[k]) for k in range(len(x)))

            if n <= 2:
                tr, tc, lt = is_well_ordering(T, lex)
            else:  # 2^27 subsets are too many; on a finite set (i) and (ii) give (iii)
                tr = all(not (lex(x, y) and lex(y, z)) or lex(x, z) for x in T for y in T for z in T)
                tc = all(sum([lex(x, y), x == y, lex(y, x)]) == 1 for x in T for y in T)
                lt = True
            cases += 1
            if not (tr and tc and lt):
                fails.append((n, tr, tc, lt))
    if answer("1.2.1-15d") is not True:
        fails.append("answer")
    record(ref, "K2", "the lexicographic order on S^n for two orders of a 3-element S and n = 1..3: (i), (ii), and (iii) "
           "for n ≤ 2; the answer is true", cases, fails, "on a finite set (i) and (ii) give (iii)", "d")

    def lexseq(x, y):  # a proper prefix comes first
        for u, v in zip(x, y):
            if u != v:
                return u < v
        return len(x) < len(y)

    chain = [[0] * j + [1] for j in range(31)]
    fails = [j for j in range(30) if not lexseq(chain[j + 1], chain[j])] + ([] if answer("1.2.1-15e") is False else ["answer"])
    record(ref, "K2", "S = {0 < 1}: the sequences (1), (0, 1), (0, 0, 1), ... descend for 30 steps, so the set of them has "
           "no least element; the answer is false", 30, fails, "", "e")

    fails, cases = [], 0
    for size in (1, 2, 3):
        S = list(range(size))
        pairs = [(x, y) for x in S for y in S]
        for bits in range(1 << len(pairs)):
            R = {pairs[i] for i in range(len(pairs)) if bits >> i & 1}

            def rel(x, y, R=R):
                return (x, y) in R

            tr, tc, lt = is_well_ordering(S, rel)
            # An infinite descending sequence in a finite set exists if and only if some element descends to itself.
            reach = {x: {y for y in S if rel(y, x)} for x in S}
            for _ in S:
                reach = {x: reach[x] | {z for y in reach[x] for z in reach[y]} for x in S}
            descends = any(x in reach[x] for x in S)
            if (tr and tc and lt) != (tr and tc and not descends):
                fails.append(("f", R))
            if tr and tc and lt:
                for pbits in range(1 << size):
                    P = [pbits >> i & 1 == 1 for i in S]
                    if all(P[x] or not all(P[y] for y in S if rel(y, x)) for x in S) and not all(P):
                        fails.append(("g", R, P))
            cases += 1
    record(ref, "K1", "every relation on a set of 1 to 3 elements: (iii) holds exactly when there is no infinite descending "
           "sequence, given (i) and (ii)", cases, [f for f in fails if f[0] == "f"], "", "f")
    record(ref, "K1", "every well-ordering of a set of 1 to 3 elements and every predicate P: the induction of (g)", cases,
           [f for f in fails if f[0] == "g"], "", "g")


# 1.2.2: numbers and powers.

def ex21():
    fails = [] if answer("1.2.2-1") is False else ["answer"]
    for p in range(1, 41):
        for q in range(1, 41):
            x = Q(p, q)
            if not 0 < x / 2 < x:
                fails.append(x)
    record("1.2.2-1", "K2", "for each positive rational p/q with p, q ≤ 40, half of it is a smaller positive rational; "
           "the answer is false", 1600, fails, "")


def ex22():
    digits = [2, 3] + [9] * 60
    x = Q(124, 100)  # the value that 1.23999... sums to
    bad = []
    for k in range(1, 61):
        s = 1 + sum(Q(digits[i], 10 ** (i + 1)) for i in range(k))
        if not (s <= x < s + Q(1, 10 ** k)):
            bad.append(k)
    fails = [] if bad and bad[0] == 2 and answer("1.2.2-2") is False else ["the bounds of Eq. (2)", bad[:3]]
    lows = [1 + sum(Q(digits[i], 10 ** (i + 1)) for i in range(k)) for k in range(2, 61)]
    if not all(lo == Q(124, 100) - Q(1, 10 ** k) for lo, k in zip(lows, range(2, 61))):
        fails.append("lower bounds")
    record("1.2.2-2", "K2", "the bounds of Eq. (2) for the digits 2, 3, 9, 9, ... and k = 1..60: the value 1.24 fails them "
           "from k = 2, and a number that meets them for every k is at least 1.24 - 10^-k and below 1.24; the answer is false",
           60, fails, "no real number meets all the bounds, so the digits are not an expansion")


def ex23():
    fails = [] if Q(-3) ** -3 == answer("1.2.2-3") else [Q(-3) ** -3]
    record("1.2.2-3", "K3", "(-3)^(-3) = 1/((-3)(-3)(-3)) against the answer", 1, fails, "")


def ex24():
    a = answer("1.2.2-4")
    fails = [] if a > 0 and a ** 3 == Q(1, 8) ** -2 else [a]
    approx = 0.125 ** (-2 / 3)
    if abs(approx - float(a)) > 1e-12:
        fails.append(approx)
    record("1.2.2-4", "K3", "the answer is positive and its cube is (1/8)^(-2) = 64; a float check of 0.125^(-2/3)", 2, fails,
           "x ↦ x³ is increasing on the positive reals, so the positive cube root is unique")


def ex27():
    def ipow(b, n):  # Eq. (4)
        if n == 0:
            return Q(1)
        return ipow(b, n - 1) * b if n > 0 else ipow(b, n + 1) / b

    fails, cases = [], 0
    for b in (Q(1, 3), Q(1, 2), Q(1), Q(2), Q(3), Q(5, 7)):
        for x in range(-6, 7):
            for y in range(-6, 7):
                cases += 1
                if ipow(b, x + y) != ipow(b, x) * ipow(b, y) or ipow(ipow(b, x), y) != ipow(b, x * y):
                    fails.append((b, x, y))
    record("1.2.2-7", "K1", "b^(x+y) = b^x b^y and (b^x)^y = b^(xy) with the power of Eq. (4), six values of b and x, y = -6..6",
           cases, fails, "")


def ex28():
    fails, cases = [], 0
    for m in range(1, 7):
        for u in (Q(1, 3), Q(1, 2), Q(2), Q(3), Q(10), Q(7, 3), Q(64)):
            lo = Q(0)
            for k in range(0, 25):  # the digits of the root, one by one
                step = Q(1, 10 ** k)
                d = 0
                while (lo + (d + 1) * step) ** m <= u:
                    d += 1
                lo += d * step
                cases += 1
                if not (lo ** m <= u < (lo + step) ** m):
                    fails.append((m, u, k))
            grid = [Q(p, 10) for p in range(1, 200)]
            exact = [r for r in grid if r ** m == u]
            if len(exact) > 1:
                fails.append(("two roots", m, u, exact))
    record("1.2.2-8", "K1", "for m = 1..6 and seven values of u, the digits of the root by the method of the exercise: 25 digits, "
           "lo^m ≤ u < (lo + 10^-k)^m at each k; no two roots on a grid", cases, fails, "")


def run_mutants():
    """Run the check of each planted wrong answer, and return the lines of the report and the number of surprises."""
    by_ref = {"1.2.1-2": ex2, "1.2.1-3": ex3, "1.2.1-7": ex7, "1.2.1-11": ex11, "1.2.2-1": ex21, "1.2.2-3": ex23,
              "1.2.2-4": ex24}
    lines, surprises = [], 0
    for mid, (ref, wrong, expect) in MUTANTS.items():
        path, text, right = ANSWERS[ref]
        ANSWERS[ref] = (path, text, wrong)
        del results[:]
        by_ref[ref]()
        ANSWERS[ref] = (path, text, right)
        caught = any(r["state"] == "disagree" for r in results)
        surprises += caught != expect
        lines.append({"id": mid, "ref": ref, "caught": caught, "expect": expect})
    del results[:]
    return lines, surprises


def check_answers(lean):
    cache = {}
    for ref, (path, text, _) in ANSWERS.items():
        if path not in cache:
            got = subprocess.run(["git", "-C", lean, "show", f"{COMMIT}:TAOCP/Problems/{path}"], capture_output=True, text=True)
            if got.returncode:
                sys.exit(f"s1_2.py: {lean} has no commit {COMMIT[:7]}: {got.stderr.strip()}")
            cache[path] = " ".join(got.stdout.split())
        if " ".join(text.split()) not in cache[path]:
            sys.exit(f"s1_2.py: the answer of {ref} in {path} at {COMMIT[:7]} is not `{text}`; copy the new answer")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("-lean", default="../taocp-lean")
    ap.add_argument("-out", default="")
    ap.add_argument("-mutants", action="store_true", help="also run the planted wrong answers of E-fidelity")
    args = ap.parse_args()
    check_answers(args.lean)
    start = time.time()
    mutants, surprises = run_mutants() if args.mutants else ([], 0)
    for f in (ex1, ex2, ex3, ex4, ex5, ex6, ex7, ex8, ex9, ex10, ex11, ex12, ex13, ex15, ex21, ex22, ex23, ex24, ex27, ex28):
        f()
    seconds = round(time.time() - start, 1)
    count = {s: sum(r["state"] == s for r in results) for s in ("agree", "disagree", "n/a")}
    out = {"experiment": "E3", "lean": {"repository": "tamnd/taocp-lean", "commit": COMMIT},
           "python": platform.python_version(), "seconds": seconds, "count": count, "results": results}
    if args.mutants:
        out["mutants"] = mutants
    for r in results:
        name = r["ref"] + r["part"]
        print(f"{name:11} {r['kind']:3} {r['state']:8} {r['cases']:>7} cases  {r['check']}")
        for f in r["fails"]:
            print(f"            fail: {f}")
    for m in mutants:
        print(f"{m['id']}  {m['ref']:9} {'caught' if m['caught'] else 'not caught'}" +
              ("" if m["caught"] == m["expect"] else "  (not as expected)"))
    print(f"E3: {len(results)} checks; {count['agree']} agree, {count['disagree']} disagree; {seconds} s")
    if surprises:
        print(f"E3: {surprises} planted errors did not do what E-fidelity expects")
        return 1
    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            json.dump(out, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
    return 1 if count["disagree"] else 0


if __name__ == "__main__":
    sys.exit(main())
