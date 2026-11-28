"""Lemma P' (several cells): n_1, n_2 even (classes of D modulo 3), d = 3 p^j | L, p >= 5, k = number of classes of
D u {0} modulo p^(j-1).  Claim:
  P(v_d exists, v_d = r mod 2, v_d != v_(d/p), v_d != v_(d/3)) <= 2^-(k-1) * max( (5 + 4(k-1)) * 4^-(p-1), [k >= 2] * 4^-(p-2) / 2 ).
Decorations: planted relations at d (cycles in 1 to 3 cells), kept when n_1 and n_2 are even; and the aimed shapes of
test_P.py lifted to L.   usage: test_Pm.py SEED N"""
import sys, random
from fractions import Fraction as Fr
from dec import values, cells, prime_factors, NOV
def bound(p, k):
    a = (5 + 4 * (k - 1)) * Fr(1, 4**(p - 1)); b = Fr(1, 2 * 4**(p - 2)) if k >= 2 else Fr(0)
    return Fr(1, 2**(k - 1)) * max(a, b)
def planted(L, d, p, rng, rmax):
    g = 3 * p; d0 = d // g
    for _ in range(500):
        ncell = rng.choice([1, 2, 2, 2, 3, 3]) if d0 > 1 else 1
        cs = [0] + rng.sample(range(1, d0), min(d0 - 1, ncell - 1))
        if rng.random() < 0.25 and len(cs) > 1: cs = cs[1:] + [0]      # order only
        D = []
        for c in cs:
            kap = [0] * g
            for q in (3, p):
                reps = rng.choice([0, 1, 1, 1, 2]) if q == 3 else rng.choice([0, 1, 1, 2])
                for _ in range(reps):
                    y0 = 0 if (c == 0 and rng.random() < 0.6) else rng.randrange(g); sgn = rng.choice([1, -1])
                    for t in range(q): kap[(y0 + (g // q) * t) % g] += sgn
            for y in range(g):
                if c == 0 and y == 0: continue
                n = abs(kap[y]) + (2 if rng.random() < 0.05 else 0)
                b = (c + d0 * y) % d
                for _ in range(n): D.append((b + d * rng.randrange(L // d)) % L)
        if not (2 <= len(D) <= rmax): continue
        n1 = sum(1 for b in D if b % 3 == 1); n2 = sum(1 for b in D if b % 3 == 2)
        if n1 % 2 == 0 and n2 % 2 == 0: return sorted(D)
    return None
if __name__ == '__main__':
    seed = int(sys.argv[1]); N = int(sys.argv[2]); rng = random.Random(seed)
    tot = 0; totpos = 0; fails = 0
    for L, d, p, rmax in [(15, 15, 5, 14), (75, 75, 5, 14), (75, 15, 5, 14), (375, 375, 5, 13), (375, 75, 5, 13), (225, 75, 5, 13), (21, 21, 7, 15), (147, 147, 7, 15), (525, 75, 5, 12)]:
        seen = set(); pos = {}; cnt = {}; best = {}
        for _ in range(N):
            D = planted(L, d, p, rng, rmax)
            if D is None or tuple(D) in seen: continue
            seen.add(tuple(D)); r = len(D); val = values(L, D); v = val[d]
            ev = (v != NOV) & ((v - r) % 2 == 0) & (val[d // p] != v) & (val[d // 3] != v)
            sh = Fr(int(ev.sum()), 2**r); k = cells(L, D, d); tot += 1
            cnt[k] = cnt.get(k, 0) + 1
            if sh > 0: pos[k] = pos.get(k, 0) + 1; totpos += 1
            if sh > best.get(k, (Fr(0), None))[0]: best[k] = (sh, D)
            if sh > bound(p, k): fails += 1; print("FAIL P'", L, d, D, k, sh, bound(p, k))
        print(f"L = {L}, d = {d}: {len(seen)} decorations of type EE; by number of cells k: " + "; ".join(f"k={k}: {cnt[k]} (positive {pos.get(k, 0)}, largest {best.get(k, (0,))[0]}, bound {bound(p, k)})" for k in sorted(cnt)), flush=True)
    print(f"total {tot} decorations, positive share in {totpos}, failures {fails}")
