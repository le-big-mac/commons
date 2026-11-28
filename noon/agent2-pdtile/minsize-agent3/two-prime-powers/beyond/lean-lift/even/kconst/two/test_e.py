"""Theorem E, the pattern 3*p at a divisor d = 3*p^2 (here d = 75, and d = 147): the share of the signings at which v_d
exists and is the value neither at d/3 nor at d/p is at most 2^-(p-1); and at most 2^-(2(p-1)-1) if the first level of p
is live too (all p classes modulo p occupied, counting the heavy 0), which is the first text's bound for the pattern
3*p^2.  Decorations: p*D' with D' on Z_3p shaped so that the event is possible, with 0 to 3 further elements that are
not multiples of p (one cell, or two cells or more).  usage: test_e.py seed"""
import sys, random
from fractions import Fraction
from kval import values

def run(p, seed, per):
    rnd = random.Random(seed); L = 3 * p * p; d = L
    c = dict(dec=0, pos=0, eq=0, live1=0, pos_live1=0, cells1=0, cells2=0); largest = Fraction(0); largest_live = Fraction(0)
    while c['dec'] < per:
        a = [rnd.choice((0, 0, 1, -1)) for _ in range(3)]; bb = [rnd.choice((0, 0, 0, 1, -1)) for _ in range(p)]
        D1 = []
        for b in range(1, 3 * p):
            D1 += [b] * abs(a[b % 3] + bb[b % p])
        extra = rnd.choice((0, 0, 1, 2, 2, 3))
        if not 4 <= len(D1) <= 13 - extra: continue
        D = [p * b for b in D1]
        if extra:
            x = rnd.choice([y for y in range(L) if y % p])
            style = rnd.random()
            if style < 0.5: D += [x] * extra                       # a pair or a triple in one side cell
            else: D += [rnd.choice([y for y in range(L) if y % p]) for _ in range(extra)]
        ds, ok, val = values(L, D); n2 = ok[0].shape[0]
        i = ds.index(d); i3 = ds.index(d // 3); ip = ds.index(d // p)
        A = ok[i] & ~(ok[i3] & (val[i3] == val[i])) & ~(ok[ip] & (val[ip] == val[i]))
        sh = Fraction(int(A.sum()), n2); c['dec'] += 1; c['pos'] += sh > 0
        cells = len({b % p for b in D} | {0}); c['cells1'] += cells == 1; c['cells2'] += cells > 1
        live1 = len({b % p for b in D} | {0}) == p
        assert sh <= Fraction(1, 2 ** (p - 1)), ("3p bound fails", L, D, sh)
        c['eq'] += sh == Fraction(1, 2 ** (p - 1)); largest = max(largest, sh)
        if live1:
            c['live1'] += 1; c['pos_live1'] += sh > 0
            assert sh <= Fraction(1, 2 ** (2 * (p - 1) - 1)), ("3p^2 bound fails", L, D, sh); largest_live = max(largest_live, sh)
    print(f"Z_{L}, d = {d}: {c}; largest share {largest} (bound {Fraction(1, 2 ** (p - 1))}); with the first level of {p} live: {largest_live} (bound {Fraction(1, 2 ** (2 * (p - 1) - 1))})")

if __name__ == '__main__':
    seed = int(sys.argv[1])
    run(5, seed, 1500); run(7, seed, 300)
    print("NO FAILURE")
