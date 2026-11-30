# Referee's recomputation of the tables behind Lemma C16 (sixteen elements), written from the text's definitions of the two tools.
from math import comb
from itertools import combinations_with_replacement, product

def parts(n, k, lo=1, hi=None):
    """partitions of n into exactly k parts, each >= lo, non-increasing"""
    hi = n if hi is None else hi
    if k == 0:
        if n == 0:
            yield ()
        return
    for a in range(min(hi, n - lo * (k - 1)), lo - 1, -1):
        if a * k < n:
            break
        for rest in parts(n - a, k - 1, lo, a):
            yield (a,) + rest

M = 16
print('== (a) first tool: pure powers of 5, sixteen elements, signings with sum not 0 ==')
full = []
for g in range(5, M + 1):
    for p in parts(g, 5):
        if len({x % 2 for x in p}) == 1:
            full.append(p)
def Z(R):
    return comb(R, R // 2) if R % 2 == 0 else 0
rows = []
for k in (1, 2, 3):
    for gs in combinations_with_replacement(full, k):
        tot = sum(sum(g) for g in gs)
        if tot > M:
            continue
        R = M - tot
        choices = []
        for g in gs:
            mn = min(g); par = g[0] % 2
            choices.append([s for s in range(-mn, mn + 1) if (s - par) % 2 == 0])
        cnt_all = 0; cnt_nz = 0
        for ss in product(*choices):
            w = 1
            for g, s in zip(gs, ss):
                for r in g:
                    w *= comb(r, (r + s) // 2)
            cnt_all += w
            if sum(ss) != 0:
                cnt_nz += w
        rows.append((cnt_nz * Z(R), cnt_all * Z(R), gs, R))
rows.sort(key=lambda t: (-t[0], t[2]))
for r in rows:
    if r[0]:
        print('  sum not 0:', r[0], ' all:', r[1], ' groups', r[2], ' R', r[3])
print('  structures with a nonzero bound:', sum(1 for r in rows if r[0]), 'of', len(rows))

def second_tool(q, n, om, label):
    print('== second tool: level of', q, ',', label, '==')
    nn = dict(n); nn[1] = 1
    def gval(p):
        w = 2
        for r in p:
            if r not in nn:
                return None
            w *= nn[r]
        return w
    groups = {}   # total size -> list of (value, sizes) for full groups WITH a single element
    for g in range(q, M + 1):
        for p in parts(g, q):
            if 1 in p:
                groups.setdefault(g, []).append((gval(p), p))
    W = {0: 1}
    for R in range(1, M + 1):
        best = 0
        for u in range(1, R + 1):
            best = max(best, om.get(u, 0) * W[R - u])
        for g in range(q, R + 1):
            for v, p in groups.get(g, []):
                best = max(best, v * W[R - g])
        W[R] = best
    print('  W(R), R = 0..9:', [W[R] for R in range(10)])
    rows = []
    for g in range(q, M + 1):
        for v, p in groups[g]:
            rows.append((v * W[M - g], p, M - g))
    rows.sort(key=lambda t: (-t[0], t[1]))
    for r in rows:
        if r[0]:
            print('  ', r[0], ' sizes', r[1], ' R', r[2])
    print('  structures with a single element:', len(rows), ' with a nonzero bound:', sum(1 for r in rows if r[0]))
    nos = [(p, M - g) for g in range(q, M + 1) for p in parts(g, q) if 1 not in p]
    print('  full groups without a single element (sizes, R):', nos)

n5 = {2: 0, 3: 3, 4: 1, 5: 10, 6: 3, 7: 35, 8: 10, 9: 127, 10: 35, 11: 466}
om5 = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 6, 8: 70, 9: 20, 10: 254}
second_tool(7, n5, om5, 'numbers at powers of 5')
nany = {2: 0, 3: 3, 4: 1, 5: 10, 6: 4, 7: 35}
omany = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20}
second_tool(11, nany, omany, 'numbers at any e"')
second_tool(13, nany, omany, 'numbers at any e"')
