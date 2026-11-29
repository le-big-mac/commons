"""Role T12, after the referees' second looks.
 named2: the four multisets of the two second looks, counted from the definition (all 4096 signings, every divisor):
   the first referee's two multisets on Z_245 against the paragraph "Exactness" of Lemma N12, cases (iii) and (iv), as it was worded
   at the second look; its multiset on Z_315 with c = 2 (Theorem C); the second referee's multiset on Z_1155 for the row (10,1,1).
 row98 SEED SECONDS: Remark A' (the second referee's): for the 3-split (10,1,1), |Bad \\ F0| <= 98; more exactly, with A = the ten and
   one of the two single elements: if for neither single element the first live level of 5 of A has structure ((7,1,1,1,1); 0), then
   |II \\ F0| <= 88; and if |II \\ F0| >= 90 then |N'| <= 6.  Every multiset also goes through the assertions of t12test.py (92 for the row)
   and of t12c.py (Theorem C, the additions to Lemma N12)."""
import sys, random, time
from collections import Counter
import numpy as np
import t12test as T
import t12c as C
from t12lib import *
m = 12; A = T.A; N = T.N; F0 = T.F0
def counts(B, n):
    B = list(B); Bm = np.array(B); pat, j0 = split3(B, n); l5 = live_levels(B, n, 5); l7 = live_levels(B, n, 7)
    i1 = l5[0][0] if l5 else 0; l1 = l7[0][0] if l7 else 0
    al = np.zeros(N, dtype=bool); Np = np.zeros(N, dtype=bool); II = np.zeros(N, dtype=bool); III = np.zeros(N, dtype=bool); N7 = np.zeros(N, dtype=bool)
    for d, R, f in info(n):
        bd = ~np.any(A @ R[Bm % d], axis=1); al |= bd; v3 = f.get(3, 0)
        if d > 1 and v3 == 0: Np |= bd
        if j0 and v3 == j0: II |= bd
        if j0 and v3 > j0: III |= bd
        if l1 and d == 7 ** l1 * (5 ** i1 if i1 else 1): N7 |= bd
    return dict(bad=int(al.sum()), pat=pat, j0=j0, i1=i1, l1=l1, N=int((Np & ~F0).sum()), II=int((II & ~F0).sum()), III=int((III & ~F0).sum()), out=int((al & ~F0).sum()), N7=int((N7 & ~F0).sum()))
def seven_structure(B, n, l, i1):
    """the full group at level l of 7 and the elements outside it, with what the paragraph "Exactness" asks of them"""
    groups = {}
    for k, b in enumerate(B): groups.setdefault(b % 7 ** (l - 1), {}).setdefault(b % 7 ** l, []).append(k)
    full = [g for g in groups.values() if len(g) == 7][0]; inside = set(k for s in full.values() for k in s)
    sizes = sorted((len(s) for s in full.values()), reverse=True); singles = [s[0] for s in full.values() if len(s) == 1]
    outside = [k for k in range(len(B)) if k not in inside]; q = 5 ** i1 if i1 else 1
    out = {'sizes of the full group at level %d of 7' % l: sizes, 'elements outside it': [B[k] for k in outside],
           'the single elements congruent modulo 5^i1': len(set(B[k] % q for k in singles)) == 1,
           'the outside elements one subclass at that level of 7 (congruent modulo 7^l)': len(set(B[k] % 7 ** l for k in outside)) == 1,
           'the outside elements congruent modulo 5^i1': len(set(B[k] % q for k in outside)) == 1}
    def fullgroup5(idx): return i1 > 0 and len(idx) == 5 and len(set(B[k] % 5 ** (i1 - 1) for k in idx)) == 1 and len(set(B[k] % q for k in idx)) == 5
    T4 = [s for s in full.values() if len(s) == 4]
    if T4: out['T_4 with a single element a full group at level i1 of 5'] = fullgroup5(T4[0] + singles[:1])
    if len(outside) == 5: out['the five outside a full group at level i1 of 5'] = fullgroup5(outside)
    return out
def heavy5(Asub):
    """first live level of 5 of the multiset Asub has structure ((7,1,1,1,1); 0)"""
    i = 1
    while True:
        cl = Counter(a % 5 ** i for a in Asub)
        if len(cl) > 1: break
        i += 1
        if i > 6: return False
    return len(set(a % 5 ** (i - 1) for a in Asub)) == 1 and sorted(cl.values()) == [1, 1, 1, 1, 7]
