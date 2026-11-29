"""Role T12: twelve elements.  For every multiset (all 4096 signings, exact):
  F0 = "the signs add up to 0" (= bad at 1, asserted);  j0 = split level, pat = 3-split;
  N' = bad at some d > 1 prime to 3, outside F0;  II = bad at some d with 3^j0 || d;  III = bad at some d with 3^(j0+1) | d.
 Asserted (the text's Lemma T first case, Lemma N12, Theorem A with the numbers of its proof):
  a) a signing bad at 3^j e with 1 <= j < j0 (or any j >= 1 when B never splits) is in F0 u N'
  b) |N'| <= 8; N' = N5 u N7 with N5 = (bad at 5^i1, i1 the first live level of 5) \\ F0 and N7 = (bad at 7^l1 or 7^l1 5^i1) \\ F0;
     (so nothing new comes from 11 or from other levels); N5 and N7 are not both nonempty;
     N5 nonempty => every class modulo 5^i1 has at most 4 elements; N7 nonempty => some class modulo 5^i1 has at least 6;
     |N'| <= 6 unless the first live level of 5 is one group with sizes (4,2,2,2,2)
  c) |II \\ F0| <= BII[pat], |III \\ F0| <= BIII[pat], |Bad \\ F0| <= BII + BIII + 8 <= 154
  d) for (8,2,2): |(bad at 3^j0) \\ F0| = 112 and at most 2 signings of II \\ F0 are not bad at 3^j0
  e) (every 4th multiset, option) Lemma T third case: for eps in III and every class C_t, eps|C_t is a bad signing of C_t
usage: t12test.py rand|cls|unif|fam|ex9|ex15 SEED SECONDS [PART PARTS]"""
import sys, random, time, itertools
from collections import Counter
import numpy as np
from t12lib import *
m = 12; A = signs(m); SUM = A.sum(1); N = 1 << m; F0 = SUM == 0
B2 = {(12,): (0, 0), (11, 1): (0, 0), (10, 2): (4, 80), (9, 3): (0, 126), (8, 4): (0, 48), (7, 5): (16, 128), (6, 6): (0, 84),
      (10, 1, 1): (94, 0), (9, 2, 1): (0, 0), (8, 3, 1): (78, 0), (8, 2, 2): (114, 32), (7, 4, 1): (70, 0), (7, 3, 2): (26, 72),
      (6, 5, 1): (80, 0), (6, 4, 2): (120, 24), (6, 3, 3): (78, 48), (5, 5, 2): (32, 64), (5, 4, 3): (80, 60), (4, 4, 4): (130, 0)}
SPLITS = [p for p in B2 if len(p) > 1]
stats = Counter(); fails = []; rec = {}; top = []; n5rec = {}; n7rec = {}
def fail(kind, B, n, extra=''):
    stats['FAIL ' + kind] += 1
    if len(fails) < 20: fails.append((kind, list(B), n, extra))
def badset(idx, Bm, n):
    """bad signings (as rows of A, depending only on the columns idx) of the sub-multiset idx"""
    out = np.zeros(N, dtype=bool); S = A[:, idx]; sub = Bm[idx]
    for d, R, f in info(n): out |= ~np.any(S @ R[sub % d], axis=1)
    return out
