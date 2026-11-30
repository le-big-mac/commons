# Referee (main copy): the counts of T16's Remark N16'.  A signing of m elements is bad at 5^i exactly if every group
# at level i (a class modulo 5^(i-1), split into its classes modulo 5^i) has five equal sums ((F1), x = 1, both
# directions).  So the number of signings bad at 5^i depends only on the list of groups, each a list of at most five
# class sizes; the largest number over all such lists, for m = 7, 9, 11 (and the other m up to 11 for the rho's).
from math import comb
from functools import lru_cache

def parts(m, k, mx=None):
    """partitions of m into at most k positive parts, largest first"""
    if mx is None: mx = m
    if m == 0:
        yield (); return
    if k == 0: return
    for a in range(min(m, mx), 0, -1):
        for rest in parts(m - a, k - 1, a):
            yield (a,) + rest

def group_count(sizes):
    """signings of one group with class sizes `sizes` (at most five classes; missing classes have sum 0)"""
    full = len(sizes) == 5
    tot = 0
    for s in range(-max(sizes), max(sizes) + 1):
        if not full and s != 0: continue
        p = 1
        for r in sizes:
            if (r + s) % 2 or abs(s) > r: p = 0; break
            p *= comb(r, (r + s) // 2)
        tot += p
    return tot

@lru_cache(None)
def best(m, mx):
    """largest number of signings bad at 5^i for m elements split into groups of at most mx elements each (groups in
       non-increasing size), with the list of groups"""
    if m == 0: return (1, ())
    b = (0, ())
    for g in range(min(m, mx), 0, -1):
        gb = (0, None)
        for sizes in parts(g, 5):
            c = group_count(sizes)
            if c > gb[0]: gb = (c, sizes)
        if gb[0] == 0: continue
        rest = best(m - g, g)
        if gb[0] * rest[0] > b[0]: b = (gb[0] * rest[0], (gb[1],) + rest[1])
    return b

for m in range(1, 12):
    print("m =", m, ": largest number of signings bad at one power of 5:", best(m, m))
r = {m: best(m, m)[0] for m in range(0, 12)}
assert r[7] == 6 and r[9] == 20 and r[11] == 70, r
tau = {3: 3, 4: 1, 5: 10, 6: r[7] // 2, 7: 35, 8: r[9] // 2, 10: r[11] // 2}
rho = {0: 1, 2: r[2], 4: r[4], 5: r[5], 6: r[6], 7: r[7], 9: r[9]}
print("tau:", tau, " rho:", rho)
# case (C) of T16's proof of Lemma N16: one full group of 7 with a single element; j classes of r_t >= 3 elements,
# 7 - j single elements, R = 16 - |G| elements outside, R not 1 or 3; number of signings at most 2 * prod tau(r_t) * rho(R)
rows = []
def rec(j, cur):
    if len(cur) == j:
        G = 7 - j + sum(cur); R = 16 - G
        if R < 0 or R in (1, 3): return
        if any(x not in tau for x in cur) or R not in rho:
            rows.append((None, tuple(cur), R)); return
        p = 2
        for x in cur: p *= tau[x]
        rows.append((p * rho[R], tuple(cur), R)); return
    lo = cur[-1] if cur else 3
    for x in range(lo, 14):
        if 7 - j + sum(cur) + x <= 16: rec(j, cur + [x])
for j in range(0, 7): rec(j, [])
print("structures of case (C):", len(rows))
for row in sorted(rows, key=lambda t: (-(t[0] or 0), t[1])): print("   ", row)
print("largest:", max(t[0] for t in rows if t[0] is not None), "; then 16 + largest + 8 + 2 =", 16 + max(t[0] for t in rows if t[0] is not None) + 8 + 2)
# the same list with T16's numbers as returned (tau(6) = 4, tau(8) = 13, tau(10) = 46, rho(7) = 8, rho(9) = 26)
tau0 = dict(tau); tau0.update({6: 4, 8: 13, 10: 46}); rho0 = dict(rho); rho0.update({7: 8, 9: 26})
old = []
for p, cur, R in rows:
    q = 2
    for x in cur: q *= tau0[x]
    old.append((q * rho0[R], cur, R))
old.sort(reverse=True)
print("with T16's numbers as returned, largest first:", old[:4])
