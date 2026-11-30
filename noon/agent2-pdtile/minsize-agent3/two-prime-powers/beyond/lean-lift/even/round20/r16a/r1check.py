"""R16a, after the first referee's third look (its R1): the seven numbers 2*prod C(s_t, (s_t + 2)/2) of the seven heavy
lists, and that each signing with five equal sums +-2 lies in N_5(B) \\ F_0(B) as T20's final text defines N_5:
"the signings of A bad at some e > 1 prime to 3 all of whose levels are live for A and whose largest prime is q"
(live as in Q3: some group at that level is full).  Formula first; then every one of the 1048576 signings of
multisets B that are one full group with these sizes at level i of 5 (Z_5: i = 1; Z_25 and Z_125: i = 2), with the
whole vector at 5^i by two libraries (T18's lib18 and the brief's recount16.reduced); no screen by a random functional."""
import sys, math, hashlib, re, time
import numpy as np
from collections import Counter
import lib18
sys.path.insert(0, '/home/agent3/lean/lift-check/even/sixteen')
import recount16
t0 = time.time()
SEVEN = [(4, 4, 4, 4, 4), (6, 4, 4, 4, 2), (6, 6, 4, 2, 2), (8, 4, 4, 2, 2), (8, 6, 2, 2, 2), (10, 4, 2, 2, 2), (12, 2, 2, 2, 2)]
NEW = [2048, 1920, 1800, 1792, 1680, 1680, 1584]          # the numbers of the referee's New
T20PAR = [2050, 1920, 1800, 1792, 1680, 1680, 1584]       # the parenthesis of T20's Lemma C20 (5)

# (A) the formula
for s, w in zip(SEVEN, NEW):
    assert sum(s) == 20 and all(x % 2 == 0 and x >= 2 for x in s)
    v = 2 * math.prod(math.comb(x, (x + 2) // 2) for x in s)
    assert v == w and v > 1024, (s, v, w)
    print('formula: %s: 2*prod C(s_t, (s_t + 2)/2) = %d, more than 1024' % (s, v))
# with sums +-4: only (4,4,4,4,4) (a class of two has no sum 4), 2 signings; sums +-6 and more: none
for s, w, p in zip(SEVEN, NEW, T20PAR):
    allv = sum(math.prod(math.comb(x, (x + v) // 2) if abs(v) <= x else 0 for x in s) for v in range(-12, 13, 2) if v != 0)
    assert allv == p and p - w == (2 if s == (4, 4, 4, 4, 4) else 0), (s, allv, p)

# (B) the words of the two texts
T20 = '/home/agent3/lean/lift-check/even/round20/t20/result.final.md'
raw = open(T20, 'rb').read()
assert hashlib.sha256(raw).hexdigest() == '4f80d7191d8aa93b6986b28d2ebda057940a27ef72986abc8a9f7439992c0956'
t20 = raw.decode('utf-8').replace('**', '')
DEFN = 'N_q(A) (q ≥ 5 prime) = the signings of A bad at some e > 1 prime to 3 all of whose levels are live for A and whose largest prime is q'
PAR = 'at most 2050, 1920, 1800, 1792, 1680, 1680, 1584 signings of that level'
assert t20.count(DEFN) == 1 and t20.count(PAR) == 1
print('stands once in T20 final: "%s"' % DEFN)
print('stands once in T20 final (parenthesis of Lemma C20 (5)): "%s"' % PAR)
q3 = re.sub(r'\s+', ' ', open('/home/agent3/lean/lift-check/even/quarter/three/result.md', encoding='utf-8').read())
LIVE = 'A group is *full* if its p subclasses are all occupied; level i is *live* if some group at level i is full.'
assert q3.count(LIVE) == 1
print('stands once in Q3 (line breaks aside): "%s"' % LIVE)

# (C) every signing
def live(B, p, k):
    """Q3's definition: some group at level k (a class modulo p^(k-1)) has its p subclasses modulo p^k all occupied"""
    groups = {}
    for b in B: groups.setdefault(b % p ** (k - 1), set()).add(b % p ** k)
    return any(len(g) == p for g in groups.values())
m = 20
idx = np.arange(1 << m, dtype=np.int64)
A = np.empty((1 << m, m), dtype=np.int8)
for j in range(m): A[:, j] = 1 - 2 * ((idx >> j) & 1)
tot = A.sum(axis=1, dtype=np.int64)
assert len(A) == 1048576 and int((tot == 0).sum()) == 184756
def whole(B, d, R):
    out = np.zeros(len(A), dtype=bool); CH = 65536
    for a in range(0, len(A), CH):
        out[a:a + CH] = ~np.any(A[a:a + CH].astype(np.int64) @ R != 0, axis=1)
    return out
rng = np.random.default_rng(20261130)
for s, w, p in zip(SEVEN, NEW, T20PAR):
    for name, n, i in (('Z_5', 5, 1), ('Z_25', 25, 2), ('Z_125', 125, 2)):
        if n == 5: B = [t for t in range(5) for _ in range(s[t])]
        elif n == 25: B = [3 + 5 * t for t in range(5) for _ in range(s[t])]
        else: B = [3 + 5 * t + 25 * int(rng.integers(0, 5)) for t in range(5) for _ in range(s[t])]
        d = 5 ** i
        assert len(B) == m and len({b % 5 ** (i - 1) for b in B}) == 1
        assert tuple(sorted(Counter(b % d for b in B).values(), reverse=True)) == s
        levels = [k for k in range(1, 4) if 5 ** k <= n]
        lv = [k for k in levels if live(B, 5, k)]
        assert i in lv and all(k >= i for k in lv)          # level i is live; none below it
        pos = {}
        for j, b in enumerate(B): pos.setdefault(b % d, []).append(j)
        sums = np.stack([A[:, pj].sum(axis=1, dtype=np.int64) for pj in pos.values()], axis=1)
        sel = np.all(sums == 2, axis=1) | np.all(sums == -2, axis=1)
        cnt = int(sel.sum())
        assert cnt == w, (s, name, cnt, w)
        assert set(np.unique(tot[sel]).tolist()) == {10, -10}                  # outside F_0
        bad1 = whole(B, d, lib18.elem_vecs(B, d))
        bad2 = whole(B, d, recount16.reduced(d)[np.array(B) % d].astype(np.int64))
        assert np.array_equal(bad1, bad2)
        assert bool(bad1[sel].all())                                           # bad at 5^i, e = 5^i > 1 prime to 3, largest prime 5, its level i live
        assert d > 1 and d % 3 != 0
        lvl = int((bad1 & (tot != 0)).sum())
        assert lvl == p, (s, name, lvl, p)                                     # T20's parenthesis: the signings of that level outside F_0
        n5 = np.zeros(len(A), dtype=bool)
        for k in lv:
            n5 |= bad1 if k == i else whole(B, 5 ** k, lib18.elem_vecs(B, 5 ** k))
        n5 &= (tot != 0)
        assert bool(n5[sel].all()) and int(n5.sum()) >= lvl > 1024
        if lv == [i]: assert int(n5.sum()) == p
        print('%s on %s, one full group at level %d of 5 (live levels of 5: %s): five equal sums +-2: %d signings, each of sum +-10 and bad at %d (two libraries), so each in N_5(B) \\ F_0(B); outside F_0 and bad at %d: %d; |N_5(B) \\ F_0(B)| = %d > 1024'
              % (s, name, i, lv, cnt, d, d, lvl, int(n5.sum())))
print('the seven numbers: %s' % ', '.join(str(x) for x in NEW))
print('all assertions passed; %.0f seconds' % (time.time() - t0))
