"""exhaust2.py -- the two statements of twofac-lean tried by exhaustion on small cases, from their Lean text and the library's
definition of BadAt, in a program of my own (Noon, 28 November 2026).  Divisibility by Phi_d is exact, in whole numbers (bad_at of
lean-union-try-28nov-agent2.py, loaded by its path).      python -I exhaust2.py
  with a = #{k : e_k mod d = x mod d} and m the number of elements,
  1 card_badAt_le_choose_mul_choose          d odd, d > 1, a < m:   #{eps : Phi_d | P e eps} <= C(a, a div 2) C(m - a, (m - a) div 2)
  2 card_badAt_le_choose_mul_choose_of_odd   d odd, any x:          the same bound
and, as a trial that can fail, the same bound asked of even d, where the auditor says it breaks."""
import itertools, random, sys, os, importlib.util
from math import comb
_p = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lean-union-try-28nov-agent2.py')
_sp = importlib.util.spec_from_file_location('union_exhaust', _p); _u = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_u); bad_at = _u.bad_at
def trial(seed, trials, ds):
    rnd = random.Random(seed); n1 = n2 = eq = over = 0; worst = None; seen_a = set()
    for t in range(trials):
        d = rnd.choice(ds); m = rnd.randint(0, 10); x = rnd.randrange(3 * d)
        kind = rnd.randrange(4)                      # how the exponents are drawn: anywhere; mostly in the class of x; in two classes; all in the class
        e = [rnd.randrange(4 * d) if kind == 0 else (x + d * rnd.randrange(4)) if kind == 3 or (kind == 1 and rnd.random() < 0.7) else rnd.choice([x, x + 1]) + d * rnd.randrange(3) if kind == 2 else rnd.randrange(4 * d) for _ in range(m)]
        a = sum(1 for v in e if v % d == x % d); bound = comb(a, a // 2) * comb(m - a, (m - a) // 2)
        bad = sum(1 for eps in itertools.product((False, True), repeat=m) if bad_at(e, eps, d)); seen_a.add((a, m - a))
        n2 += 1; n1 += d > 1 and a < m
        if bad > bound: over += 1; worst = worst or (d, e, x, a, bad, bound)
        eq += bad == bound and bad > 0
    return n1, n2, eq, over, worst, len(seen_a)
if __name__ == '__main__':
    n1, n2, eq, over, worst, kinds = trial('noon-TF-1', 6000, [1, 3, 5, 7, 9, 15, 21])
    print('odd d (1, 3, 5, 7, 9, 15, 21), 0 to 10 elements, x anywhere, exponents drawn four ways: %d cases, of which %d with d > 1 and a < m (the first statement); %d pairs (a, m - a) met; above the bound: %d; equality with some signing bad: %d' % (n2, n1, kinds, over, eq))
    if worst: print('   FIRST CASE ABOVE THE BOUND:', worst)
    m1, m2, eq2, over2, worst2, k2 = trial('noon-TF-2', 1500, [2, 4, 6, 10])
    print('the same bound asked of even d (2, 4, 6, 10), where the statements do not claim it: %d cases, above the bound in %d; the first: d = %s, exponents %s, x = %s, a = %s: %s bad against %s' % ((m2, over2) + (worst2 if worst2 else ('-',) * 6)))
    e = [0, 1]; b = sum(1 for eps in itertools.product((False, True), repeat=2) if bad_at(e, eps, 2)); assert b == 2 and comb(1, 0) * comb(1, 0) == 1
    print('by hand: exponents 0, 1 at d = 2, x = 0: a = 1, the bound is 1, and two signings (++ and --) are bad')
    sys.exit(1 if over else 0)
