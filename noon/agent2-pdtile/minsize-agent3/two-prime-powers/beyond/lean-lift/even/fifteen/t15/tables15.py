"""Tables by structure for fifteen and fourteen elements (role T15).  Numbers of signings."""
from math import comb
from functools import lru_cache
from lib15 import partitions
def allparts(total):
    out = []
    for k in range(1, total + 1): out += list(partitions(total, k))
    return out
# ---------- pure powers of 5: one level, several full groups, R elements in groups that are not full
def groups5(maxsize):
    gs = []
    for tot in range(5, maxsize + 1):
        for s in partitions(tot, 5):
            if len({r % 2 for r in s}) == 1: gs.append(s)
    return gs
def pure5(m, need_nonzero_sum):
    """dict structure -> bound; structure = (tuple of full groups, R)"""
    gs = groups5(m); out = {}
    def rec(start, chosen, left):
        if chosen:
            R = left
            if R % 2 == 0:
                # sum over the common sums s_G
                def sums(k, tot):
                    if k == len(chosen):
                        return 1 if (tot != 0 or not need_nonzero_sum) else 0
                    g = chosen[k]; acc = 0
                    for s in range(-min(g), min(g) + 1):
                        if (s - g[0]) % 2: continue
                        w = 1
                        for r in g: w *= comb(r, (r + s) // 2)
                        acc += w * sums(k + 1, tot + s)
                    return acc
                out[(tuple(chosen), R)] = sums(0, 0) * comb(R, R // 2)
            else: out[(tuple(chosen), R)] = 0
        for t in range(start, len(gs)):
            if sum(gs[t]) <= left: rec(t, chosen + [gs[t]], left - sum(gs[t]))
    rec(0, [], m)
    return out
# ---------- a level of q >= 7 with a root x of order prime to 3 made of smaller primes
def level(q, m, n, om, nosingle):
    """n[r]: patterns of a subclass of r >= 2 elements of a full group with a single element, given the sign v;
    om[u]: patterns of an occupied subclass of u elements in a group that is not full"""
    @lru_cache(maxsize=None)
    def Omega(R):
        if R == 0: return 1
        best = 0
        for p in allparts(R):
            w = 1
            for u in p: w *= om.get(u, 0)
            best = max(best, w)
        return best
    def full(s):
        if 1 not in s: return nosingle.get(s, None)
        w = 2
        for r in s:
            if r >= 2: w *= n[r]
        return w
    @lru_cache(maxsize=None)
    def W(R):
        best = Omega(R)
        for tot in range(q, R + 1):
            for s in partitions(tot, q):
                f = full(s)
                if f is None: raise SystemExit(('no bound for', s))
                best = max(best, f * W(R - tot))
        return best
    out = {}
    for tot in range(q, m + 1):
        for s in partitions(tot, q):
            f = full(s)
            if f is None: raise SystemExit(('no bound for', s))
            out[(s, m - tot)] = f * W(m - tot)
    return out
def top(d, k=8): return sorted(d.items(), key=lambda kv: -kv[1])[:k]
N5POW = {2: 0, 3: 3, 4: 1, 5: 10, 6: 3, 7: 35, 8: 10, 9: 127}      # at powers of 5 (level of 7)
OM5POW = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 6, 8: 70}
NANY = {2: 0, 3: 3, 4: 1, 5: 10}                                      # at any divisor prime to 3 (levels of 11, 13)
OMANY = {1: 0, 2: 2, 3: 0, 4: 6}
T5_15 = pure5(15, True); T5_14 = pure5(14, True); T5_9 = pure5(9, True); T5_7 = pure5(7, True)
T7_15 = level(7, 15, N5POW, OM5POW, {(3, 2, 2, 2, 2, 2, 2): 2, (2,) * 7: 2})
T7_14 = level(7, 14, N5POW, OM5POW, {(2,) * 7: 2})
T11_15 = level(11, 15, NANY, OMANY, {}); T11_14 = level(11, 14, NANY, OMANY, {})
T13_15 = level(13, 15, NANY, OMANY, {}); T13_14 = level(13, 14, NANY, OMANY, {})
# ---------- the rows by 3-split
BAD = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96, 10: 292, 11: 344, 12: 1078, 13: 1260}
NUP = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8}                          # N' of an even number of elements
NU = {1: 0, 3: 0, 5: 2, 7: 8, 9: 26, 11: 92, 13: 330}
for r, v in NUP.items(): NU[r] = comb(r, r // 2) + v
N15 = max(T5_15.values()) + max(T7_15.values()) + max(T11_15.values()) + max(T13_15.values())
def row(split):
    """(N, II, III, total) for a 3-split other than (13,1,1); II and III are bounds"""
    s = [c for c in split if c > 0]
    if len(s) == 1: return (N15, 0, 0)
    if len(s) == 2:
        a, b = s
        if b == 1: return (N15, 0, 0)
        return (N15, NU[a] * NU[b], BAD[a] * BAD[b])
    a, b, c = s
    if c == 1: return (N15, 2 * (NU[a + 1] // 2) * (NU[b + 1] // 2), 0)
    III = BAD[a] * BAD[b] * BAD[c]
    if a % 2 and b % 2 and c % 2:
        M = 0
        for t in range(-c, c + 1, 2): M += comb(a, (a + t) // 2) * comb(b, (b + t) // 2) * comb(c, (c + t) // 2)
        II = M + NUP[a + b] * 2 ** c + NUP[a + c] * 2 ** b + NUP[b + c] * 2 ** a
    else:
        odd = [x for x in s if x % 2][0]; ev = [x for x in s if x % 2 == 0]
        II = min(NU[ev[0] + odd] * 2 ** ev[1], NU[ev[1] + odd] * 2 ** ev[0])
    return (N15, II, III)
SPLITS = [(15,)] + [(a, 15 - a) for a in range(14, 7, -1)] + [(a, b, 15 - a - b) for a in range(13, 4, -1) for b in range(a, 0, -1) if 0 < 15 - a - b <= b]
ROW = {s: sum(row(s)) for s in SPLITS if s != (13, 1, 1)}
ROW[(13, 1, 1)] = 4654
if __name__ == '__main__':
    print('fifteen, pure powers of 5:', top(T5_15)); print('fourteen, pure powers of 5, sum not 0:', top(T5_14))
    print('nine, pure powers of 5:', top(T5_9, 5)); print('seven, pure powers of 5:', top(T5_7, 4))
    print('fifteen, level of 7:', top(T7_15, 10)); print('fourteen, level of 7:', top(T7_14, 10))
    print('fifteen, level of 11:', top(T11_15, 5)); print('fourteen, level of 11:', top(T11_14, 4))
    print('fifteen, level of 13:', top(T13_15, 4)); print('fourteen, level of 13:', top(T13_14, 3))
    print('N15 =', N15, ' number of 3-splits:', len(SPLITS))
    print('| 3-split | N | II | III | total |'); print('|---|---|---|---|---|')
    for s in SPLITS:
        if s == (13, 1, 1): print('| (13,1,1) | main case | | | 4654 |'); continue
        N, II, III = row(s); print('|', str(s).replace(' ', ''), '|', N, '|', II, '|', III, '|', N + II + III, '|')
    print('largest row other than (13,1,1):', max(v for s, v in ROW.items() if s != (13, 1, 1)))
    print('main case: heavy at 5:', 3432, '+', 924, '+ (252 + 20) +', 20, '+', 6, '=', 3432 + 924 + 272 + 20 + 6)
    second5 = sorted(set(T5_15.values()))[-2]
    print('main case, not heavy at 5: 3432 +', second5, '+ 32 + 254 + 20 + 20 + 2 + 6 =', 3432 + second5 + 32 + 254 + 20 + 20 + 2 + 6)
