"""Theorem F, the pattern 15 at d = 45 = 9*5 (and the pattern 21 at d = 63): decorations 3*D' with D' on Z_15 (Z_21)
shaped so that the event is possible, with 0 to 3 further elements that are not multiples of 3.  Event: v_d exists and
is the value neither at d/3 nor at d/p.  Bounds: 2^-(p-1) if the first level of 3 is not live (not both classes 1, 2
modulo 3 occupied: the rank of 9 is 1, pattern 3*p), and the first text's 2^-(N-2) with N = 3 + p - 1 if it is live
(pattern 9*p).  usage: test_f.py seed"""
import sys, random
from fractions import Fraction
from kval import values

def run(p, seed, per):
    rnd = random.Random(seed); L = 9 * p; d = L
    c = dict(dec=0, pos=0, eq=0, live1=0, pos_live1=0, one_cell=0, more_cells=0); big = Fraction(0); big_live = Fraction(0)
    while c['dec'] < per:
        a = [rnd.choice((0, 0, 1, -1)) for _ in range(3)]; bb = [rnd.choice((0, 0, 0, 1, -1)) for _ in range(p)]
        D1 = []
        for b in range(1, 3 * p):
            D1 += [b] * abs(a[b % 3] + bb[b % p])
        extra = rnd.choice((0, 0, 1, 2, 2, 3, 4))
        if not 4 <= len(D1) <= 13 - extra: continue
        D = [3 * b for b in D1]
        if extra:
            side = [y for y in range(L) if y % 3]
            if rnd.random() < 0.5: D += [rnd.choice(side)] * extra
            else: D += [rnd.choice(side) for _ in range(extra)]
        ds, ok, val = values(L, D); n2 = ok[0].shape[0]
        i = ds.index(d); i3 = ds.index(d // 3); ip = ds.index(d // p)
        A = ok[i] & ~(ok[i3] & (val[i3] == val[i])) & ~(ok[ip] & (val[ip] == val[i]))
        sh = Fraction(int(A.sum()), n2); c['dec'] += 1; c['pos'] += sh > 0
        classes = {b % 3 for b in D} | {0}; live1 = len(classes) == 3
        c['one_cell'] += len(classes) == 1; c['more_cells'] += len(classes) > 1
        if live1:
            c['live1'] += 1; c['pos_live1'] += sh > 0; big_live = max(big_live, sh)
            assert sh <= Fraction(1, 2 ** (p)), ("9p bound fails", L, D, sh)
        else:
            assert sh <= Fraction(1, 2 ** (p - 1)), ("3p bound fails", L, D, sh)
            c['eq'] += sh == Fraction(1, 2 ** (p - 1)); big = max(big, sh)
    print(f"Z_{L}, d = {d}: {c}; first level of 3 not live: largest share {big} (bound {Fraction(1, 2 ** (p - 1))}); live: {big_live} (bound {Fraction(1, 2 ** p)})")

if __name__ == '__main__':
    seed = int(sys.argv[1]); run(5, seed, 2000); run(7, seed, 400); print("NO FAILURE")
