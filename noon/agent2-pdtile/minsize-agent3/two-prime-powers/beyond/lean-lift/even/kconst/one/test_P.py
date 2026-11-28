"""Lemma P, aimed tests: decorations with n_1, n_2 even (classes modulo 3) built so that d = 3p can have a new value of
the parity of r: an even number of 'odd columns' j (classes modulo p) in which the three classes (i, j) have odd sizes,
even sizes elsewhere; then perturbed.  Checks  P(v_3p exists, = r mod 2, differs from v_3) <= 5 * 4^-(p-1)  and the
composite lemma and the bound 2^-(k-1) 4^-(p-2) through test_lemma.test.   usage: test_P.py SEED N"""
import sys, random
from fractions import Fraction as Fr
from dec import values, NOV
import test_lemma as T
def crt(i, j, p):
    return next(y for y in range(3 * p) if y % 3 == i and y % p == j)
def build(p, L, rng, rmax):
    while True:
        odd = [j for j in range(p) if rng.random() < 0.35]
        if len(odd) % 2: continue
        D = []
        for j in range(p):
            for i in range(3):
                if (i, j) == (0, 0): continue
                if j in odd: n = rng.choice([1, 1, 1, 3])
                else: n = rng.choice([0, 0, 2, 2, 4]) if i == 0 else rng.choice([0, 0, 0, 2])
                y = crt(i, j, p)
                for _ in range(n): D.append((y + 3 * p * rng.randrange(L // (3 * p))) % L)
        if rng.random() < 0.3 and D:               # perturb, keeping n_1 and n_2 even: move an element inside its class mod 3
            t = rng.randrange(len(D)); D[t] = (D[t] + 3 * rng.randrange(L // 3)) % L
        if 4 <= len(D) <= rmax: return sorted(D)
if __name__ == '__main__':
    seed = int(sys.argv[1]); N = int(sys.argv[2]); rng = random.Random(seed)
    best = {}; best2 = {}; pos = {}; cnt = {}
    for p, L, rmax in [(5, 15, 15), (5, 15, 15), (7, 21, 15), (5, 45, 14), (5, 105, 13), (7, 105, 13), (5, 75, 14)]:
        seen = set()
        for _ in range(N):
            D = build(p, L, rng, rmax)
            if tuple(D) in seen: continue
            seen.add(tuple(D)); T.test(L, D)
            r = len(D); val = values(L, D); v = val[3 * p]
            ev = (v != NOV) & ((v - r) % 2 == 0) & (val[3] != v); sh = Fr(int(ev.sum()), 2**r)
            assert sh <= 5 * Fr(1, 4**(p - 1)), (L, D, sh)
            sh2 = Fr(int((ev & (val[p] != v)).sum()), 2**r)          # different from v_p as well: new at 3p
            if sh2 > best2.get((p, L), (Fr(0), None))[0]: best2[(p, L)] = (sh2, D)
            key = (p, L); cnt[key] = cnt.get(key, 0) + 1
            if sh > 0: pos[key] = pos.get(key, 0) + 1
            if sh > best.get(key, (Fr(0), None))[0]: best[key] = (sh, D)
        print(f"p = {p}, L = {L}: {cnt.get((p, L), 0)} decorations so far, positive share in {pos.get((p, L), 0)}, largest {best.get((p, L), (0, None))[0]} at {best.get((p, L), (0, None))[1]}; largest with v_3p different from v_p too: {best2.get((p, L), (0, None))[0]} at {best2.get((p, L), (0, None))[1]}", flush=True)
    print("counts through test_lemma.test:", T.ST)
