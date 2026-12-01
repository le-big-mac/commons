r"""R1264, test of Lemma B22 (2) on multisets A of sixteen elements on moduli prime to 3: N'(A) by exactn.py (every signing,
every divisor), and for EVERY set Z of four of the sixteen elements (1820 sets) the weight
W+(A) = sum over N'(A) of (w(tau) + 1), tau = minus the sum of the signs on Z, w = 20, 15, 6 for |tau| = 0, 2, 4.
ASSERTED for every A: |N'(A)| <= 136; the largest W+ over all Z is at most 2478; and, when 5 divides n exactly once and all
of A is one full group modulo 5 with the sizes (4,4,4,2,2), (6,4,2,2,2), (8,2,2,2,2): at most 2048 + 168, 2088 + 168,
1960 + 168 (the weight of the signings bad at 5 alone, outside F_0: at most 2048, 2088, 1960).
usage: t_w16.py SEED SECONDS"""
import sys, time, random, itertools
import numpy as np
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
ZS = np.array(list(itertools.combinations(range(16), 4)))            # 1820 x 4
WT = {0: 21, 2: 16, 4: 7}
def signs_of(idx):
    return 1 - 2 * ((idx[:, None] >> np.arange(16)[None, :]) & 1)     # bit i set = sign -1 on element i
def wmax(idx):
    if len(idx) == 0: return 0
    S = signs_of(idx)                                                 # k x 16
    sz = np.abs(S[:, ZS].sum(axis=2))                                 # k x 1820
    W = np.where(sz == 0, 21, np.where(sz == 2, 16, 7)).sum(axis=0)
    return int(W.max())
def crt(parts):
    r, q = 0, 1
    for x, m in parts:
        r = (r * m * pow(m, -1, q) + x * q * pow(q, -1, m)) % (q * m) if q > 1 else x % m
        q *= m
    return r
LISTS5 = [(4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2), (4, 4, 4, 4), (6, 4, 4, 2), (4, 4, 2, 2, 2, 2), (5, 5, 2, 2, 2), (7, 1, 1, 1, 1, 5), (6, 6, 2, 2), (10, 2, 2, 2)]
MODS = [(5,), (5, 7), (5, 7), (5, 7), (25,), (25, 7), (5, 11), (7,), (5, 7, 11), (5, 13)]
stats = {}; n_all = 0; best = 0
SPECIAL = {(4, 4, 4, 2, 2): 2048, (6, 4, 2, 2, 2): 2088, (8, 2, 2, 2, 2): 1960}
while time.time() - t0 < secs:
    mods = rng.choice(MODS); n = 1
    for m in mods: n *= m
    res = {}
    for m in mods:
        p = 5 if m % 5 == 0 else m
        if p == 5 and rng.random() < 0.85:
            lst = list(rng.choice(LISTS5))
            if sum(lst) != 16: lst = [4, 4, 4, 2, 2]
            cl = rng.sample(range(5), len(lst)) if len(lst) <= 5 else [0, 1, 2, 3, 4, 0]
            r5 = [c for c, s in zip(cl, lst) for _ in range(s)]
            if m == 25: r5 = [c + 5 * (rng.randrange(5) if rng.random() < 0.3 else 0) for c in r5]
            res[m] = r5
        elif rng.random() < 0.6:
            u = [rng.randrange(m) for _ in range(8)]; res[m] = [x for x in u for _ in (0, 1)]
        else: res[m] = [rng.randrange(m) for _ in range(16)]
        if rng.random() < 0.7:                                        # shuffle by pairs, so that the structures of the primes meet in many ways
            pr = list(range(8)); rng.shuffle(pr); res[m] = [res[m][2 * i + t] for i in pr for t in (0, 1)]
        else: rng.shuffle(res[m])
    A = [crt([(res[m][i], m) for m in mods]) for i in range(16)]
    tot, first, bad, sets = exactn.count(A, n, want_sets=True)
    F0 = np.zeros(1 << 16, dtype=bool); F0[sets[1]] = True
    idx = np.flatnonzero(bad & ~F0); k = len(idx)
    assert k <= 136, (A, n, k)
    assert wmax(idx) <= 2216, (A, n)      # after the reports: Lemma B22+ (the second referee's item 3)
    w = wmax(idx)
    assert w <= 2478, (A, n, w)
    key = 'other'
    if n % 5 == 0 and n % 25 != 0:
        c5 = tuple(sorted(np.bincount(np.array(A) % 5, minlength=5).tolist(), reverse=True))
        if c5 in SPECIAL:
            key = str(c5); b5 = np.zeros(1 << 16, dtype=bool); b5[sets.get(5, np.zeros(0, dtype=np.int64))] = True
            i5 = np.flatnonzero(b5 & ~F0); w5 = wmax(i5)
            assert len(i5) == {2048: 128, 2088: 120, 1960: 112}[SPECIAL[c5]] and w5 == SPECIAL[c5], (A, n, len(i5), w5)
            assert k - len(i5) <= 8 and w <= SPECIAL[c5] + 168, (A, n, k, len(i5), w)
    if (w, k) > stats.get(key, (-1, -1, 0, 0))[:2]: stats[key] = (w, k, n, sorted(A))
    stats.setdefault('n ' + key, 0); stats['n ' + key] += 1
    n_all += 1
print('multisets of sixteen elements checked (all assertions held): %d in %.0f s' % (n_all, time.time() - t0))
for key in sorted(k for k in stats if not k.startswith('n ')):
    v = stats[key]; print('  %-18s checked %6d  largest W+ over all Z: %4d (with |N\'(A)| = %3d) on Z_%d %s' % (key, stats['n ' + key], v[0], v[1], v[2], v[3]))
