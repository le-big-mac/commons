# t_whole.py SEED SECONDS -- whole multisets of twenty elements with first split (8,6,6): all 2^20 signings, every divisor
# (exact3.pieces20).  Asserted: E = 27232 and E inside II; |III \ F_0| <= 4544; |III \ F_0| = the number of triples of bad
# signings of the three classes with a common divisor d, v_3(d) > j_0, not all of sum 0 (Lemma T: "they determine it");
# (corrected by me after a first run: III \ F_0 = the triples whose three sums do NOT ADD UP to 0, a subset of the
# lemma's triples "not all three of sum 0")
# bad outside F_0 <= 34428; total <= 219190 (reported at once if not).
import sys, time
from itertools import product
import numpy as np
import exact3 as ex, chk, gen, built

seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = np.random.default_rng(seed)
t0 = time.time()
ZT, OB, ZB = (70, 20, 20), (8, 2, 2), (24, 8, 8)


def G(levels):
    tot = 0
    for v in sorted(set(levels)):
        a = 1
        b = 1
        for t in range(3):
            ze = ZT[t] if v < levels[t] else ZB[t]
            a *= (OB[t] if v == levels[t] else 0) + ze
            b *= ze
        tot += a - b
    return tot


def ranks(lv):
    s = sorted(set(lv))
    return tuple(s.index(x) for x in lv)


def triples(As, keep):
    """(exact number of triples with a common divisor among the bits `keep`, not all three of sum 0;
    the number of those whose three sums do not add up to 0)."""
    groups = []
    for a in As:
        g = {}
        for mk, sm in zip(a['masks'].tolist(), a['sums'].tolist()):
            mk &= keep
            if mk:
                g[(mk, sm)] = g.get((mk, sm), 0) + 1
        groups.append(g)
    tot = 0
    nz = 0
    for ((m0, s0), c0), ((m1, s1), c1), ((m2, s2), c2) in product(*[g.items() for g in groups]):
        if m0 & m1 & m2:
            if s0 or s1 or s2:
                tot += c0 * c1 * c2
            if s0 + s1 + s2:
                nz += c0 * c1 * c2
    return tot, nz


def sub(m, dg, split, j, k):
    c = dg + 3 * int(rng.integers(3 ** (j - 2)))
    return [c + x for x in gen.tree(m, j - 1, k, rng, forced=split)]


def pairs_residues(q, sizes):
    """residues modulo q for ten pairs: class sizes (in pairs) `sizes`, random arrangement."""
    cl = [int(x) for x in rng.permutation(q)]
    lst = []
    for c, s in zip(cl, sizes):
        lst += [c] * s
    return [lst[int(i)] for i in rng.permutation(len(lst))]


H5 = [(2, 2, 2, 2, 2), (3, 2, 2, 2, 1), (3, 3, 2, 1, 1), (4, 2, 2, 1, 1), (4, 3, 1, 1, 1), (5, 2, 1, 1, 1), (6, 1, 1, 1, 1)]
H7 = [(2, 2, 2, 1, 1, 1, 1), (3, 2, 1, 1, 1, 1, 1), (10,), (4, 1, 1, 1, 1, 1, 1)]
S8 = [(4, 2, 2), (4, 2, 2), (6, 2), (5, 3), (6, 1, 1), (4, 3, 1), (3, 3, 2), None]
S6 = [(2, 2, 2), (2, 2, 2), (3, 3), (4, 1, 1), None]
FAIL = []
stats = dict(n=0, III=0, out=0, total=0, SN=0, S=0, N=0, III_eq_4544=0)
bestw = {}
fam = {}
top = []


def run(B, n, tag):
    r = ex.pieces20(B, n)
    stats['n'] += 1
    fam[tag] = fam.get(tag, 0) + 1
    j0 = r['j0']
    cls = ex.split3(B, n)[1]
    Ks = [[B[i] for i in c] for c in cls]
    ok = r['split'] == (8, 6, 6) and r['E'] == 27232 and r['E_in_II'] and r['III'] <= 4544 and r['outside'] <= 34428 and r['union4'] == r['outside']
    As = [chk.analyse(K, n) for K in Ks]
    divs = ex.divisors(n)
    keep = sum(1 << i for i, d in enumerate(divs) if ex.v3(d) > j0)
    t_hi, t_nz = triples(As, keep)
    t_all, _ = triples(As, (1 << len(divs)) - 1)
    ok = ok and r['III'] == t_nz and t_nz <= t_hi <= t_all <= 4544
    stats['cancel'] = max(stats.get('cancel', 0), t_hi - t_nz)
    if not ok:
        FAIL.append((tag, B, n, r, t_hi, t_all))
        print("FAIL", tag, B, n, r, t_hi, t_all, flush=True)
    if r['total'] > 219190:
        print("ABOVE 219190:", r['total'], B, n, flush=True)
    stats['III'] = max(stats['III'], r['III'])
    stats['III_eq_4544'] += r['III'] == 4544
    stats['out'] = max(stats['out'], r['outside'])
    if r['total'] > stats['total']:
        stats['total'] = r['total']
        top.append((r['total'], n, list(B), {k_: r[k_] for k_ in ('E', 'Sprime', 'III', 'Nprime')}))
    stats['SN'] = max(stats['SN'], r['Sprime'] + r['Nprime'])
    stats['S'] = max(stats['S'], r['Sprime'])
    stats['N'] = max(stats['N'], r['Nprime'])
    stats['diff'] = max(stats.get('diff', 0), t_all - t_hi)
    if all(a['O'] for a in As) and all(None not in a['lev'].values() for a in As):
        w = ranks(tuple(min(a['lev'].values()) for a in As))
        if r['III'] > bestw.get(w, (-1,))[0]:
            bestw[w] = (r['III'], n, list(B))
    return r