def analyse(B, n, deep=False):
    B = list(B); Bm = np.array(B); pat, j0 = split3(B, n)
    l5 = live_levels(B, n, 5); l7 = live_levels(B, n, 7)
    i1 = l5[0][0] if l5 else 0; l1 = l7[0][0] if l7 else 0
    allbad = np.zeros(N, dtype=bool); Np = np.zeros(N, dtype=bool); II = np.zeros(N, dtype=bool); III = np.zeros(N, dtype=bool)
    low = np.zeros(N, dtype=bool); N5 = np.zeros(N, dtype=bool); N7 = np.zeros(N, dtype=bool); N11 = np.zeros(N, dtype=bool); II1 = np.zeros(N, dtype=bool)
    for d, R, f in info(n):
        bd = ~np.any(A @ R[Bm % d], axis=1); allbad |= bd; v3 = f.get(3, 0)
        if d == 1:
            if not np.array_equal(bd, F0): fail('bad at 1 is not sum 0', B, n)
        elif v3 == 0:
            Np |= bd
            if 11 in f: N11 |= bd
            if i1 and d == 5 ** i1: N5 |= bd
            if l1 and (d == 7 ** l1 or (i1 and d == 7 ** l1 * 5 ** i1)): N7 |= bd
        elif j0 == 0 or v3 < j0: low |= bd
        elif v3 == j0:
            II |= bd
            if d == 3 ** j0: II1 |= bd
        else: III |= bd
    Np &= ~F0; N5 &= ~F0; N7 &= ~F0; N11 &= ~F0; stats['multisets'] += 1
    if (low & ~(F0 | Np)).any(): fail('Lemma T first case', B, n)
    nN = int(Np.sum()); n5 = int(N5.sum()); n7 = int(N7.sum())
    if nN: stats["multisets with N' nonempty"] += 1
    if nN > 8: fail("N' has more than 8 signings", B, n, nN)
    if not np.array_equal(Np, N5 | N7): fail("N' is not N5 u N7", B, n)
    if n5 and n7: fail('N5 and N7 both nonempty', B, n)
    if i1:
        cls5 = Counter(b % 5 ** i1 for b in B); mx = max(cls5.values())
        s5 = (tuple(sorted((tuple(sorted((len(s) for s in g), reverse=True)) for g in l5[0][1]), reverse=True)), m - sum(len(s) for g in l5[0][1] for s in g))
        if n5:
            stats['multisets with N5 nonempty'] += 1
            if mx > 4: fail('N5 nonempty with a class of more than 4 modulo 5^i1', B, n)
            r = n5rec.setdefault(s5, [0, 0]); r[0] += 1; r[1] = max(r[1], n5)
        if n7:
            stats['multisets with N7 nonempty'] += 1
            if mx < 6: fail('N7 nonempty without a class of 6 modulo 5^i1', B, n)
        if nN > 6 and s5 != (((4, 2, 2, 2, 2),), 0): fail("N' above 6 without (4,2,2,2,2) at 5", B, n, nN)
    elif nN: fail("N' nonempty without a live level of 5", B, n)
    if n7:
        g = l7[0][1][0]; s7 = (tuple(sorted((len(s) for s in g), reverse=True)), m - sum(len(s) for s in g))
        r = n7rec.setdefault(s7, [0, 0]); r[0] += 1; r[1] = max(r[1], n7)
    nII = int((II & ~F0).sum()); nIII = int((III & ~F0).sum()); nout = int((allbad & ~F0).sum())
    bII, bIII = B2[pat]
    if nII > bII: fail('II outside F0 above its number', B, n, (pat, nII))
    if nIII > bIII: fail('III outside F0 above its number', B, n, (pat, nIII))
    if nout > bII + bIII + 8: fail('bad outside F0 above the number of its split', B, n, (pat, nout))
    if nout > 154: fail('MORE THAN 539/2048 BAD', B, n, nout); top.append((nout, B, n))
    if nout == 154: stats['multisets with exactly 154 beyond sum 0'] += 1
    if nout == 154:
        c3 = {}
        for k, b in enumerate(B): c3.setdefault(b % 3 ** j0, []).append(k)
        pairs = sorted(k for c in c3.values() if len(c) == 2 for k in c); c5 = {}
        for k, b in enumerate(B): c5.setdefault(b % 5 ** i1 if i1 else 0, []).append(k)
        four = [sorted(c) for c in c5.values() if len(c) == 4]
        if pat != (8, 2, 2) or four != [pairs]: fail("exactly 154 without: split (8,2,2) and the class of four modulo 5^i1 is P u P'", B, n)
        stats["multisets with exactly 154 on which Remark B' was checked"] += 1
    if pat == (8, 2, 2):
        a = int((II1 & ~F0).sum()); b = int((II & ~F0 & ~II1).sum())
        if a != 112: fail('(8,2,2): bad at 3^j0 outside F0 is not 112', B, n, a)
        if b > 2: fail("(8,2,2): more than 2 signings of II' ", B, n, b)
        if b: stats["(8,2,2) multisets with II' nonempty"] += 1
        r = rec.setdefault('822', [0, 0, 0, 0, 0]); r[0] += 1; r[1] = max(r[1], b)
    if deep and j0 and III.any():
        cl = {}
        for k, b in enumerate(B): cl.setdefault(b % 3 ** j0, []).append(k)
        for idx in cl.values():
            if (III & ~badset(idx, Bm, n)).any(): fail('Lemma T third case', B, n, idx)
        stats['multisets on which the third case of Lemma T was checked'] += 1
    r = rec.setdefault(pat, [0, 0, 0, 0, 0]); r[0] += 1; r[1] = max(r[1], nII); r[2] = max(r[2], nIII); r[3] = max(r[3], nout); r[4] = max(r[4], nN)
    return int(allbad.sum())
