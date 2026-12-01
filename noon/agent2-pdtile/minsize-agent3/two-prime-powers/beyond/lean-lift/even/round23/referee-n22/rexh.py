# Referee: on Z_77, with the residues modulo 7 held at (10,2^6) or (8,4,2^5), ALL structures modulo 11 (up to the symmetries)
# in which the full group of 11 (= B, eleven classes) has k >= 7 single elements inside the big class of 7:
# the exact number of signings outside sum 0 that are bad at 11 or 77 and not at 7 ("beside 7").
# usage: rexh.py 10|8
import sys, time
from itertools import combinations_with_replacement as cwr, permutations
import numpy as np
import rcount as rc

which = sys.argv[1]
if which == '10':
    big = list(range(10)); mid = []; pairs = [(10 + 2 * j, 11 + 2 * j) for j in range(6)]
else:
    big = list(range(8)); mid = list(range(8, 12)); pairs = [(12 + 2 * j, 13 + 2 * j) for j in range(5)]
r7 = [0] * 22
for t in mid: r7[t] = 1
for j, (a, b) in enumerate(pairs):
    r7[a] = r7[b] = j + (2 if mid else 1)
n = 77
u7 = 11 * pow(11, -1, 7); u11 = 7 * pow(7, -1, 11)
t0 = time.time(); total = 0; hist = {}; best = (-1, None)
rc.all_bad(list(range(22)), n, ds=[1])
F0 = rc._f0mask[22]
A7 = None
for k in range(7, len(big) + 1):
    c = 11 - k
    labels = list(range(k, 11))
    rest = big[k:]
    pair_opts = list(cwr(labels, 2))
    seen = set()
    perms = list(permutations(range(c)))
    for ka in cwr(labels, len(rest)):
        for ma in cwr(labels, len(mid)):
            for pa in cwr(pair_opts, len(pairs)):
                used = set(ka) | set(ma) | set(x for p in pa for x in p)
                if len(used) < c:
                    continue                       # fewer than eleven classes: 11 is not live
                key = None
                for pi in perms:
                    f = lambda x: pi[x - k]
                    cand = (tuple(sorted(f(x) for x in ka)), tuple(sorted(f(x) for x in ma)),
                            tuple(sorted(tuple(sorted((f(p[0]), f(p[1])))) for p in pa)))
                    if key is None or cand < key:
                        key = cand
                if key in seen:
                    continue
                seen.add(key)
                r11 = [0] * 22
                for t in big[:k]: r11[t] = t
                for t, x in zip(rest, ka): r11[t] = x
                for t, x in zip(mid, ma): r11[t] = x
                for (a, b), (x, y) in zip(pairs, pa): r11[a] = x; r11[b] = y
                B = [(r7[t] * u7 + r11[t] * u11) % n for t in range(22)]
                bad = rc.all_bad(B, n, ds=[7, 11, 77])
                b7 = bad[7][~F0[bad[7]]]
                if A7 is None:
                    A7 = 2 * len(b7)
                assert 2 * len(b7) == A7
                oth = np.union1d(bad[11], bad[77])
                oth = oth[~F0[oth]]
                beside = 2 * len(np.setdiff1d(oth, b7))
                Atot = 2 * len(np.union1d(oth, b7))
                assert Atot <= 514
                total += 1
                hist[beside] = hist.get(beside, 0) + 1
                if beside > best[0]:
                    best = (beside, sorted(B))
    print('  k =', k, 'single elements: structures so far', total, 'seconds', round(time.time() - t0), flush=True)
print('7 held at', '(10,2^6)' if which == '10' else '(8,4,2^5)', 'on Z_77: |A_7| =', A7, '; structures modulo 11 counted (up to symmetry):', total,
      '; signings outside sum 0 bad at 11 or 77 and not at 7, the values met:', dict(sorted(hist.items())), '; the largest at', best[1])
