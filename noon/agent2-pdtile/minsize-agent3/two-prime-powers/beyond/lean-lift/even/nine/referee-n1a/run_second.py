# Referee, second look: the two statements added to the text after the first report.
# (a) Remark to Theorem 3: 3-split (9,1,1), a level of 7 with structure ((5,1,1,1,1,1,1); 0), L_7 not inside M_7
#     ==> L_5 (event of the first live level of 5) is empty, and at most 138/1024 bad (276 of 2048).
# (b) Theorem 4, added sentence: without the four patterns at most 342 bad signings of 2048.
# Exact counts with my engine (ref_eng.py).  usage: run_second.py seconds seed
import sys, time, random
import numpy as np
from ref_eng import *

budget = float(sys.argv[1]); rng = random.Random(int(sys.argv[2])); t0 = time.time()
m = 11
mods = [105, 315, 945, 525, 735, 1575, 3675, 1155, 1155, 3465, 5775, 8085]
ctxs = {}
st = {'n': 0, 'exc': 0, 'exc_L5_empty': 0, 'exc_max': 0, 'exc_at_276': 0, 'four': 0, 'four_344': 0, 'max_without': 0,
      'exc_no_live5': 0}
fails = []
bymod = {}
excmod = {}

def one(B, n):
    if n not in ctxs:
        ctxs[n] = Ctx(n, m)
    c = ctxs[n]
    S, H, dix = c.S, c.H, c.dix
    flag = c.badmat(B)
    bad = flag.any(axis=1)
    cnt = 2 * int(bad.sum())
    st['n'] += 1
    bymod[n] = bymod.get(n, 0) + 1
    j0, split, parts = three_split(B, n)
    first = {}
    for q in c.bigprimes:
        for i, groups in tree_levels(B, n, q):
            fulls = [g for g in groups if g[2]]
            if fulls:
                L = np.zeros(H, bool)
                for d in c.Ldivs[(q, i)]:
                    L |= flag[:, dix[d]]
                mem, subs, _ = fulls[0]
                first[q] = (i, tuple(len(s) for s in subs), m - len(mem), subs, L)
                break
    def has(q, sizes):
        return q in first and first[q][1] == sizes and first[q][2] == 0
    four = split == (9, 1, 1) and has(5, (7, 1, 1, 1, 1)) and has(7, (5,) + (1,) * 6) and has(11, (1,) * 11)
    if four:
        st['four'] += 1
        st['four_344'] += (cnt == 344)
        if cnt != 344:
            fails.append(('four patterns without 344', n, list(B), cnt))
    else:
        st['max_without'] = max(st['max_without'], cnt)
        if cnt > 342:
            fails.append(('more than 342 without the four patterns', n, list(B), cnt))
    if split == (9, 1, 1) and has(7, (5,) + (1,) * 6):
        i7, _, _, subs, L7 = first[7]
        T = subs[0]
        sing = [s[0] for s in subs[1:]]
        v = S[:, sing[0]]
        M7 = (S[:, T].sum(axis=1) == v)
        for t in sing[1:]:
            M7 &= (S[:, t] == v)
        if (L7 & ~M7).any():
            st['exc'] += 1
            excmod[n] = excmod.get(n, 0) + 1
            if 5 not in first:
                st['exc_no_live5'] += 1
                fails.append(('exceptional case without a live level of 5', n, list(B)))
            else:
                if not has(5, (6, 2, 1, 1, 1)):
                    fails.append(('exceptional case without ((6,2,1,1,1);0)', n, list(B)))
                if first[5][4].any():
                    fails.append(('exceptional case: L_5 not empty', n, list(B), int(first[5][4].sum())))
                else:
                    st['exc_L5_empty'] += 1
            st['exc_max'] = max(st['exc_max'], cnt)
            st['exc_at_276'] += (cnt == 276)
            if cnt > 276:
                fails.append(('exceptional case above 138/1024', n, list(B), cnt))

while time.time() - t0 < budget:
    n = rng.choice(mods)
    u = crt_units(n)
    f = factor(n)
    idx = list(range(m)); rng.shuffle(idx)
    sing, T = idx[:6], idx[6:]
    u1, u2, t1, t2, t3 = T
    var = rng.random()
    comps = {}
    comps[7] = pattern_tree([T] + [[t] for t in sing], 7, f[7], rng.randint(1, f[7]), rng)
    comps[3] = pattern_tree([[t for t in idx if t not in (u1, u2)], [u1], [u2]], 3, f[3], rng.randint(1, f[3]), rng)
    if var < 0.75:
        five = [sing, [u1, u2], [t1], [t2], [t3]]
    elif var < 0.85:   # near miss at 5
        five = [sing + [t1], [u1, u2], [t2], [t3]]
    else:              # the four patterns (heavy structure of 5)
        j5 = list(range(m)); rng.shuffle(j5)
        five = [j5[:7]] + [[t] for t in j5[7:]]
    comps[5] = pattern_tree(five, 5, f[5], rng.randint(1, f[5]), rng)
    if 11 in f:
        comps[11] = dict(zip(range(m), rng.sample(range(11), 11))) if rng.random() < 0.75 else \
            rand_tree(list(range(m)), 11, 1, rng, stay=0.0, heavy=0.2)
    B = combine(n, comps, u)
    one(B, n)
    if rng.random() < 0.25:
        B2 = list(B)
        B2[rng.randrange(m)] = rng.randrange(n)
        one(B2, n)

print('multisets of eleven elements:', st['n'], '| by modulus', sorted(bymod.items()))
print('exceptional case (3-split (9,1,1), heavy structure at 7, L_7 not inside M_7):', st['exc'], '| by modulus', sorted(excmod.items()))
print('   of these with L_5 empty:', st['exc_L5_empty'], '| largest count there (of 2048):', st['exc_max'],
      '| with exactly 276 (138/1024):', st['exc_at_276'])
print('with the four patterns:', st['four'], '| of these with exactly 344:', st['four_344'],
      '| largest count without the four patterns:', st['max_without'])
print('false positives of the filter removed:', sum(c.falsepos for c in ctxs.values()))
print('FAILURES:', len(fails), fails[:5])
print('seconds %.0f' % (time.time() - t0))