def extreme(k, q, levels, mode):
    P = 3 ** k
    dg = [int(x) for x in rng.permutation(3)]
    aC, a1, a2 = levels
    T3 = [dg[0] + 3 ** (aC - 1) * x for x in (0, 1, 2, 0)] + [dg[1] + 3 ** (a1 - 1) * x for x in (0, 1, 2)] + [dg[2] + 3 ** (a2 - 1) * x for x in (0, 1, 2)]
    # ten pairs: the class of eight is the pairs 0..3 (two equal pairs make the four), the classes of six the pairs 4..6 and 7..9
    if q == 1:
        R = [0] * 10
    elif mode == 0:
        R = [int(rng.integers(q))] * 10
    else:
        r5 = pairs_residues(5, H5[int(rng.integers(len(H5)))]) if q % 5 == 0 else [0] * 10
        r7 = pairs_residues(7, H7[int(rng.integers(len(H7)))]) if q % 7 == 0 else [0] * 10
        if mode == 2:            # keep the four equal elements equal
            r5[3] = r5[0]
            r7[3] = r7[0]
        R = [gen.crt(a, b, 5, 7) % q if q == 35 else (a if q == 5 else b) for a, b in zip(r5, r7)]
    one = [gen.crt(t, r, P, q) for t, r in zip(T3, R)]
    return sorted(one + one), P * q


allG = {w: G(w) for w in set(ranks(l) for l in product(range(3), repeat=3))}
# (A0) the extreme shape, all triples of levels 2..k, the part prime to 3 constant: III must be G
for k, q in ((3, 1), (4, 1), (4, 5)):
    for lv in product(range(2, k + 1), repeat=3):
        B, n = extreme(k, q, lv, 0)
        r = run(B, n, 'extreme, constant part prime to 3')
        w_ = ranks(lv)
        if len(set(w_)) == 3 and r['III'] != G(w_):
            FAIL.append(('extreme, strict order: III != G', B, n, r['III'], G(w_)))
print("(A0) done:", stats['n'], "multisets; failures", len(FAIL), "; orders with III = G:", sum(1 for w, g in allG.items() if bestw.get(w, (0,))[0] == g), "of", len(allG), flush=True)

while time.time() - t0 < secs:
    u = rng.random()
    k = [3, 4, 4, 5][int(rng.integers(4))]
    q = [1, 5, 7, 35, 35][int(rng.integers(5))]
    if k == 5 and q == 35:
        q = [5, 7][int(rng.integers(2))]
    P = 3 ** k
    if u < 0.4:
        lv = tuple(int(x) for x in rng.integers(2, k + 1, size=3))
        B, n = extreme(k, q, lv, int(rng.integers(1, 3)))
        run(B, n, 'extreme, residues of 5 and 7 by heavy lists')
    else:
        dg = [int(x) for x in rng.permutation(3)]
        T3 = []
        for m, SL, d in ((8, S8, dg[0]), (6, S6, dg[1]), (6, S6, dg[2])):
            if q % 5 == 0 and rng.random() < 0.25:
                sh = [1, 2, 3, 5, 6][int(rng.integers(5))] if m == 8 else 0
                K, n_, m_, name = built.built(rng, k=k - 1, q=5, shape=sh)
                T3 += [(3 * (x % 3 ** (k - 1)) + d, x % 5) for x in K]
            else:
                j = int(rng.integers(2, k + 1))
                T3 += [(t, None) for t in sub(m, d, SL[int(rng.integers(len(SL)))], j, k)]
        R = gen.qparts([t for t, r in T3], q, rng)
        B = []
        for (t, r5), r in zip(T3, R):
            if r5 is not None and q % 5 == 0:
                r = gen.crt(r5, r % 7, 5, 7) % q if q == 35 else r5
            B.append(gen.crt(t, r, P, q))
        run(sorted(B), P * q, 'random 3-trees and built classes')

print("seed", seed, "seconds %.0f" % (time.time() - t0))
print("multisets:", stats['n'], sorted(fam.items()))
print("largest |III \\ F_0|:", stats['III'], " multisets with 4544:", stats['III_eq_4544'])
print("largest bad outside F_0:", stats['out'], " largest total:", stats['total'], " largest S':", stats['S'], " largest N':", stats['N'], " largest S' + N':", stats['SN'])
print("largest (triples with any common divisor) - (triples with a common divisor above the split level):", stats.get('diff'))
print("largest (triples not all of sum 0, common divisor above the split level) - |III \\ F_0| (triples whose sums cancel):", stats.get('cancel'))
print("by the weak order of the least levels (ranks of X, Y, Z): largest |III \\ F_0| met / G")
for w in sorted(allG, key=lambda w: -allG[w]):
    print("   ", w, bestw.get(w, ('-',))[0], "/", allG[w])
print("the best totals in the order met:")
for t in top[-3:]:
    print("   ", t)
print("FAILURES:", len(FAIL))
for f in FAIL[:10]:
    print("   ", f)
