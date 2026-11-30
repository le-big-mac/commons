# The WHOLE row (6,6,4) on Z_15, exhaustively: every multiset of sixteen elements of Z_15 with classes of 6, 6, 4
# elements modulo 3, with EVERY distribution over the five classes modulo 5 (not only (4,4,4,2,2) and (6,4,2,2,2)).
# A multiset is a 3 x 5 matrix of multiplicities (rows K, K', D; columns the classes modulo 5), row sums (6,6,4).
# Reduced by the symmetries b -> u*b + t of Z_15 that keep the row D: the 20 affine maps of the columns and the
# exchange of the rows K, K' (each a unit multiple and a translation of Z_15; "bad at d" is invariant under them).
# For every class of matrices: exact counts by rfcore; assertions of Lemma E664 (1), (2), (3), of the trade, of the
# 1872, of the row's 2348, of Lemma T, and of Lemma N16 (e) as it is used in the trade.
import sys, time, itertools
sys.path.insert(0, '/home/agent3/lean/lift-check/even/seventeen/referee-t16b')
import rfcore as rc
import numpy as np

t0 = time.time()
def comps(total, parts):
    if parts == 1:
        yield (total,); return
    for a in range(total + 1):
        for rest in comps(total - a, parts - 1):
            yield (a,) + rest
c6 = np.array(list(comps(6, 5)), dtype=np.int64)     # 210
c4 = np.array(list(comps(4, 5)), dtype=np.int64)     # 70
assert len(c6) == 210 and len(c4) == 70
# all matrices as N x 15
i, j, k = np.meshgrid(np.arange(210), np.arange(210), np.arange(70), indexing='ij')
i = i.ravel(); j = j.ravel(); k = k.ravel()
allm = np.concatenate([c6[i], c6[j], c4[k]], axis=1).astype(np.int8)          # N x 15
def keyof(idx):
    out = np.zeros(len(allm), dtype=np.int64)
    for t, col in enumerate(idx):
        out += allm[:, col].astype(np.int64) * int(pw[t])
    return out
N = len(allm)
pw = 7 ** np.arange(15, dtype=np.int64)
best = None
for a in (1, 2, 3, 4):
    for b in range(5):
        perm = [(a * c + b) % 5 for c in range(5)]            # new column perm[c] takes old column c
        inv = [perm.index(c) for c in range(5)]
        for swap in (0, 1):
            rows = (1, 0, 2) if swap else (0, 1, 2)
            idx = [5 * r + inv[c] for r in rows for c in range(5)]
            key = keyof(idx)
            best = key if best is None else np.minimum(best, key)
own = keyof(list(range(15)))
reps = allm[own == best].astype(np.int64)
print('matrices with row sums (6,6,4):', N, '; classes under the 40 symmetries (multisets counted):', len(reps), flush=True)

# residue of Z_15 for (row r, column c): r mod 3 and c mod 5; row K -> 1, K' -> 2, D -> 0
res = [[next(x for x in range(15) if x % 3 == rr and x % 5 == c) for c in range(5)] for rr in (1, 2, 0)]
n = 15
fails = []
stat = {}          # structure at 5 -> dict of maxima
hist = {}          # (structure, Sp, Np) -> number of classes
big = dict(Sp=(-1, None), SpNp=(-1, None), beyond=(-1, None), eq3=(-1, None))
cases_seen = {}    # structure -> set of tuples (a>0, b>0, c>0, d>0)
for idx, mrow in enumerate(reps):
    mat = mrow.reshape(3, 5)
    B = []
    for r in range(3):
        for c in range(5):
            B += [res[r][c]] * int(mat[r, c])
    R = rc.analyse(B, n)
    assert R['split'] == (6, 6, 4) and R['j0'] == 1
    cols = tuple(sorted((int(x) for x in mat.sum(axis=0)), reverse=True))
    live = all(x > 0 for x in cols)
    st = cols if live else ('not live',) + cols
    Sp, Np, eq3, bey = R['Sp'], R['Np'], R['eq3'], R['beyond']
    bad = []
    if R['lowT'] != 0: bad.append('Lemma T')
    if eq3 > 1872: bad.append('eq3 > 1872')
    if Sp > 18: bad.append('Sp > 18')
    if Sp + Np > 140: bad.append('Sp + Np > 140')
    if bey > 2348: bad.append('beyond > 2348')
    if st == (4, 4, 4, 2, 2) and Sp > 4: bad.append('(2): Sp > 4')
    if st == (6, 4, 2, 2, 2) and Sp > 8: bad.append('(3): Sp > 8')
    if Np > 136: bad.append('Np > 136')
    if Np > 128 and st != (4, 4, 4, 2, 2): bad.append('Np > 128 elsewhere')
    if Np > 120 and st not in ((4, 4, 4, 2, 2), (6, 4, 2, 2, 2)): bad.append('Np > 120 elsewhere')
    if R['union4'] != bey: bad.append('cover')
    if bad:
        fails.append((bad, B, R))
        print('FAILURE', bad, B, R, flush=True)
    s = stat.setdefault(st, dict(count=0, Sp=0, Np=0, SpNp=0, beyond=0))
    s['count'] += 1
    s['Sp'] = max(s['Sp'], Sp); s['Np'] = max(s['Np'], Np); s['SpNp'] = max(s['SpNp'], Sp + Np); s['beyond'] = max(s['beyond'], bey)
    if Sp > 0:
        hist[(st, Sp, Np)] = hist.get((st, Sp, Np), 0) + 1
        cases_seen.setdefault(st, {})
        key = tuple(R[x] for x in ('case_a', 'case_b', 'case_c', 'case_d'))
        cases_seen[st][key] = cases_seen[st].get(key, 0) + 1
    for nm, val in (('Sp', Sp), ('SpNp', Sp + Np), ('beyond', bey), ('eq3', eq3)):
        if val > big[nm][0]:
            big[nm] = (val, list(B))
    if idx % 10000 == 0:
        print('...', idx, round(time.time() - t0), 's', flush=True)
print('classes counted:', len(reps), '; failures:', len(fails))
print('largest |S\'|:', big['Sp'])
print('largest |S\'| + |N\'|:', big['SpNp'])
print('largest count outside F_0:', big['beyond'])
print('largest number of bad signings with three equal sums outside F_0:', big['eq3'])
print('by the sizes of the classes modulo 5 (sorted; "not live" = an empty class): classes, largest S\', N\', S\'+N\', outside F_0')
for st in sorted(stat, key=lambda s: (-stat[s]['SpNp'], str(s))):
    s = stat[st]
    if s['Sp'] > 0 or s['Np'] > 0:
        print('  ', st, s)
print('classes with S\' not empty, by (sizes modulo 5, |S\'|, |N\'|):')
for kk in sorted(hist, key=str):
    print('  ', kk, hist[kk])
print('classes with S\' not empty, by sizes modulo 5 and the numbers of signings in the cases (a), (b), (c), (d):')
for st in sorted(cases_seen, key=str):
    print('  ', st, cases_seen[st])
print('seconds', round(time.time() - t0))
