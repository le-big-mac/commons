# ALL multisets of eighteen elements of Z_15 with classes of sizes (6,6,6) modulo 3, up to the symmetries
# (permuting the three classes modulo 3 and the five classes modulo 5; both leave every count below unchanged by (F1)).
# A multiset is a 3 x 5 matrix of multiplicities with row sums 6.  Every count exact, from the definition (ref18core).
# usage: exh15.py PART NPARTS
import sys, time, itertools
from collections import defaultdict
from ref18core import analyse

part, nparts = int(sys.argv[1]), int(sys.argv[2])
cols = [(a, b, c) for a in range(7) for b in range(7) for c in range(7)]
found = set()


def rec(start, left, rem, acc):
    if left == 0:
        if rem == (0, 0, 0):
            best = min(tuple(sorted(tuple(col[p] for p in perm) for col in acc)) for perm in itertools.permutations(range(3)))
            found.add(best)
        return
    for i in range(start, len(cols)):
        c = cols[i]
        if c[0] <= rem[0] and c[1] <= rem[1] and c[2] <= rem[2]:
            rec(i, left - 1, (rem[0] - c[0], rem[1] - c[1], rem[2] - c[2]), acc + [c])


rec(0, 5, (6, 6, 6), [])
mats = sorted(found)
print('matrices up to symmetry:', len(mats), flush=True)
HEAVY = {(4, 4, 4, 4, 2): 8, (6, 4, 4, 2, 2): 32, (6, 6, 2, 2, 2): 66, (8, 4, 2, 2, 2): 66, (10, 2, 2, 2, 2): 66}
stat = defaultdict(lambda: dict(cnt=0, Sp=0, Np=0, sum=0, out=0, nvec=set(), N5=0))
rng_stat = defaultdict(lambda: dict(cnt=0, Sp=0, Np=0, sum=0))
t0 = time.time()
done = 0
for idx, M in enumerate(mats):
    if idx % nparts != part:
        continue
    B = []
    for t, col in enumerate(M):
        for c in range(3):
            # element congruent to c modulo 3 and to t modulo 5
            x = next(x for x in range(15) if x % 3 == c and x % 5 == t)
            B += [x] * col[c]
    r = analyse(B, 15)
    done += 1
    assert r['split'] == (6, 6, 6) and r['j0'] == 1
    assert r['cover'] and r['E'] == 7184 and r['E_in_II'], (B, r)
    n1, n2, n3 = r['nc']
    assert all(x in (0, 4, 6, 8) for x in r['nc']), (B, r)
    assert 2 * r['Sp'] <= n1 * n2 + n1 * n3 + n2 * n3, (B, r)             # E666 (1)
    assert r['Sp'] + r['Np'] <= 552, (B, r)                              # E666 (7)
    assert r['out'] <= 8984 and r['bad'] <= 57604, (B, r)                # Theorem M
    assert r['III_out'] <= 1248
    s = tuple(sorted((sum(col) for col in M), reverse=True))
    if s in HEAVY:
        assert r['Sp'] <= HEAVY[s], (B, r)                               # E666 (2) to (6)
    assert (r['N5_out'] > 256) == (s in HEAVY), (B, r)                   # C18 (5), on Z_15
    st = stat[s]
    st['cnt'] += 1
    st['Sp'] = max(st['Sp'], r['Sp']); st['Np'] = max(st['Np'], r['Np']); st['sum'] = max(st['sum'], r['Sp'] + r['Np'])
    st['out'] = max(st['out'], r['out']); st['N5'] = max(st['N5'], r['N5_out'])
    st['nvec'].add((tuple(sorted(r['nc'], reverse=True)), r['Sp']))
    key = 'N5>256' if r['N5_out'] > 256 else ('168<N5<=256' if r['N5_out'] > 168 else 'N5<=168')
    rs = rng_stat[key]
    rs['cnt'] += 1
    rs['Sp'] = max(rs['Sp'], r['Sp']); rs['Np'] = max(rs['Np'], r['Np']); rs['sum'] = max(rs['sum'], r['Sp'] + r['Np'])
print('multisets counted in this part:', done, 'seconds', round(time.time() - t0), flush=True)
print('by the range of |N_5 \\ F_0|: count, largest |S\'|, largest |N\'|, largest |S\'|+|N\'|')
for k in sorted(rng_stat):
    print(' ', k, rng_stat[k])
print('by the sizes modulo 5 (only those with S\' or N\' nonempty): count, largest |S\'|, |N\'|, sum, outside F0, |N_5 \\ F_0|; (n-vector, |S\'|) met')
for s in sorted(stat, reverse=True):
    st = stat[s]
    if st['Sp'] or st['Np']:
        nv = sorted(x for x in st['nvec'] if x[0] != (0, 0, 0) or x[1])
        print(' ', s, st['cnt'], st['Sp'], st['Np'], st['sum'], st['out'], st['N5'], nv)
print('no assertion failed')
