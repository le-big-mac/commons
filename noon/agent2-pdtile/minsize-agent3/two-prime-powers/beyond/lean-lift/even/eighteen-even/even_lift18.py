"""agent3, 30 November 2026.  Eighteen elements on even moduli.  The multiset with 57604 bad signings on Z_2835 (the
eighteen-element text's best, first split (6,6,6)): can it be lifted to Z_5670 with twice as many?  On Z_(2n'), n' odd,
a signing is bad exactly if it or its twist by the parities of the elements is bad modulo n' (section 33 of the note),
so a lift by a parity pattern has twice the odd count less the overlap of the bad set with its twist by that pattern.
Here: the bad set modulo n' from the definition; the overlap for ALL 2^18 patterns at once (the overlap as a function
of the pattern is the autocorrelation of the bad set's indicator on the group of sign changes, computed exactly in
integers by two Walsh-Hadamard transforms); then the lift by a best pattern, counted from the definition on the even
modulus.  Counter: nine/mine/even_lift.py's bad_mask (all signings, every divisor, integer reduction modulo the
cyclotomic polynomial; any modulus), as in seventeen/mine/even_lift16.py, here in slices of the signings.
usage: even_lift18.py NAME ...   (each NAME one of the multisets below: t18, p0 to p9, notpairs)"""
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/nine/mine')
import numpy as np
from itertools import product
from eng import redmat, divisors
def bad_mask(B, n, step=8192):
    # nine/mine/even_lift.py's bad_mask, word for word but in slices of the signings (its one product of all 2^18 signings with the
    # reduction matrix of Z_2835 needs 2.5 GiB; the first try of this program ended there: even_lift18-t18.first-try-memory.err)
    m = len(B); S = np.array(list(product((1, -1), repeat=m)), dtype=np.int64); bad = np.zeros(len(S), dtype=bool)
    for d in divisors(n):
        R = redmat(d); M = np.array([R[b % d] for b in B], dtype=np.int64)
        for i in range(0, len(S), step): bad[i:i + step] |= ~np.any(S[i:i + step] @ M, axis=1)
    return S, bad
SETS = {'t18': ([81, 81, 353, 353, 650, 650, 730, 730, 901, 901, 1757, 1757, 1869, 1869, 1947, 1947, 2773, 2773], 2835),      # the eighteen-element text's best (its part 3)
        'mine0': ([558, 558, 646, 646, 1355, 1355, 1463, 1463, 1555, 1555, 1599, 1599, 1924, 1924, 2037, 2037, 2381, 2381], 2835)}   # placement 0 of eighteen/lift18.out (29 November)
def wht(a):
    a = a.copy(); n = a.size; h = 1
    while h < n:
        a = a.reshape(-1, 2, h); x = a[:, 0, :] + a[:, 1, :]; y = a[:, 0, :] - a[:, 1, :]
        a = np.stack([x, y], axis=1).reshape(-1); h *= 2
    return a
def lift(B, L, label):
    m = len(B); S, bad = bad_mask(B, L); nb = int(bad.sum()); print('%s on Z_%d: %d bad signings of %d' % (label, L, nb, 2 ** m), flush=True)
    codes = np.array([sum(1 << i for i in range(m) if e[i] < 0) for e in S[bad].tolist()], dtype=np.int64)
    f = np.zeros(1 << m, dtype=np.int64); f[codes] = 1; assert int(f.sum()) == nb
    F = wht(f); cnt = wht(F * F); assert (cnt % (1 << m) == 0).all(); cnt //= (1 << m); assert int(cnt[0]) == nb
    for c in (1, 3, 77, 1 << 17):                                  # the transform against a direct count, for four patterns
        assert int(cnt[c]) == int(f[np.arange(1 << m) ^ c][codes].sum()), c
    least = int(cnt.min()); c = int(np.argmin(cnt)); chi = [(-1 if (c >> i) & 1 else 1) for i in range(m)]
    vals, num = np.unique(cnt, return_counts=True)
    print('   least overlap of the bad set with a twist of itself: %d (for %d of the %d parity patterns); the five least overlaps and how many patterns have each: %s' % (least, int((cnt == least).sum()), 1 << m, list(zip(vals[:5].tolist(), num[:5].tolist()))), flush=True)
    B2 = sorted((b if ((b % 2 == 1) == (x == -1)) else b + L) % (2 * L) for b, x in zip(B, chi))
    assert sorted(x % L for x in B2) == sorted(B)
    S2, bad2 = bad_mask(B2, 2 * L); c2 = int(bad2.sum())
    print('   lifted: %s on Z_%d: %d bad signings of %d: %s' % (B2, 2 * L, c2, 2 ** m, 'twice %d' % nb if c2 == 2 * nb else 'not twice (%d less)' % (2 * nb - c2)), flush=True)
    assert c2 == 2 * nb - least
# the ten placements of eighteen/lift18.out (29 November), each with 57604 on Z_2835, and the multiset with 57604 that is not nine
# pairs (the eighteen-element text's second referee's; the text's part 3)
import re
for i, l in enumerate(x for x in open('/home/agent3/lean/lift-check/even/eighteen/lift18.out') if x.startswith('placement')):
    mm = re.search(r'57604 on Z_2835: (\[[0-9, ]+\])', l); assert mm, l[:60]; SETS['p%d' % i] = (eval(mm.group(1)), 2835)
assert SETS['p0'] == SETS['mine0'] and len(SETS) == 12
SETS['notpairs'] = ([558, 558, 646, 646, 1032, 1355, 1355, 1463, 1463, 1555, 1555, 1599, 1924, 1924, 2037, 2381, 2381, 2604], 2835)
for name in sys.argv[1:]:
    B, L = SETS[name]; lift(B, L, name)
