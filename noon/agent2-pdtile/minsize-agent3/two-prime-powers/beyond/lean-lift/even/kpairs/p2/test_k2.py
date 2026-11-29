"""Lemma J with two or three cells, and with nonconstant cells: decorations of 22 elements built by hand (structures A, B, C
of the text) on Z_175 and Z_245 and variants (other rows, columns, cells; one pair moved or removed), all 2^22 signings
in blocks of 2^18.  Checks as in test_J.py: (i), and for NS: all cells constant -> P(N_d) <= W_alpha(k), else <= W_beta(k);
also against the weight of Lemma J' for (5, 7)."""
import sys, time, random
import numpy as np
from fractions import Fraction as Fr
from eng import *
from test_J import NS, cells_class, W_alpha, W_beta, lemmaC
H6 = Fr(4097, 8388608); H7 = Fr(16385, 134217728)
def W_alpha2(p, q, k):
    e = Fr(1, 2**(p - 2))
    return (p - 1) * e * (H6 * Fr(1, 2**(k - 1)) * (1 + (e if k >= 2 else 0)) + ((k - 1) * H7 * Fr(1, 2**(k - 2)) * (1 + e) if k >= 2 else 0))
LOW = 18
def counts(D, L):
    r = len(D); ds = divisors(L); lo = min(r, LOW); hi = r - lo
    Slo = signs(lo); par = {d: 0 for d in ds}; new = {d: 0 for d in ds}
    Rs = {d: powers_mod(d, L)[[b % L for b in D], :] for d in ds}
    for h in range(1 << hi):
        hs = np.array([1 - 2 * ((h >> j) & 1) for j in range(hi)], dtype=np.int16)
        vals = {}
        for d in ds:
            V = Slo @ Rs[d][:lo, :] + (hs @ Rs[d][lo:, :] if hi else 0)
            ex = np.all(V[:, 1:] == 0, axis=1) if V.shape[1] > 1 else np.ones(1 << lo, dtype=bool)
            vals[d] = (ex, -V[:, 0].astype(np.int32))
        for d in ds:
            ex, v = vals[d]; par[d] += int((ex & ((v - r) % 2 == 0)).sum())
            if d > 1: new[d] += int(new_event(vals, d, r).sum())
    return par, new
STAT = {}
def bump(key, n=1): STAT[key] = STAT.get(key, 0) + n
ROWS = []
def check(D, L, tag):
    r = len(D); n = 1 << r; par, new = counts(D, L); pf = prime_factors(L); bump('decorations'); bump('decorations ' + tag)
    for p in pf:
        A = 1
        while L % p**A == 0:
            ns = NS(D, L, p, A); bump('(i) pairs (D, p^a)')
            if not ns:
                bump('(i) pairs with NS false')
                if par[p**A]: print("FAIL (i)", D, L, p, A); bump('FAIL')
            else:
                for q in pf:
                    if q == p: continue
                    B = 1
                    while L % q**B == 0:
                        d = p**A * q**B; k, kind = cells_class(D, L, p, A, q, B); bump('(ii) cases with NS'); bump('(ii) kind %s, k = %d' % (kind, k))
                        bound = W_alpha(p, q, k) if kind == 'allconst' else (W_beta(p, q, k) if kind == 'two+' else Fr(0))
                        if kind == 'allconst' and (p, q) == (5, 7): bound = min(bound, W_alpha2(p, q, k))
                        if new[d]:
                            share = Fr(new[d], n); bump('(ii) P(N_d) > 0, kind %s, k = %d' % (kind, k))
                            if share > bound: print("FAIL (ii)", D, L, p, A, q, B, kind, k, share, bound); bump('FAIL')
                            ROWS.append((share / bound, share, bound, (p, A, q, B), kind, k, tag))
                        B += 1
            A += 1
def place(L, d0, c, i, x, p, q):
    for y in range(p * q):
        if y % p == i and y % q == x: return (c + d0 * y) % L
def build(L, p, q, d0, struct, rng):
    """cells are the classes modulo d0 (d0 = q for d = p q^2, L = d); rows i in Z_p, columns x in Z_q"""
    c1 = rng.randrange(1, d0); c2 = rng.choice([c for c in range(1, d0) if c != c1])
    i1 = rng.randrange(1, p); x0 = rng.randrange(q); x1 = rng.choice([x for x in range(q) if x != x0])
    D = []
    if struct == 'A':    # zero cell: pairs in row 0 (f nonconstant, even); another cell: two columns of single elements (g nonconstant)
        D += [place(L, d0, 0, 0, x, p, q) for x in range(1, q) for _ in range(2)]
        D += [place(L, d0, c1, i, x, p, q) for i in range(p) for x in (x0, x1)]
    if struct == 'B':    # a cell c1 with pairs in the whole row i1 (f nonconstant, even); zero cell: pairs in column 0 (g nonconstant)
        D += [place(L, d0, c1, i1, x, p, q) for x in range(q) for _ in range(2)]
        D += [place(L, d0, 0, j, 0, p, q) for j in range(1, p) for _ in range(2)]
    if struct == 'C':    # two cells with a row of single elements each, in the same row (nonconstant cells); zero cell: pairs in column 0
        D += [place(L, d0, c1, i1, x, p, q) for x in range(q)] + [place(L, d0, c2, i1, x, p, q) for x in range(q)]
        D += [place(L, d0, 0, j, 0, p, q) for j in range(1, p) for _ in range(2)]
    return D
if __name__ == "__main__":
    seed = int(sys.argv[1]); secs = float(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
    confs = [(245, 5, 7, 7), (175, 7, 5, 5)]   # (L, p, q, d0): d = L = p q^2, cells modulo q
    it = 0
    while time.time() - t0 < secs:
        L, p, q, d0 = confs[it % 2]; struct = 'ABC'[(it // 2) % 3]; it += 1
        D = build(L, p, q, d0, struct, rng); tag = f"structure {struct} on Z_{L}"
        if it > 6:
            u = rng.random()
            if u < .35:
                a = rng.choice(D)
                if D.count(a) >= 2: D.remove(a); D.remove(a); b = rng.randrange(L); D += [b, b]; tag += ", one pair moved"
            elif u < .5:
                a = rng.choice(D)
                if D.count(a) >= 2: D.remove(a); D.remove(a); tag += ", one pair removed"
        if len(D) > 22: continue
        check(D, L, tag)
    for kk in sorted(STAT): print(f"{kk}: {STAT[kk]}")
    ROWS.sort(reverse=True, key=lambda z: z[0])
    print("positive cases, largest ratio share/bound first (ratio, share, bound, (p, a, q, b), kind, k, tag):")
    for w in ROWS[:14]: print("  ", str(w[0]), str(w[1]), str(w[2]), w[3], w[4], w[5], w[6])