def gen_cls(n, rng):
    f, mods, coef = crt_maker(n); a3 = f[3]; pat = rng.choice(SPLITS)
    lv = rng.randint(1, a3); base = rng.randrange(3 ** (lv - 1)); digs = rng.sample(range(3), len(pat))
    idx = list(range(m)); rng.shuffle(idx); cls = []; k = 0
    for sz in pat: cls.append(idx[k:k + sz]); k += sz
    res = {p: [0] * m for p in f}
    for c, dg in zip(cls, digs):
        sub = tree_res(3, a3 - lv, len(c), rng) if a3 > lv else [0] * len(c)
        for t, i in enumerate(c): res[3][i] = base + dg * 3 ** (lv - 1) + 3 ** lv * sub[t]
    for p in f:
        if p == 3: continue
        if rng.random() < 0.3: res[p] = tree_res(p, f[p], m, rng)
        else:
            for c in cls:
                sub = tree_res(p, f[p], len(c), rng)
                for t, i in enumerate(c): res[p][i] = sub[t]
    return combine(n, res, m)
def parts_random(sizes, rng):
    idx = list(range(m)); rng.shuffle(idx); out = []; k = 0
    for s in sizes: out.append(idx[k:k + s]); k += s
    return out
def gen_fam(n, rng):
    """built for Lemma N12 and for the row (8,2,2): the structures of the proofs, laid as the proofs say, with near misses"""
    f, mods, coef = crt_maker(n); res = {}
    kind = rng.choice(['a', 'a', 'b', 'c', 'd', 'e1', 'e2', 'f1', 'f2', 'g', 'h', 'x', 'x', 'x', 'y', 'y', 'y', 'y'])
    g5 = g7 = None; g3 = None
    if kind == 'a': g5 = [parts_random((4, 2, 2, 2, 2), rng)]
    elif kind == 'b': p = parts_random((2, 2, 2, 2, 2, 2), rng); g5 = [p[:5], p[5:]]
    elif kind == 'c': p = parts_random((1,) * 10 + (2,), rng); g5 = [p[:5], p[5:10], p[10:]]
    elif kind == 'd': p = parts_random((3,) + (1,) * 9, rng); g5 = [p[:5], p[5:]]
    elif kind in ('e1', 'e2'):                      # (6,1^6) at 7; A = T u {b0} laid (3,1,1,1,1) or (1^5)+pair at 5
        idx = list(range(m)); rng.shuffle(idx); T = idx[:6]; S = idx[6:]; b0 = S[0]; g7 = [[T] + [[s] for s in S]]
        Aset = T + [b0]; rng.shuffle(Aset)
        if kind == 'e1': g = [Aset[:3], [Aset[3]], [Aset[4]], [Aset[5]], [Aset[6]]]; g5 = [g]
        else: g5 = [[[x] for x in Aset[:5]], [Aset[5:]]]
        for gg in g5:
            for sub in gg:
                if b0 in sub: sub.extend(S[1:])
    elif kind in ('f1', 'f2'):                      # (4,3,1^5) at 7
        idx = list(range(m)); rng.shuffle(idx); T4 = idx[:4]; T3 = idx[4:7]; S = idx[7:]; g7 = [[T4, T3] + [[s] for s in S]]
        g = [[t] for t in T4] + [list(S)]
        if kind == 'f1': g[4].extend(T3); g5 = [g]
        else:
            g[4].append(T3[0]); w = rng.randrange(6)
            if w < 4: g[w].extend(T3[1:]); g5 = [g]
            else: g5 = [g, [T3[1:]]]
    elif kind == 'g':                               # (4,1^6) at 7 with a pair outside
        idx = list(range(m)); rng.shuffle(idx); T4 = idx[:4]; S = idx[4:10]; pr = idx[10:]; g7 = [[T4] + [[s] for s in S], [pr]]
        g = [[t] for t in T4] + [list(S)]; w = rng.randrange(6)
        if w < 5: g[w].extend(pr); g5 = [g]
        else: g5 = [g, [pr]]
    elif kind == 'h':                               # (1^7) at 7 with five outside in one subclass
        idx = list(range(m)); rng.shuffle(idx); S = idx[:7]; U = idx[7:]; g7 = [[[s] for s in S], [U]]
        g = [[u] for u in U]; w = rng.randrange(6)
        if w < 5: g[w].extend(S); g5 = [g]
        else: g5 = [g, [S]]
    elif kind == 'x':                               # the example's kind: (4,2,2,2,2) at 5, (8,2,2) at 3, the eight (4,2,2)
        p = parts_random((2, 2, 2, 2, 2, 2), rng); g5 = [[p[0] + p[1], p[2], p[3], p[4], p[5]]]
        if rng.random() < 0.6: g3 = ([p[2] + p[3] + p[4] + p[5], p[0], p[1]], [p[2] + p[3], p[4], p[5]])
        else:
            q = parts_random((8, 2, 2), rng); g3 = ([q[0], q[1], q[2]], None)
    if kind == 'y':                                 # C_8 = five single elements of 7 and three of T; P = (p1, p2), P' = (q1, q2); p1, q1 one more class of 7, p2, q2 in T
        idx = list(range(m)); rng.shuffle(idx); s = idx[:5]; t = idx[5:8]; p1, p2, q1, q2 = idx[8:]
        g7 = [[t + [p2, q2], [p1, q1]] + [[x] for x in s]]; g5 = [[s + [p1, q1], [t[0]], [t[1]], [t[2]], [p2, q2]]]
        g3 = ([s + t, [p1, p2], [q1, q2]], None)
    if kind == 'z':                                 # C_8 = four and four single elements of two full groups of 5; P = (p1, p2), P' = (q1, q2) fill the fifth subclasses
        idx = list(range(m)); rng.shuffle(idx); c = idx[:8]; p1, p2, q1, q2 = idx[8:]
        g5 = [[[x] for x in c[:4]] + [[p1, q1]], [[x] for x in c[4:]] + [[p2, q2]]]; g3 = ([c, [p1, p2], [q1, q2]], None)
    for p, a in f.items():
        r = None
        if p == 5 and g5: r = place(5, a, g5, m, rng)
        if p == 7 and g7: r = place(7, a, g7, m, rng)
        if p == 3 and g3:
            if a >= 2 and g3[1] and rng.random() < 0.8:
                r = place(3, 1, [g3[0]], m, rng); r2 = place(3, a - 1, [g3[1]], m, rng, level=1)
                if r2 is not None:
                    r = [r[i] + 3 * (r2[i] if i in g3[0][0] else rng.randrange(3 ** (a - 1))) for i in range(m)]
            else: r = place(3, a, [g3[0]], m, rng)
        if r is None:
            r = tree_res(p, a, m, rng) if rng.random() < 0.7 else [rng.randrange(p ** a)] * m
        res[p] = r
    if rng.random() < 0.3:
        i = rng.randrange(m); p = rng.choice(list(f)); res[p][i] = rng.randrange(p ** f[p])
    return combine(n, res, m)
