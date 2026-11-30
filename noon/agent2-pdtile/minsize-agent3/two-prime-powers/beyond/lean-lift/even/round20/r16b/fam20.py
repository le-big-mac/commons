"""R16b: structured families of twenty elements with first split (16,2,2); exact pieces (pieces20.pieces) of each.
usage: fam20.py SEED SECONDS MODE
A multiset is built from 3-addresses (a tree of classes modulo 3, 9, 27, 81), residues modulo 5 (or 25) and 7 (or 49),
and for some modes 11 or 13, by the Chinese remainder theorem.  Elements come in pairs (equal elements) unless broken.
Asserted for every multiset: T = 22880; BAD = |T u S u W u N'| ; XW <= 2208 + YW; YW <= 18 and YW = 0 unless C has
3-split (6,6,4); the injectivity of eta and eta' on S; S <= 544; S + 4 YW + NP <= 2722 (the trade) is REPORTED, with
the largest value by structure of 5, and a failure of BAD <= 34434 is printed as RECORD."""
import sys, time, random
import numpy as np
from collections import Counter
import pieces20, lib18
seed = int(sys.argv[1]); secs = float(sys.argv[2]); mode = sys.argv[3]
rnd = random.Random(seed); t0 = time.time()
# trees for the class of sixteen as lists of pairs: each child of C at level 2 is a list of level-3 children, each a list of level-4 leaves (numbers of PAIRS)
TREES = {
 '664a': [[[1], [1], [1]], [[1], [1], [1]], [[2]]],           # ((2,2,2),(2,2,2),4)
 '664b': [[[1], [1], [1]], [[1], [1], [1]], [[1], [1]]],      # ((2,2,2),(2,2,2),(2,2))
 '664c': [[[2], [1]], [[1], [1], [1]], [[2]]],                # ((4,2),(2,2,2),4)
 '664d': [[[1], [1], [1]], [[1], [1], [1]], [[1, 1]]],        # the four splits at level 4
 '664e': [[[1, 1], [1]], [[1], [1], [1]], [[2]]],
 '664r': [[[1], [1], [1]], [[1, 1, 1]], [[2]]],               # the record's tree: the sixes split at levels 3 and 4
 '664s': [[[1], [1], [1]], [[1, 1, 1]], [[1], [1]]],
 '664t': [[[1], [1], [1]], [[1, 1, 1]], [[1, 1]]],
 '1222a': [[[2, 1, 1], [1], [1]], [[1]], [[1]]],              # C = (12,2,2), its class of twelve (8,2,2), the eight (4,2,2)
 '1222b': [[[1, 1, 1], [2], [1]], [[1]], [[1]]],              # C = (12,2,2), its class of twelve (6,4,2)
 '1042a': [[[1, 1, 1], [1], [1]], [[2]], [[1]]],              # ((6,2,2),4,2)
 '1042b': [[[1], [1], [1, 1, 1]], [[1], [1]], [[1]]],
 '862a': [[[2], [1], [1]], [[1], [1], [1]], [[1]]],           # ((4,2,2),(2,2,2),2)
 '844a': [[[2], [1], [1]], [[2]], [[2]]],                     # ((4,2,2),4,4)
 '844b': [[[1], [1], [1, 1]], [[1], [1]], [[2]]],
 '16a': [[[2], [2], [2]], [[1]], [[1]]],
}
# pad every tree to eight pairs: add pairs to the first leaf of the first child if short
def npairs(t): return sum(sum(sum(l) for l in ch) for ch in t)
for k, t in TREES.items():
    while npairs(t) < 8: t[0][0][0] += 1
    assert npairs(t) == 8, k
def addresses(tree, top):
    """3-addresses modulo 3^top of the ten pairs: C in class 0 modulo 3, P in 1, P' in 2"""
    out = []
    for a, ch in enumerate(tree):
        for b, l3 in enumerate(ch):
            for c, k in enumerate(l3):
                for _ in range(k):
                    r = 0 + 3 * a + 9 * b + 27 * c
                    out.append(r % 3 ** top)
    out.append(1 + 3 * rnd.randrange(3 ** (top - 1))); out.append(2 + 3 * rnd.randrange(3 ** (top - 1)))
    return out
def place(sizes, q):
    """residues modulo q for ten pairs: a random arrangement with the numbers of pairs per class given by sizes"""
    cls = rnd.sample(range(q), len(sizes)); lab = []
    for c, s in zip(cls, sizes): lab += [c] * s
    rnd.shuffle(lab); return lab
def crt(res, mods):
    n = 1
    for m in mods: n *= m
    x = 0
    for r, m in zip(res, mods):
        M = n // m; x += r * M * pow(M, -1, m)
    return x % n
