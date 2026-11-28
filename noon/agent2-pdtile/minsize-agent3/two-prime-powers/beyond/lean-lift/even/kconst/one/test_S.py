"""Lemma S (side classes), section 7c: decorations with both classes 1, 2 modulo 3 occupied, n_1, n_2 in {2, 4}
(the numbers of elements = 1, 2 mod 3).  For every live level 3^i of 3 of rank j >= 2:
   P(v new at 3^i, = r mod 2) <= 4 c_(n_1) c_(n_2) * w_j,   w_2 = 17/512,  w_j = 2^-(2j-2)/4 for j >= 3   (c_2 = 1/2, c_4 = 3/8).
Also the sums of shape (1b) for (n_1, n_2) = (4,4), (4,2).   Decorations: exhaustive small ones on Z_9 and Z_27, chains,
and shaped/planted ones filtered.   usage: test_S.py SEED N"""
import sys, random, itertools
from fractions import Fraction as Fr
_argv = sys.argv; sys.argv = [_argv[0], "33"]
import sums3 as S
sys.argv = _argv
from dec import values, NOV
import test_lemma as T
import test_planted as TP
from test_shapes import live_levels
c = {2: Fr(1, 2), 4: Fr(3, 8)}
pure = lambda j: Fr(17, 512) if j == 2 else Fr(1, 2**(2 * j - 2)) / 4
for (a, b), x in [((4, 4), Fr(17, 128)), ((4, 2), Fr(1, 8))]:
    rho = 4 * c[a] * c[b]
    def w(pat, G):
        if pat == ((3, 1),): return x
        if len(pat) == 1 and pat[0][0] == 3 and pat[0][1] >= 2: return rho * pure(pat[0][1])
        return S.w1b(pat, G)
    tot = sum(w(p, G) for p, G in S.pats) + S.rest
    print(f"shape (1b) with (n_1, n_2) = {(a, b)}: rho = {rho}, sum of the weights {float(tot):.7f} (< {float(tot) + 5e-7:.6f}); sqrt(pi/2) - 1 = 0.2533141")
ST = dict(n=0, cases=0, pos=0, fail=0, eq=0); BY = {}
def test(L, D):
    n1 = sum(1 for b in D if b % 3 == 1); n2 = sum(1 for b in D if b % 3 == 2)
    if n1 not in (2, 4) or n2 not in (2, 4): return
    lv = live_levels(L, D, 3)
    if len(lv) < 2: return
    assert lv[0] == 1
    r = len(D); val = values(L, D); ST['n'] += 1
    for j in range(2, len(lv) + 1):
        d = 3**lv[j - 1]; v = val[d]
        ev = (v != NOV) & ((v - r) % 2 == 0) & (val[d // 3] != v)
        sh = Fr(int(ev.sum()), 2**r); bd = 4 * c[n1] * c[n2] * pure(j); ST['cases'] += 1
        key = (n1, n2, j); cur = BY.setdefault(key, [0, 0, Fr(0), bd]); cur[0] += 1
        if sh > 0: ST['pos'] += 1; cur[1] += 1
        if sh > cur[2]: cur[2] = sh
        if sh == bd: ST['eq'] += 1
        if sh > bd: ST['fail'] += 1; print("FAIL S", L, D, j, sh, bd)
if __name__ == '__main__':
    seed = int(sys.argv[1]); N = int(sys.argv[2]); rng = random.Random(seed)
    for r0 in range(0, 5):                       # exhaustive: all D_0 of r0 multiples of 3 on Z_9, sides from a few shapes
        for D0 in itertools.combinations_with_replacement([3, 6], r0):
            for s1 in ([1, 1], [1, 4], [1, 1, 1, 1], [1, 1, 4, 4], [1, 4, 7, 1], [1, 1, 4, 7]):
                for s2 in ([2, 2], [2, 5], [2, 2, 2, 2], [2, 2, 5, 5], [2, 5, 8, 8]):
                    test(9, list(D0) + s1 + s2)
    for L in (27, 81, 243):
        for _ in range(N):
            D = []
            for cls in (1, 2):
                n = rng.choice([2, 4]); kind = rng.randrange(4)
                base = [cls + 3 * rng.randrange(L // 3) for _ in range(2)]
                if kind == 0: D += [base[0]] * n
                elif kind == 1 and n == 4: D += [base[0]] * 2 + [base[1]] * 2
                elif kind == 2: D += [cls + 3 * rng.randrange(L // 3) for _ in range(n)]
                else: D += [base[0]] * n
            lev = 3
            while L % (lev * 3) == 0 and rng.random() < 0.9:
                m = rng.choice([1, 2, 2, 3, 4]); D += [lev % L] * m + [2 * lev % L] * rng.choice([m, m, 2, 1])
                if rng.random() < 0.3: D += [(lev + 3 * lev * rng.randrange(3)) % L for _ in range(rng.choice([1, 2, 3]))]
                lev *= 3
            if len(D) <= 15: test(L, sorted(b % L for b in D))
    for L in (9, 27, 81, 45, 135, 63, 225, 405):
        for it in range(N):
            D = T.shaped(L, rng, 13) if it % 2 else TP.planted(L, rng, 13)
            if D: test(L, D)
    print("counts:", ST)
    for key in sorted(BY): print(f"  (n_1, n_2, rank) = {key}: {BY[key][0]} cases, positive {BY[key][1]}, largest {BY[key][2]}, bound {BY[key][3]}")
