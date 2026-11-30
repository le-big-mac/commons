"""T18: tests of Lemma A13 (thirteen elements at powers of 5) and Lemma 15s (fifteen elements, by the sum of the signs).
Exact (lib18.bad_at).  usage: test_small.py SEED N13 N15"""
import sys, random
import numpy as np
import lib18, tables18
from collections import Counter
seed, N13, N15 = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); rng = random.Random(seed)
# ---- Lemma A13: |P5| <= 252, at most one level of 5 has a signing; for one level the first tool's number
A = lib18.signs(13)
def structure5(B, i):
    groups = {}
    for b in B: groups.setdefault(b % 5 ** (i - 1), []).append(b % 5 ** i)
    full = []; R = 0
    for g in groups.values():
        c = Counter(g)
        if len(c) == 5: full.append(tuple(sorted(c.values(), reverse=True)))
        else: R += len(g)
    return tuple(sorted(full)), R
PATS = [(9, 1, 1, 1, 1), (7, 3, 1, 1, 1), (5, 5, 1, 1, 1), (5, 3, 3, 1, 1), (3, 3, 3, 3, 1), (7, 1, 1, 1, 1, 2), (1, 1, 1, 1, 1, 8), (3, 3, 3, 2, 2), (5, 1, 1, 1, 1, 4), (3, 3, 3, 1, 1, 2)]
mx = 0; met = Counter(); twolev = 0
for it in range(N13):
    n = rng.choice([5, 25, 125, 625])
    if rng.random() < 0.7:
        pat = rng.choice(PATS); B = []
        for k, size in enumerate(pat):
            c = k % 5 if k < 5 else rng.randrange(5); base = c + 5 * rng.randrange(max(1, n // 5))
            for _ in range(size): B.append((c + 5 * rng.randrange(max(1, n // 5))) % n if rng.random() < 0.4 else base % n)
        if rng.random() < 0.5 and n > 5: B = [(5 * b + rng.randrange(1)) % n for b in B] if rng.random() < 0.3 else B
    else: B = [rng.randrange(n) for _ in range(13)]
    lev = {}; P5 = np.zeros(len(A), dtype=bool); i = 1
    while 5 ** i <= n:
        b = lib18.bad_at(B, 5 ** i, A); lev[i] = 2 * int(b.sum()); P5 |= b; i += 1
    tot = 2 * int(P5.sum()); assert tot <= 252, (B, n, tot)
    counting = [i for i, c in lev.items() if c]
    assert len(counting) <= 1, (B, n, lev)
    if counting:
        st = structure5(B, counting[0]); tool = tables18.T5_13.get(st)
        assert tool is not None and lev[counting[0]] <= tool, (B, n, st, lev)
        if lev[counting[0]] == tool: met[st] += 1
    mx = max(mx, tot)
print('Lemma A13: %d multisets of thirteen elements on Z_5, Z_25, Z_125, Z_625; asserted: |P5| <= 252, at most one level with a signing, the level\'s number at most the first tool\'s; largest |P5| met: %d' % (N13, mx))
print('   structures whose tool number was met exactly: ' + '; '.join('%s: %d' % kv for kv in sorted(met.items(), key=lambda kv: -tables18.T5_13[kv[0]])[:8]))
# ---- Lemma 15s: at most 4384 bad signings of fifteen elements with a sum other than +-3 (1236 for the 3-split (13,1,1))
A15 = lib18.signs(15); S15 = A15.sum(axis=1, dtype=np.int64)
def other_sum(B, n):
    bad = np.zeros(len(A15), dtype=bool)
    for d in lib18.divisors(n): bad |= lib18.bad_at(B, d, A15)
    return 2 * int((bad & (np.abs(S15) != 3)).sum()), 2 * int(bad.sum())
def split3(B, n):
    j = 1
    while n % 3 ** j == 0:
        c = Counter(b % 3 ** j for b in B)
        if len(c) > 1: return tuple(sorted(c.values(), reverse=True))
        j += 1
    return (15,)
T15B = ([12090, 6930, 8010, 12015, 9156, 8442, 9730, 1008, 8250, 4914, 8160, 9240, 10010, 14805, 12375], 15015)
o, b = other_sum(*T15B); print('Lemma 15s: the fifteen-element text\'s multiset on Z_15015 (3-split %s): %d bad signings, %d of them with a sum other than +-3' % (split3(*T15B), b, o))
assert b == 4654 and o <= 1236
mxo = Counter(); c15 = 0
for it in range(N15):
    n = rng.choice([105, 315, 45, 135, 1155, 3465])
    kind = rng.random()
    if kind < 0.4:      # 3-split (13,1,1) with structures at 5 and 7
        r3 = [0] * 13 + [1, 2]; r5 = [0] * 11 + [1, 2, 3, 4]; r7 = [0] * 9 + [1, 2, 3, 4, 5, 6]; r11 = list(range(11)) + [0] * 4
        for r in (r5, r7, r11): rng.shuffle(r)
        B = []
        for k in range(15):
            x = 0
            for p, r in ((5, r5), (7, r7), (11, r11)):
                if n % p == 0:
                    q = p; u = (n // q) * pow(n // q, -1, q) % n; x = (x + u * r[k]) % n
            q = 3; n3 = 1
            while n % (3 * n3) == 0: n3 *= 3
            u = (n // n3) * pow(n // n3, -1, n3) % n; x = (x + u * (r3[k] + 3 * rng.randrange(n3 // 3) * (rng.random() < 0.3))) % n
            B.append(x)
    elif kind < 0.7:    # other splits with a class of three or pairs
        base = [rng.randrange(n) for _ in range(5)]; B = [rng.choice(base) for _ in range(15)]
    else: B = [rng.randrange(n) for _ in range(15)]
    o, b = other_sum(B, n); s = split3(B, n); c15 += 1
    assert b <= 4654 and o <= 4384 and (s != (13, 1, 1) or o <= 1236), (B, n, s, o, b)
    mxo[s == (13, 1, 1)] = max(mxo[s == (13, 1, 1)], o)
print('   %d further multisets of fifteen elements; asserted: at most 4384 bad signings with a sum other than +-3, at most 1236 for the 3-split (13,1,1); largest met: %d with the 3-split (13,1,1), %d with another' % (c15, mxo[True], mxo[False]))