P5 = [(2, 2, 2, 2, 2)] * 6 + [(3, 2, 2, 2, 1), (3, 3, 2, 1, 1), (4, 2, 2, 1, 1), (2, 2, 2, 2, 1, 1)[:5], (3, 3, 3, 1), (4, 2, 2, 2)]
P7 = [(2, 2, 2, 1, 1, 1, 1)] * 4 + [(3, 2, 1, 1, 1, 1, 1), (4, 1, 1, 1, 1, 1, 1), (2, 2, 2, 2, 1, 1), (2, 2, 2, 2, 2), (1,) * 7 + (3,)][:4] + [(10,)]
P5 = [s for s in P5 if sum(s) == 10]; P7 = [s for s in P7 if sum(s) == 10]
def build(mode):
    if mode == 'trade':
        tname = rnd.choice(['664a', '664b', '664c', '664d', '664e', '664r', '664r', '664s', '664t']); s5 = (2, 2, 2, 2, 2); s7 = rnd.choice(P7); mods = [81, 5, 7]; brk = 0.0
    elif mode == 'mixed':
        tname = rnd.choice(list(TREES)); s5 = rnd.choice(P5); s7 = rnd.choice(P7); mods = [81, 5, 7]; brk = 0.5
    elif mode == 'm25':
        tname = rnd.choice(list(TREES)); s5 = rnd.choice(P5); s7 = rnd.choice(P7); mods = [27, 25, 7]; brk = 0.3
    elif mode == 'm49':
        tname = rnd.choice(list(TREES)); s5 = rnd.choice(P5); s7 = rnd.choice(P7); mods = [27, 5, 49]; brk = 0.3
    elif mode == 'm11':
        tname = rnd.choice(list(TREES)); s5 = rnd.choice(P5); s7 = rnd.choice(P7); mods = [27, 5, 7, 11]; brk = 0.3
    elif mode == 'm13':
        tname = rnd.choice(list(TREES)); s5 = rnd.choice(P5); s7 = rnd.choice(P7); mods = [27, 5, 7, 13]; brk = 0.3
    top = {81: 4, 27: 3}[mods[0]]
    a3 = addresses(TREES[tname], top)
    cols = [a3]
    for m in mods[1:]:
        if m == 5: cols.append(place(s5, 5))
        elif m == 25:
            base = place(s5, 5); cols.append([b + 5 * (rnd.randrange(5) if rnd.random() < 0.3 else 0) for b in base])
        elif m == 7: cols.append(place(s7, 7))
        elif m == 49:
            base = place(s7, 7); cols.append([b + 7 * (rnd.randrange(7) if rnd.random() < 0.3 else 0) for b in base])
        elif m in (11, 13):
            k = rnd.choice([1, 1, 2, m - 1, m]); cl = rnd.sample(range(m), min(k, m)); cols.append([rnd.choice(cl) for _ in range(10)])
    B = []
    for i in range(10):
        res = [c[i] for c in cols]; x = crt(res, mods); y = x
        if rnd.random() < brk / 3:        # break the pair: move one element to another class modulo one of the primes other than 3
            j = rnd.randrange(1, len(mods)); res2 = res[:]; res2[j] = rnd.randrange(mods[j]); y = crt(res2, mods)
        B += [x, y]
    n = 1
    for m in mods: n *= m
    return tname, B, n
best = {}; cnt = 0; fails = 0; mx = Counter(); kinds = Counter(); by5 = {}
while time.time() - t0 < secs:
    tname, B, n = build(mode)
    try: p = pieces20.pieces(B, n)
    except AssertionError as e:
        print('SKIP (not the first split (16,2,2) as built?)', tname, B, n, e); continue
    cnt += 1; st = pieces20.struct(B, n); c = p['C']; s5 = st.get(5); kinds[(tname, c['split'])] += 1
    tr = p['S'] + 4 * p['YW'] + p['NP']
    ok = (p['T'] == 22880 and p['BAD'] <= p['T'] + p['S'] + p['W'] + p['NP'] and p['XW'] <= 2208 + p['YW'] and p['YW'] <= 18 and (p['YW'] == 0 or c['split'] == (6, 6, 4))
          and p['injS'] and p['S'] <= 544 and p['W'] <= 4 * p['XW'])
    if not ok: fails += 1; print('FAIL', tname, B, n, p, st, flush=True)
    if p['BAD'] > 34434: print('RECORD', tname, B, n, p, st, flush=True)
    for key, val in (('BAD', p['BAD']), ('S', p['S']), ('NP', p['NP']), ('XW', p['XW']), ('YW', p['YW']), ('trade', tr), ('S+NP', p['S'] + p['NP']), ('SC', c.get('SC', 0)), ('NPnot44444', p['NP'] if s5 != (4, 4, 4, 4, 4) else 0),
                     ('trade if YW>0', tr if p['YW'] > 0 else 0), ('S if YW>0', p['S'] if p['YW'] > 0 else 0), ('S1-S', p['S1'] - p['S'])):
        if val > mx[key]:
            mx[key] = val; best[key] = (tname, B, n, p, st)
    j0_, C_, P_, P2_ = pieces20.reorder(B, n); q5 = 25 if n % 25 == 0 else 5
    key5 = (st.get(q5), tuple(sorted(Counter(b % q5 for b in C_).values(), reverse=True)), c['split'] == (6, 6, 4))
    r = by5.setdefault(key5, dict(count=0, S=0, YW=0, trade=0, NP=0, BAD=0, XW=0)); r['count'] += 1
    for k_, v_ in (('S', p['S']), ('YW', p['YW']), ('trade', tr), ('NP', p['NP']), ('BAD', p['BAD']), ('XW', p['XW'])): r[k_] = max(r[k_], v_)
    if p['YW'] > 0 or p['BAD'] >= 34000 or tr > 2600:
        print('LINE', tname, n, B, 'BAD', p['BAD'], 'T,S,W,NP', p['T'], p['S'], p['W'], p['NP'], 'XW', p['XW'], 'YW', p['YW'], 'C', c, 'least', p['byleast'], st, flush=True)
print('multisets counted: %d; failures of the asserted clauses: %d; seconds %.0f' % (cnt, fails, time.time() - t0))
print('by tree and 3-split of C:', dict(kinds))
print('by (classes of B modulo 5 or 25; classes of C modulo it; C has 3-split (6,6,4)): the largest of each piece')
for k_ in sorted(by5, key=str): print('  ', k_, by5[k_])
for key in mx: print('largest %s: %d at' % (key, mx[key]), best[key])
