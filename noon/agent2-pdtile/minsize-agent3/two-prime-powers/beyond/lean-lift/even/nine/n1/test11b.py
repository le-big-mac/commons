"""Eleven elements, added after the first referee's report (its optional point 6).  Exact as test11.py (the 1024
signings with first sign +, every event closed under negation; "bad at d" from the definition).
Asserted: (a) the Remark after Theorem 3: if the 3-split is (9,1,1), the live level of 7 has structure
((5,1,1,1,1,1,1); 0) and L_7 is not inside M_7 (the exceptional case), then L_5 is EMPTY and the multiset has at
most 138/1024 bad; (b) a multiset without the four patterns has at most 171 of the 1024, i.e. 342 of 2048.
Every multiset also goes through test11.analyse (all assertions of test11.py).   usage: test11b.py SEED SECONDS"""
import sys, random, time
from collections import Counter
import numpy as np
import test11 as t
m, A, N = t.m, t.A, t.N
st = Counter(); fails = []; big = Counter()
def extra(B, n):
    B = list(B); Bm = np.array(B); bad = {}; fz = {}
    for d, R, f in t.info(n):
        bad[d] = ~np.any(A @ R[Bm % d], axis=1); fz[d] = f
    allbad = np.zeros(N, dtype=bool)
    for d in bad: allbad |= bad[d]
    nbad = int(allbad.sum()); j = 1; pat = (m,)
    while n % 3 ** j == 0:
        cl = Counter(b % 3 ** j for b in B)
        if len(cl) > 1: pat = tuple(sorted(cl.values(), reverse=True)); break
        j += 1
    lev = {}
    for q in (5, 7, 11):
        i = 1
        while n % q ** i == 0:
            groups = {}
            for k, b in enumerate(B): groups.setdefault(b % q ** (i - 1), {}).setdefault(b % q ** i, []).append(k)
            full = [list(g.values()) for g in groups.values() if len(g) == q]
            if full:
                L = np.zeros(N, dtype=bool)
                for d in bad:
                    f = fz[d]
                    if f and max(f) == q and f[q] == i: L |= bad[d]
                G = full[0]; lev[q] = (tuple(sorted((len(s) for s in G), reverse=True)), m - sum(len(s) for s in G), L, G, i, len(full)); break
            i += 1
    four = (pat == (9, 1, 1) and 5 in lev and lev[5][:2] == ((7, 1, 1, 1, 1), 0) and 7 in lev and lev[7][:2] == ((5, 1, 1, 1, 1, 1, 1), 0)
            and 11 in lev and lev[11][:2] == ((1,) * 11, 0))
    st['multisets'] += 1
    if four: st['with the four patterns'] += 1
    else:
        big['without the four patterns'] = max(big['without the four patterns'], nbad)
        if nbad > 171: fails.append(('more than 342/2048 without the four patterns', B, n, nbad))
    if pat == (9, 1, 1) and 7 in lev and lev[7][:2] == ((5, 1, 1, 1, 1, 1, 1), 0):
        sizes, R, L, G, i, nf = lev[7]
        T = [s for s in G if len(s) == 5][0]; S = [s[0] for s in G if len(s) == 1]
        v = A[:, S[0]]; main = np.all(A[:, S] == v[:, None], axis=1) & (A[:, T].sum(1) == v)
        if (L & ~main).any():
            st['exceptional case (L_7 not inside M_7 under (9,1,1))'] += 1
            ok5 = 5 in lev and lev[5][:2] == ((6, 2, 1, 1, 1), 0)
            if not ok5: fails.append(('exceptional case without (6,2,1,1,1)', B, n))
            else:
                if lev[5][2].any(): fails.append(('exceptional case: L_5 not empty', B, n, int(lev[5][2].sum())))
                else: st['exceptional case with L_5 empty'] += 1
            if nbad > 138: fails.append(('exceptional case above 138', B, n, nbad))
            big['exceptional case'] = max(big['exceptional case'], nbad)
            if nbad == 138: st['exceptional case with exactly 138/1024'] += 1
if __name__ == '__main__':
    seed = int(sys.argv[1]); lim = float(sys.argv[2]); rng = random.Random(seed); t0 = time.time(); per = Counter()
    mods = [105, 315, 525, 1155, 1155, 1575, 3465]
    while time.time() - t0 < lim:
        for n in mods:
            for _ in range(5):
                r = rng.random()
                B = t.gen_x7(n, rng) if r < 0.7 else (t.gen_eq(n, rng) if (r < 0.85 and n % 1155 == 0) else t.gen_struct(n, rng))
                t.analyse(B, n); extra(B, n); per[n] += 1
    print('== eleven elements, the exceptional case of Theorem 3 and "at most 342"; seed %d; multisets by modulus %s' % (seed, dict(sorted(per.items()))))
    print('   kinds: built for Lemma 7 (about 7 in 10), the four patterns with near misses (on multiples of 1155), tree-shaped random')
    for k in sorted(st): print('  %-58s %d' % (k, st[k]))
    print('  largest number of bad signings (of 1024) met: in the exceptional case %d (allowed 138); without the four patterns %d (allowed 171)' % (big['exceptional case'], big['without the four patterns']))
    print('  FAILURES of this program: %d %s' % (len(fails), fails[:4]))
    print('  FAILURES of the assertions of test11.py on the same multisets: %d %s' % (len(t.fails), t.fails[:4]))
    print('seconds: %.0f' % (time.time() - t0))