def report(tag):
    print('==', tag)
    for k in sorted(stats): print('  %-62s %d' % (k, stats[k]))
    print("  by 3-split: multisets; largest |II \\ F0| met (number of the proof); largest |III \\ F0| met (number); largest |Bad \\ F0| met (number of Theorem A); largest |N'| met; signings of 4096")
    for pat in sorted((p for p in rec if p != '822'), key=lambda p: (len(p), tuple(-x for x in p))):
        r = rec[pat]; b = B2[pat]; print('   %-12s %8d   %3d (%3d)   %3d (%3d)   %3d (%3d)   %d' % (pat, r[0], r[1], b[0], r[2], b[1], r[3], b[0] + b[1] + 8, r[4]))
    if '822' in rec: print("  (8,2,2): largest number met of signings of II \\ F0 not bad at 3^j0: %d (allowed 2)" % rec['822'][1])
    print('  N5 nonempty, by the structure of the first live level of 5 (full groups; elements outside them): multisets, largest |N5|')
    for s in sorted(n5rec): print('   ', s, n5rec[s])
    print('  N7 nonempty, by the structure of the live level of 7 (sizes; elements outside): multisets, largest |N7|')
    for s in sorted(n7rec): print('   ', s, n7rec[s])
    print('  above 154:', top[:5]); print('  FAILURES:', len(fails), fails[:6]); sys.stdout.flush()
