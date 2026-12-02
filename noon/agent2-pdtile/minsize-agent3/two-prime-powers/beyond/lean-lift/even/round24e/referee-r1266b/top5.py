# Referee's test of an argument of its own (read by nobody): if B (twenty-four elements) is one full group (6,6,4,4,4) or
# (8,4,4,4,4) at a level of 5 and A is B without six of its elements, A not large, then the signings of A outside F_0 that are
# bad at a power of 5 number at most 72, and none under (8,4,4,4,4).  Exact counts by rblib.  usage: top5.py n SEED SECONDS
import sys, random, time
import numpy as np
from rblib import *
LIST5 = {(4,4,4,4,2), (6,4,4,2,2), (6,6,2,2,2), (8,4,2,2,2), (10,2,2,2,2)}
n = int(sys.argv[1]); seed = int(sys.argv[2]); secs = float(sys.argv[3])
pp = dict(factor(n)); assert list(pp) == [5]; a5 = pp[5]; assert a5 >= 2
rng = random.Random(seed)
NZ = (sums(9)[:, None] + sums(9)[None, :]) != 0
def sub(r):
    st = rng.random()
    if st < 0.25: return [0] * r
    if st < 0.6:
        full = {5: [1]*5, 6: [2,1,1,1,1], 8: [4,1,1,1,1], 7: [3,1,1,1,1], 4: [1,1,1,1], 3: [1,1,1]}
        if rng.random() < 0.5 and r >= 5:      # five of them one full group (1^5), the others together
            d = [0, 1, 2, 3, 4] + [rng.randrange(5)] * (r - 5)
        else:
            d = [q for q, sz in enumerate(full.get(r, [r])) for _ in range(sz)]
        rng.shuffle(d); return d
    if st < 0.8: return [t // 2 % 5 for t in range(r)]
    return [rng.randrange(5) for _ in range(r)]
t0 = time.time(); cnt = {(6,6,4,4,4): 0, (8,4,4,4,4): 0}; mx = {(6,6,4,4,4): 0, (8,4,4,4,4): 0}; nlarge = 0; hist = {}
while time.time() - t0 < secs:
    s = rng.choice([(6,6,4,4,4), (8,4,4,4,4)])
    lead = rng.randrange(5 ** (a5 - 2)) if a5 > 2 else 0     # B in one class modulo 5^(a5-2), one full group at level a5-1
    B = []; planted = rng.random() < 0.35; out = set()
    perm = list(range(5)); rng.shuffle(perm)
    fours = [t for t in range(5) if s[t] == 4]; rng.shuffle(fours)
    for cix, (c, sz) in enumerate(zip(perm, s)):
        d = sub(sz)
        if planted:
            # the case of the argument: classes of five (or seven) elements of A that are full groups one level up
            if sz == 6: d = [0, 1, 2, 3, 4, rng.randrange(5)]; out.add(len(B) + 5)
            elif sz == 8:
                if rng.random() < 0.5: d = [0, 0, 0, 1, 2, 3, 4, rng.randrange(5)]; out.add(len(B) + 7)
                else: d = [0, 1, 2, 3, 4] + [rng.randrange(5) for _ in range(3)]; out.update([len(B) + 5, len(B) + 6, len(B) + 7])
            elif sz == 4: d = rng.choice([[0, 0, 0, 0], [0, 0, 1, 1], [0, 0, 0, 0]])
        for t in range(sz): B.append(lead + 5 ** (a5 - 2) * (c + 5 * d[t]))
    if planted:
        # the rest of the six: a whole class of four, or two and two (pairs), or free
        starts = {}; pos = 0
        for cix, sz in enumerate(s): starts[cix] = pos; pos += sz
        need = 6 - len(out); st = rng.random()
        if need == 4 and st < 0.5: out.update(range(starts[fours[0]], starts[fours[0]] + 4))
        elif need == 4 and st < 0.8: out.update([starts[fours[0]], starts[fours[0]] + 1, starts[fours[1]], starts[fours[1]] + 1])
        else:
            rest = [t for t in range(24) if t not in out and s[max(c for c in starts if starts[c] <= t)] == 4]; rng.shuffle(rest); out.update(rest[:need])
        assert len(out) == 6
    elif rng.random() < 0.7:
        idx = list(range(24)); rng.shuffle(idx); out = set(idx[:6])
    else:
        st = rng.randrange(24); out = set((st + t) % 24 for t in range(6))
    A = [b for t, b in enumerate(B) if t not in out]
    # large?
    cl = {}
    for a in A: cl[a % 5 ** (a5 - 1)] = cl.get(a % 5 ** (a5 - 1), 0) + 1
    if len(cl) == 5 and tuple(sorted(cl.values(), reverse=True)) in LIST5: nlarge += 1; continue
    U = np.zeros((512, 512), dtype=bool)
    for k in range(1, a5 + 1): U |= bad_at(A, 5 ** k)
    v = int((U & NZ).sum())
    cnt[s] += 1; mx[s] = max(mx[s], v); hist[(s, v)] = hist.get((s, v), 0) + 1
    assert v <= 72, (A, v)
    if s == (8,4,4,4,4): assert v == 0, (A, v)
print("unions (B without six elements) that are not large, B one full group at a level of 5, on Z_%d, seed %d: under (6,6,4,4,4): %d, largest number outside F_0 bad at a power of 5: %d (<= 72 ASSERTED); under (8,4,4,4,4): %d, largest: %d (= 0 ASSERTED); large ones skipped: %d" % (n, seed, cnt[(6,6,4,4,4)], mx[(6,6,4,4,4)], cnt[(8,4,4,4,4)], mx[(8,4,4,4,4)], nlarge))
print("   values met (list, value: how often):", sorted(hist.items()))