if __name__ == '__main__':
    mode = sys.argv[1]; t0 = time.time()
    if mode == 'named2':
        for B, n, note in (([35, 49, 57, 70, 98, 105, 140, 147, 175, 196, 197, 210], 245, "the first referee's multiset against (iii) as it was worded"),
                           ([0, 1, 8, 35, 50, 70, 105, 140, 175, 197, 204, 210], 245, "the first referee's multiset against (iv) as it was worded")):
            c = counts(B, n); T.analyse(B, n, deep=True); C.extra(B, n)
            print('%s on Z_%d (%s): first live level of 5: i1 = %d; live level of 7: l = %d' % (B, n, note, c['i1'], c['l1']))
            for k, v in seven_structure(B, n, c['l1'], c['i1']).items(): print('    %s: %s' % (k, v))
            print("    number of signings outside F0 bad at 7^l 5^i1 (|N7|): %d;  |N'| = %d;  bad signings: %d of 4096" % (c['N7'], c['N'], c['bad']))
        B, n = [36, 84, 153, 207, 243, 245, 245, 261, 280, 280, 294, 297], 315
        c = counts(B, n); T.analyse(B, n, deep=True); nbad, cc, c12 = C.extra(B, n)
        print("%s on Z_%d (the first referee's multiset with c = 2): bad signings %d of 4096; 3-split %s at level %d; (1) and (2): %s; c = %s; 1046 + 4c = %s" % (B, n, nbad, c['pat'], c['j0'], c12, cc, 1046 + 4 * cc if cc is not None else None))
        B, n = [165, 195, 255, 345, 483, 490, 672, 810, 819, 875, 960, 966], 1155
        c = counts(B, n); T.analyse(B, n, deep=True); C.extra(B, n)
        print("%s on Z_%d (the second referee's multiset for the row (10,1,1)): 3-split %s at level %d; |II \\ F0| = %d, |III \\ F0| = %d, |N'| = %d, |Bad \\ F0| = %d; bad signings %d of 4096" % (B, n, c['pat'], c['j0'], c['II'], c['III'], c['N'], c['out'], c['bad']))
        print('assertions of t12test.py on the four multisets: FAILURES %d %s; of t12c.py: FAILURES %d %s' % (len(T.fails), T.fails[:3], len(C.xfails), C.xfails[:3]))
    elif mode == 'row98':
        from t12small import gen_heavy11
        seed = int(sys.argv[2]); lim = float(sys.argv[3]); rng = random.Random(seed); st = Counter(); fl = []; big = Counter(); per = Counter()
        def aligned(e):
            """eleven elements on Z_e: (7,1,1,1,1) at 5; at 7 a class of five = the four single elements of 5 and one element u of the class of seven,
            the other six alone; at 11 (if it divides e) all different; returns the multiset and the place of u"""
            f, mods, coef = crt_maker(e); idx = list(range(11)); rng.shuffle(idx); H5 = idx[:7]; S5 = idx[7:]; u = H5[0]; res = {}
            for p, a in f.items():
                if p == 5: r = place(5, a, [[H5] + [[s] for s in S5]], 11, rng)
                elif p == 7: r = place(7, a, [[S5 + [u]] + [[x] for x in H5[1:]]], 11, rng)
                else: r = rng.sample(range(p ** a), 11) if p ** a >= 11 else [rng.randrange(p ** a) for _ in range(11)]
                res[p] = r
            if rng.random() < 0.25:
                i = rng.randrange(11); p = rng.choice(list(f)); res[p][i] = rng.randrange(p ** f[p])
            return combine(e, res, 11), u
        while time.time() - t0 < lim:
            for e in (385, 35, 385, 175, 385, 55):
                if rng.random() < 0.6: A11, u = aligned(e)
                else: A11 = gen_heavy11(e, rng) if rng.random() < 0.8 else gen_struct(e, 11, rng); u = rng.randrange(11)
                n = 3 * e; u2 = A11[u] if rng.random() < 0.85 else rng.randrange(e)
                ten = [C.crt([0, a], [3, e], n) for i, a in enumerate(A11) if i != u]; x1 = C.crt([1, A11[u]], [3, e], n); x2 = C.crt([2, u2], [3, e], n)
                B = ten + [x1, x2]; T.analyse(B, n); C.extra(B, n); c = counts(B, n); st['multisets'] += 1; per[n] += 1
                if c['pat'] != (10, 1, 1): st['multisets with another 3-split (not counted below)'] += 1; continue
                hv = heavy5(ten + [x1]) or heavy5(ten + [x2]); big['II'] = max(big['II'], c['II']); big['Bad'] = max(big['Bad'], c['out']); big['N'] = max(big['N'], c['N'])
                st['multisets of split (10,1,1)'] += 1
                if hv: st['of these, with ((7,1,1,1,1); 0) at 5 for the ten and a single element'] += 1
                if c['out'] > 98: st['FAIL more than 98'] += 1; fl.append((B, n, c['out']))
                if not hv and c['II'] > 88: st['FAIL II above 88 without the structure'] += 1; fl.append((B, n, c['II']))
                if c['II'] >= 90 and c['N'] > 6: st["FAIL II >= 90 with N' above 6"] += 1; fl.append((B, n, c['II'], c['N']))
                if c['out'] == 98: st['of these, with exactly 98 beyond sum 0'] += 1
                if c['II'] == 92: st['of these, with II = 92'] += 1
        print("== row98, seed %d: built for Remark A' (6 of 10: the eleven laid as in the second referee's multiset: (7,1,1,1,1) at 5, at 7 a class of five made of the four single elements of 5 and one element u of the seven, 11 all different, about 1 in 4 with one residue redrawn; 4 of 10: the family of the earlier run for the row); the ten at 0 modulo 3, u at 1 and, in 85 of 100, a copy of u at 2 modulo 3; multisets by modulus %s" % (seed, dict(sorted(per.items()))))
        for k in sorted(st): print('  %-72s %d' % (k, st[k]))
        print("  largest met: II \\ F0 %d (allowed 92), N' %d, Bad \\ F0 %d (Remark A' allows 98)" % (big['II'], big['N'], big['Bad']))
        print("  FAILURES of Remark A': %d %s; of the assertions of t12test.py: %d %s; of t12c.py: %d %s" % (len(fl), fl[:3], len(T.fails), T.fails[:3], len(C.xfails), C.xfails[:3]))
    print('seconds: %.0f' % (time.time() - t0))