if __name__ == '__main__':
    mode = sys.argv[1]; seed = int(sys.argv[2]); lim = float(sys.argv[3]); t0 = time.time(); rng = random.Random(seed)
    if mode in ('ex9', 'ex15'):
        n = int(mode[2:]); part = int(sys.argv[4]) if len(sys.argv) > 4 else 0; parts = int(sys.argv[5]) if len(sys.argv) > 5 else 1; done = True; cnt = 0
        for rest in itertools.combinations_with_replacement(range(n), m - 1):
            cnt += 1
            if cnt % parts != part: continue
            analyse((0,) + rest, n, deep=(cnt % 16 == 0))
            if stats['multisets'] % 2048 == 0 and time.time() - t0 > lim: done = False; break
        report('all multisets of twelve elements containing 0 on Z_%d, part %d of %d: %s' % (n, part, parts, 'COMPLETE' if done else 'STOPPED BY THE CLOCK after %d of the list' % cnt))
    else:
        per = Counter()
        mods = {'rand': [9, 15, 21, 27, 35, 45, 45, 63, 75, 105, 135, 175, 225, 315, 385, 525], 'cls': [9, 15, 27, 45, 45, 75, 105, 135, 225, 315, 525],
                'unif': [9, 15, 21, 27, 35, 45, 63, 105], 'fam': [35, 175, 175, 245, 1225, 105, 315, 525, 735, 45, 45, 135, 225, 315, 55, 385]}[mode]
        gen = {'rand': lambda n, r: gen_struct(n, m, r), 'cls': gen_cls, 'unif': lambda n, r: [r.randrange(n) for _ in range(m)], 'fam': gen_fam}[mode]
        k = 0
        while time.time() - t0 < lim:
            for n in mods:
                for _ in range(4):
                    k += 1; analyse(gen(n, rng), n, deep=(k % 4 == 0)); per[n] += 1
        report('twelve elements, %s, seed %d; multisets by modulus %s' % (mode, seed, dict(sorted(per.items()))))
        rng2 = random.Random(seed + 1); ok = 0
        for _ in range(10):
            n = rng2.choice([15, 21, 45]); B = gen_struct(n, m, rng2); cnt, r = values(B, n)
            if cnt.get(0, 0) == analyse(B, n): ok += 1
        print('  cross-check with eng.values (bad count equal): %d of 10' % ok)
    print('seconds: %.0f' % (time.time() - t0))
