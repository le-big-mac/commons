# Referee's search in one row: climbs that keep the classes modulo 3 (first split at level 1); every count exact (cnt.py).
import sys, time, random, math
import numpy as np
from cnt import *
import t_rows
from t_rows import check, row, P2, moves_of, FAILS, NAMED, LIMIT
F0 = math.comb(22, 11)
def outcount(B, n):
    ALL = None
    for d in divisors(n):
        M = bad_matrix(B, d)
        ALL = M if ALL is None else (ALL | M)
    return int(ALL.sum()) - F0
X16 = [183, 183, 184, 184, 237, 237, 332, 332, 406, 406, 620, 620, 700, 700, 908, 908]      # T16's best sixteen on Z_945 (T20's Remark III has nine times it)
X14 = [97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870]                  # T14's best fourteen on Z_945 (the author's named_pairs22.py)
X10 = [2, 9, 15, 18, 20, 21, 22, 31, 33, 39]                                                # N1's ten on Z_45
def seeds(name):
    if name.startswith('@'):
        nn, lst = name[1:].split(':'); return int(nn), [int(x) for x in lst.split(',')]
    if name == 's16a': return 25515, [27*x for x in X16] + [1]*4 + [2]*2
    if name == 's16b': return 8505, [9*x for x in X16] + [1]*4 + [2]*2
    if name == 's16c': return 2835, [3*x for x in X16] + [1]*4 + [2]*2
    if name == 's14a': return 8505, [9*x for x in X14] + [1]*6 + [2]*2
    if name == 's14b': return 25515, [27*x for x in X14] + [1]*6 + [2]*2
    if name == 's10a': return 3645, [81*x for x in X10] + [1]*10 + [2]*2
    if name == 's10b': return 25515, [567*x for x in X10] + [1 + 3*y for y in P2([0, 35, 70, 105, 140])] + [2]*2
    for tag, n, B in NAMED:
        if name in tag: return n, list(B)
    raise SystemExit('no seed ' + name)
def climb(n, B, rng, secs, T=0.0, keep=None, label=''):
    mv = moves_of(n); B = sorted(B); cur = outcount(B, n); best = (cur, list(B)); t0 = time.time(); k = 0; acc = 0
    sp0 = check(B, n, label + ' start')['split']
    while time.time() - t0 < secs:
        C = list(B)
        vals = sorted(set(C)); v = rng.choice([x for x in vals if keep is None or x % 3 in keep] or vals)
        idx = [i for i, x in enumerate(C) if x == v]
        u = rng.random()
        if u < 0.72 or len(idx) < 2: take = idx
        elif u < 0.92 and len(idx) >= 4: take = idx[:2]
        elif u < 0.97: take = idx[:2] if len(idx) > 2 else idx
        else: take = idx[:1]
        if rng.random() < 0.2:
            same = [x for x in vals if x % 3 == v % 3 and x != v]
            w = rng.choice(same) if same else (v + rng.choice(mv)) % n
            if rng.random() < 0.5: w = (w + rng.choice(mv)) % n
        else: w = (v + rng.choice(mv)) % n
        for i in take: C[i] = w
        C.sort()
        if C == B: continue
        c = outcount(C, n); k += 1
        if c > 836930 - F0: print('ABOVE THE RECORD', n, C, c + F0, flush=True)
        if c >= cur or (T > 0 and rng.random() < math.exp((c - cur)/T)):
            if c > cur: acc += 1
            B, cur = C, c
            if cur > best[0]:
                best = (cur, list(B)); r = check(B, n); assert r['out'] == cur and r['split'] == sp0, (r['split'], sp0)
    r = check(best[1], n, label + ' best after %d counts in %.0f seconds (%d improvements)' % (k, time.time() - t0, acc))
    return best, k
if __name__ == '__main__':
    seed = int(sys.argv[1]); secs = float(sys.argv[2]); names = sys.argv[3:]
    rng = random.Random(seed); per = secs/len(names); tot = 0
    for nm in names:
        T = 0.0
        if nm.endswith('+T'): nm = nm[:-2]; T = 60.0
        n, B = seeds(nm)
        keep = None
        if nm.endswith('yz'): pass
        best, k = climb(n, B, rng, per, T=T, label=nm); tot += k
    print('climb: seed', seed, 'counts', tot, 'FAILURES:', len(FAILS))
