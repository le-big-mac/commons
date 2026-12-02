# Referee's test of Statement U (ii) of R888 on LARGE multisets of sixteen elements: "at most 8 signings of N' are not in N_5",
# with second levels of 5 inside the classes and 7, 11, 13 beside them; walks that keep the multiset large and try to raise |N' \ N_5|.
# usage: ck_n16L.py SECONDS SEED
import sys, time
import numpy as np
import refcyc as rc

T_END = time.time() + float(sys.argv[1]); SEED = int(sys.argv[2])
rng = np.random.default_rng(SEED)
t0 = time.time()
LARGE = {(4, 4, 4, 2, 2): 128, (6, 4, 2, 2, 2): 120, (8, 2, 2, 2, 2): 112}
SUM0 = (rc.SUM8[:, None] + rc.SUM8[None, :]) == 0

def large_of(r, a):
    for i in range(1, a + 1):
        if len(set(int(x) % 5 ** (i - 1) for x in r)) > 1:
            return None
        cl = {}
        for x in r:
            cl[int(x) % 5 ** i] = cl.get(int(x) % 5 ** i, 0) + 1
        if len(cl) == 5:
            L = tuple(sorted(cl.values(), reverse=True))
            return (L, i) if L in LARGE else None
        if len(cl) > 1:
            return None
    return None

stats = {}
def count(R, primes):
    # returns (|N'|, |N' \ N_5|, list) for a large multiset, None if it is not large; every clause of (ii) asserted
    j5 = [p for p, a in primes].index(5)
    lg = large_of(R[:, j5], primes[j5][1])
    if lg is None:
        return None
    L, i = lg
    bad_any = np.zeros((256, 256), dtype=bool); b5 = None
    for ks in rc.divisors(primes):
        b = rc.bad16(R, primes, ks)
        bad_any |= b
        if ks[j5] == i and all(k == 0 for t, k in enumerate(ks) if t != j5):
            b5 = b
    Np = bad_any & ~SUM0
    N5 = b5 & ~SUM0
    cls = sorted(set(int(x) % 5 ** i for x in R[:, j5]))
    ind = np.array([[1 if int(R[e, j5]) % 5 ** i == c else 0 for c in cls] for e in range(16)], dtype=np.int64)
    cs = (rc.S8 @ ind[:8])[:, None, :] + (rc.S8 @ ind[8:])[None, :, :]
    eq = (cs == cs[:, :, :1]).all(axis=2) & (np.abs(cs[:, :, 0]) == 2)
    eq0 = (cs == cs[:, :, :1]).all(axis=2) & (cs[:, :, 0] != 0)
    n = int(Np.sum()); n5 = int(N5.sum())
    assert (N5 == eq).all() and (eq == eq0).all(), ('N_5 is not "five equal sums +-2"', R.tolist(), primes)
    assert n5 == LARGE[L] and not (N5 & ~Np).any()
    assert n - n5 <= 8, ('MORE THAN 8 OTHERS', n, n5, R.tolist(), primes)
    assert n <= 136
    # at most half with a given part on the first eight, on the last eight
    assert int(Np.sum(axis=1).max()) * 2 <= n and int(Np.sum(axis=0).max()) * 2 <= n
    key = (L, n - n5)
    stats[key] = stats.get(key, 0) + 1
    return n, n - n5, L

P = [(5, 2), (7, 1), (11, 1), (13, 1)]
seven = [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6]
seeds = []
def add(name, r5, r7, r11=None, r13=None):
    R = np.array([[a, b, c, d] for a, b, c, d in zip(r5, r7, r11 or [0] * 16, r13 or [0] * 16)], dtype=np.int64)
    res = count(R, P)
    print(f'   {name}: |N\'| = {res[0]}, outside N_5: {res[1]}')
    seeds.append((res[1], R))
print('built large multisets on Z_25025 (by residues):')
l1 = {'(4,4,4,2,2)': [0]*4 + [1]*4 + [2]*4 + [3]*2 + [4]*2, '(6,4,2,2,2)': [0]*6 + [1]*4 + [2]*2 + [3]*2 + [4]*2, '(8,2,2,2,2)': [0]*8 + [1]*2 + [2]*2 + [3]*2 + [4]*2}
for name, r5 in l1.items():
    add(name + ' with (4,2^6) at 7 laid along', r5, seven)
    perm = [int(x) for x in rng.permutation(16)]
    add(name + ' with (4,2^6) at 7 laid at random', r5, [seven[perm[e]] for e in range(16)])
    add(name + ' with (10,1^6) at 7 and (6,1^10) at 11', r5, [0]*10 + [1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] + [0]*6)
    add(name + ' with (4,1^12) at 13', r5, [0]*16, None, [0]*4 + list(range(1, 13)))
# second levels of 5 inside the classes
add('(8,2,2,2,2), the class of eight (4,1,1,1,1) modulo 25, (4,2^6) at 7', [0, 0, 0, 0, 5, 10, 15, 20] + [1]*2 + [2]*2 + [3]*2 + [4]*2, seven)
add('(8,2,2,2,2), the class of eight (2,2,2,1,1) modulo 25, (4,2^6) at 7', [0, 0, 5, 5, 10, 10, 15, 20] + [1]*2 + [2]*2 + [3]*2 + [4]*2, seven)
add('(6,4,2,2,2), the class of six (2,1,1,1,1) modulo 25, (4,2^6) at 7', [0, 0, 5, 10, 15, 20] + [1]*4 + [2]*2 + [3]*2 + [4]*2, seven)
add('(4,4,4,2,2) at level 2 of 5 (all in one class modulo 5), (4,2^6) at 7', [0]*4 + [5]*4 + [10]*4 + [15]*2 + [20]*2, seven)
sys.stdout.flush()
walks = 0; moves = 0; kept = 0
wi = 0
while time.time() < T_END:
    cur, R0 = seeds[wi % len(seeds)]; wi += 1
    R = R0.copy()
    t_walk = time.time() + 20
    while time.time() < min(t_walk, T_END):
        Rn = R.copy()
        for _ in range(1 if rng.random() < 0.7 else 2):
            e = int(rng.integers(0, 16)); j = int(rng.integers(0, 4))
            p, a = P[j]
            u = rng.random()
            if j == 0:
                # keep the first digit of 5 with probability 0.6 (so the multiset stays large more often)
                if u < 0.6:
                    Rn[e, j] = Rn[e, j] % 5 + 5 * int(rng.integers(0, 5))
                else:
                    f = int(rng.integers(0, 16))
                    Rn[e, j], Rn[f, j] = Rn[f, j], Rn[e, j]
            elif u < 0.4:
                Rn[e, j] = int(rng.integers(0, p ** a))
            else:
                Rn[e, j] = Rn[int(rng.integers(0, 16)), j]
        res = count(Rn, P)
        moves += 1
        if res is not None:
            kept += 1
            if res[1] >= cur:
                R = Rn; cur = res[1]
    walks += 1
print(f'walks: {walks}; {moves} moves tried, {kept} of them large and counted exactly   [{time.time()-t0:.0f} s]')
print('large multisets counted, by (list, |N\' \\ N_5|): how many:', sorted(stats.items()))
print('asserted on every one: N_5 (bad at 5^i, sum not 0) is exactly "five equal class sums +-2"; 128, 120, 112; N_5 inside N\'; at most 8 others; |N\'| <= 136; at most half with a given part on eight elements')
