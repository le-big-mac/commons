# Referee n24b: test of the sharper numbers for T+: a multiset of fourteen (sixteen) elements has at most 32 (128)
# signings outside sum 0 that are bad at some d = 5^k m with k >= 1 a LIVE level of 5 for it (m prime to 15).
# Random structured multisets on Z_1925, Z_3025 = 25*121, Z_2275 = 25*7*13; counts from the definition (cntb.py).
import random, sys
import numpy as np
import cntb, buildb
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 41)

def live_levels5(B, n):
    out = set()
    k = 1
    while n % 5 ** k == 0:
        groups = {}
        for b in B:
            groups.setdefault(b % 5 ** (k - 1), set()).add(b % 5 ** k)
        if any(len(s) == 5 for s in groups.values()):
            out.add(k)
        k += 1
    return out

def v5(d):
    k = 0
    while d % 5 == 0:
        d //= 5; k += 1
    return k

def lay(sizes, p, m, rng):
    sizes = list(sizes)
    assert sum(sizes) == m and len(sizes) <= p
    return buildb.classes(sizes, p, rng)

S5 = {14: [(4,4,2,2,2), (6,2,2,2,2), (10,1,1,1,1), (5,5,2,1,1), (8,3,1,1,1), (14,), (9,5), (6,4,2,1,1), (3,3,3,3,2)],
      16: [(4,4,4,2,2), (6,4,2,2,2), (8,2,2,2,2), (12,1,1,1,1), (6,6,2,1,1), (16,), (11,5), (4,4,4,4), (10,3,1,1,1)]}
S7 = {14: [(2,2,2,2,2,2,2), (8,1,1,1,1,1,1), (7,7), (14,), (4,2,2,2,2,1,1), (6,3,1,1,1,1,1)],
      16: [(4,2,2,2,2,2,2), (10,1,1,1,1,1,1), (9,7), (16,), (8,3,1,1,1,1,1)]}
S11 = {14: [(4,1,1,1,1,1,1,1,1,1,1), (14,), (7,7), (13,1)], 16: [(6,1,1,1,1,1,1,1,1,1,1), (16,), (8,8), (15,1)]}
for m, bound in ((14, 32), (16, 128)):
    best = 0; n_live = 0; ntr = 0; best_all = 0
    for trial in range(2500):
        r5 = lay(rng.choice(S5[m]), 5, m, rng)
        # second digit: split one class again, or all in one
        mode = rng.random()
        if mode < 0.5:
            r25 = [r + 5 * rng.randrange(5) if rng.random() < 0.3 else r for r in r5]
        else:
            # one class of five or more elements becomes a full group one level up
            cnt = {}
            for r in r5:
                cnt[r] = cnt.get(r, 0) + 1
            big = max(cnt, key=cnt.get)
            r25 = [r + 5 * rng.randrange(5) if r == big else r for r in r5]
        other = rng.choice(['7x11', '121', '7x13'])
        if other == '7x11':
            res = [r25, lay(rng.choice(S7[m]), 7, m, rng), lay(rng.choice(S11[m]), 11, m, rng)]; mods = [25, 7, 11]
        elif other == '121':
            res = [r25, [r + 11 * rng.randrange(2) for r in lay(rng.choice(S11[m]), 11, m, rng)]]; mods = [25, 121]
        else:
            res = [r25, lay(rng.choice(S7[m]), 7, m, rng), [rng.randrange(13) if rng.random() < 0.5 else 0 for _ in range(m)]]; mods = [25, 7, 13]
        B, n = buildb.combine(res, mods)
        live = live_levels5(B, n)
        sets, h = cntb.bad_sets(B, n, nonzero_only=True)
        allc = [c for d, (c, s) in sets.items()]
        tot = 2 * len(np.unique(np.concatenate(allc))) if allc else 0
        best_all = max(best_all, tot)
        ntr += 1
        if not live:
            continue
        n_live += 1
        L = [c for d, (c, s) in sets.items() if v5(d) in live]
        num = 2 * len(np.unique(np.concatenate(L))) if L else 0
        assert num <= bound, (m, B, n, num)
        best = max(best, num)
    print(m, 'elements:', ntr, 'multisets,', n_live, 'with a live level of 5; asserted: at most', bound, 'signings outside sum 0 are bad at a divisor whose level of 5 is live; largest met', best,
          '; largest |N′| met', best_all, ': no assertion failed')
