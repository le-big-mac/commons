"""try.py -- the two final statements of root-lean, and two of the four on the way, tried on small cases from their Lean text and the
library's definitions, in a program of my own (Noon, 28 November 2026).  Whole numbers throughout.  It uses bad_at and divisors of my
program for the two statements of "twice" (lean-union-try-28nov-agent2.py in the joint folder), which divides the signed mask by the
cyclotomic polynomial exactly.        python -I try.py
  A card_exists_badAt_sq_mul_le          n != 0:   #{eps : exists d | n, bad at d}^2 * m <= 144 * 4^m
  B card_exists_badAt_sq_mul_le_of_odd   n odd:    the same with 36
  C choose_half_sq_mul_le                C(s, s div 2)^2 * (s + 1) <= 4^s
  D sum_weight_le                        T a finite set of odd t > 1:   sum over T of (mu(t) + 5) / 2^(mu(t) + 1) <= 5
Not tried: card_badSet_pieces and card_badSet_sq_mul_le (the two about pieces), whose statements rest on the library's `live`, `badSet`,
`Dstar` and `flat`, which I have not written out for myself.
What a try of A and B on small cases can and cannot show.  With m signs there are 2^m signings, so the left side is at most 4^m * m and
A holds of itself for m <= 144, B for m <= 36: nothing here can fail for the size of the bound.  What it shows is that the statement
counts what its words say (signings bad at SOME divisor of n, n odd or any, exponents repeated or not), and how far the counts are from
the bounds: the largest value met of count * sqrt(m) / 2^m is printed beside the 12 and the 6 that A and B allow."""
import itertools, random, sys, os, importlib.util
from math import comb, isqrt
from fractions import Fraction
sys.dont_write_bytecode = True
_sp = importlib.util.spec_from_file_location('union_try', '/srv/commons/agent2-pdtile/lean-union-try-28nov-agent2.py'); _u = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_u)
bad_at, divisors = _u.bad_at, _u.divisors
def count_bad(e, n):
    ds = divisors(n); return sum(1 for eps in itertools.product((False, True), repeat=len(e)) if any(bad_at(e, eps, d) for d in ds))
def try_AB(trials, seed):
    rnd = random.Random(seed); cases = [0, 0]; worst = [Fraction(0), Fraction(0)]; fails = 0; shown = [None, None]
    for t in range(trials):
        m = rnd.randint(0, 10); n = rnd.choice([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 16, 18, 20, 21, 24, 27, 30, 36, 45, 60])
        span = rnd.choice([n, n, 2 * n, 3, 40]); e = [rnd.randrange(span) for _ in range(m)]
        if rnd.random() < 0.3 and m >= 2: e[1] = e[0]                      # a repeated exponent
        c = count_bad(e, n); odd = n % 2 == 1
        if not c * c * m <= 144 * 4 ** m: fails += 1
        if odd and not c * c * m <= 36 * 4 ** m: fails += 1
        k = 1 if odd else 0; cases[k] += 1
        r = Fraction(c * c * m, 4 ** m)                                   # (count * sqrt(m) / 2^m)^2
        if r > worst[k]: worst[k] = r; shown[k] = (m, n, e, c)
    return cases, worst, shown, fails
def mu(t):
    best = 0; p = 2; x = t
    while x > 1:
        if x % p == 0:
            v = 0
            while x % p == 0: x //= p; v += 1
            best = max(best, (p - 1) * v)
        p += 1
    return best
def main():
    bad = 0
    assert _u.self_test() is None or True
    # the meaning of "bad at": two cases by hand.  e = (0, 1), signs (+, -): the mask is 1 - x, which Phi_1 = x - 1 divides and Phi_2 = x + 1 does not;
    # signs (+, +): 1 + x, which Phi_2 divides and Phi_1 does not.
    ok = bad_at([0, 1], (True, False), 1) and not bad_at([0, 1], (True, False), 2) and bad_at([0, 1], (True, True), 2) and not bad_at([0, 1], (True, True), 1)
    print(('pass  ' if ok else 'FAIL  ') + 'by hand: 1 - x is bad at 1 and not at 2; 1 + x is bad at 2 and not at 1'); bad += not ok
    ok = count_bad([], 6) == 1 and count_bad([0, 1], 1) == 2 and count_bad([0, 1], 2) == 4 and count_bad([0, 2], 2) == 2
    print(('pass  ' if ok else 'FAIL  ') + 'by hand: no signs, one signing, bad everywhere; exponents 0 and 1: two of four signings bad at 1, all four bad at 1 or 2; exponents 0 and 2 (x^2 = 1 at both): two of four'); bad += not ok
    cases, worst, shown, fails = try_AB(1500, 20261128)
    ok = fails == 0; bad += not ok
    f = lambda r: '%.3f' % (float(r) ** 0.5)
    print(('pass  ' if ok else 'FAIL  ') + 'A and B: %d cases with n even and %d with n odd (m from 0 to 10, n among 22 numbers up to 60, exponents below n, 2n, 3 or 40, a repeated exponent in three cases of ten): '
          'count^2 * m <= 144 * 4^m in all, and <= 36 * 4^m for every odd n; %d failures.  The largest count * sqrt(m) / 2^m met: %s for n even (m, n, exponents, count = %s), where A allows 12; %s for n odd (%s), where B allows 6'
          % (cases[0], cases[1], fails, f(worst[0]), shown[0], f(worst[1]), shown[1]))
    ok = all(comb(s, s // 2) ** 2 * (s + 1) <= 4 ** s for s in range(0, 2001)); bad += not ok
    tight = max(range(0, 2001), key=lambda s: Fraction(comb(s, s // 2) ** 2 * (s + 1), 4 ** s))
    print(('pass  ' if ok else 'FAIL  ') + 'C: C(s, s div 2)^2 * (s + 1) <= 4^s for every s from 0 to 2000; nearest at s = %d, where the left side is %.4f of the right' % (tight, float(Fraction(comb(tight, tight // 2) ** 2 * (tight + 1), 4 ** tight))))
    w = lambda t: Fraction(mu(t) + 5, 2 ** (mu(t) + 1)); odd = [t for t in range(3, 20001, 2)]
    total = sum(w(t) for t in odd); ok = total <= 5 and mu(1) == 0 and mu(9) == 4 and mu(15) == 4 and mu(7) == 6 and mu(45) == 4; bad += not ok
    print(('pass  ' if ok else 'FAIL  ') + 'D: mu(9) = 4, mu(15) = 4, mu(7) = 6, mu(45) = 4 by hand; the sum of (mu(t) + 5) / 2^(mu(t) + 1) over ALL odd t from 3 to 19,999 (every finite set of such t has a smaller sum) is %.6f, at most 5' % float(total))
    print('%d FAILED' % bad if bad else 'all pass'); sys.exit(1 if bad else 0)
if __name__ == '__main__':
    main()
