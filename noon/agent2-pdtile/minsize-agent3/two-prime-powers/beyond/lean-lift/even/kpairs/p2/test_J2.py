"""Planted decorations for the test of Lemma J: cells built from additive templates kappa_(i,x) = de_i + ga_x
(|kappa| elements at the place (i, x)); the checks are those of test_J.py."""
import sys, random, time
from test_J import *
def template(rng, p, q, zero):
    t = rng.choice(['axes', 'row2', 'row2col2', 'pair', 'col2', 'col1', 'row1', 'row2', 'row2col2', 'two rows'])
    de = [0] * p; ga = [0] * q
    i0 = 0 if (zero and rng.random() < .6) else rng.randrange(p); x0 = 0 if (zero and rng.random() < .6) else rng.randrange(q)
    s = rng.choice([1, -1])
    if t == 'axes': de[i0] = s; ga[x0] = -s
    elif t == 'row2': de[i0] = 2 * s
    elif t == 'row2col2': de[i0] = 2 * s; ga[x0] = -2 * s
    elif t == 'col2': ga[x0] = 2 * s
    elif t == 'col1': ga[x0] = s
    elif t == 'row1': de[i0] = s
    elif t == 'two rows': de[i0] = 2 * s; de[(i0 + 1 + rng.randrange(p - 1)) % p] = 2 * rng.choice([1, -1])
    else: return None
    return de, ga
def planted2(rng, L, p, a, q, b, rmax, kmax):
    d = p**a * q**b; d0 = d // (p * q)
    k = rng.randint(1, min(kmax, d0)); reps = ([0] + rng.sample(range(1, d0), k - 1)) if d0 > 1 else [0]
    D = []
    for c in reps:
        tp = template(rng, p, q, c == 0)
        if tp is None:
            y = rng.randrange(p * q); D += [(c + d0 * y + d * rng.randrange(L // d)) % L] * 2; continue
        de, ga = tp
        for i in range(p):
            for x in range(q):
                if c == 0 and i == 0 and x == 0: continue
                m = abs(de[i] + ga[x])
                if m and rng.random() < .03: m += 2
                y = crt_place(i, x, p, q)
                D += [(c + d0 * y + d * rng.randrange(L // d)) % L for _ in range(m)]
    u = rng.random()
    if u < .25: D += [rng.randrange(L)] * 2
    elif u < .35: D += [0] * rng.randint(1, 2)
    elif u < .45: D += [rng.randrange(L)]
    return D if 0 < len(D) <= rmax else None
if __name__ == "__main__":
    seed = int(sys.argv[1]); secs = float(sys.argv[2]); rmax = int(sys.argv[3]); rng = random.Random(seed); t0 = time.time()
    confs = [(35, 5, 1, 7, 1)] * 5 + [(35, 7, 1, 5, 1)] * 3 + [(175, 5, 2, 7, 1), (175, 5, 1, 7, 1), (175, 7, 1, 5, 2), (245, 5, 1, 7, 2), (245, 7, 2, 5, 1), (55, 5, 1, 11, 1), (55, 11, 1, 5, 1), (275, 5, 2, 11, 1)]
    allworst = []
    while time.time() - t0 < secs:
        L, p, a, q, b = rng.choice(confs)
        D = planted2(rng, L, p, a, q, b, rmax if L <= 55 else min(rmax, 18), 3)
        if D is None: continue
        allworst += check(D, L, 'planted Z_%d' % L)
    for kk in sorted(STAT): print(f"{kk}: {STAT[kk]}")
    allworst.sort(reverse=True)
    print("largest ratios share/bound (ratio, share, bound, (p, a, q, b), kind, k):")
    for w in allworst[:10]: print("  ", str(w[0]), str(w[1]), str(w[2]), w[3], w[4], w[5])
