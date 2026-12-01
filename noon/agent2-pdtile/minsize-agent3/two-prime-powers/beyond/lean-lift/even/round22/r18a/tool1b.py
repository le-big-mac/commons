"""R18a, after the reports: Tool 1's numbers for the structures of one level of 5 of twenty-two elements, again, with
what is counted said exactly (the second referee's change 6) and with the threshold 3552 (its 5.6).
A structure: a multiset of full groups (five sizes >= 1 each) with at most twenty-two elements in all, and the number R
of other elements.  ASSERTS: 2113 structures with at least one full group; in 197 of them every full group has sizes
of one parity (the others have the number 0); 108 have a number above 0; above 3552: the ten heavy lists,
((4,4,4,4,4); 2) = 4100, ((6,4,4,4,2); 2) = 3840, ((6,6,4,2,2); 2) = 3600, ((8,4,4,2,2); 2) = 3584; the next is 3432.
(A first version of this program went through all multisets of four groups without cutting at twenty-two elements and
was ended by me after four minutes; this version cuts.)"""
from math import comb
from itertools import product
M = 22
def lists(total, parts, mx):
    if parts == 0:
        if total == 0: yield ()
        return
    for a in range(min(mx, total - (parts - 1)), 0, -1):
        for rest in lists(total - a, parts - 1, a): yield (a,) + rest
groups = []
for tot in range(5, M + 1):
    for s in lists(tot, 5, tot):
        d = {}
        if len({x % 2 for x in s}) == 1:
            for c in range(-min(s), min(s) + 1):
                if (c - s[0]) % 2: continue
                d[c] = 1
                for x in s: d[c] *= comb(x, (x + c) // 2)
        groups.append((s, tot, d))
def Z(R): return comb(R, R // 2) if R % 2 == 0 else 0
def number(gs, R):
    tot = 0
    for ss in product(*[list(g[2].items()) for g in gs]):
        if sum(c for c, _ in ss) == 0: continue
        p = 1
        for _, w in ss: p *= w
        tot += p
    return tot * Z(R)
def structures(start, left):
    for i in range(start, len(groups)):
        if groups[i][1] <= left:
            yield [groups[i]]
            for rest in structures(i, left - groups[i][1]):
                yield [groups[i]] + rest
n_all = n_par = n_pos = 0; vals = []
for gs in structures(0, M):
    t = sum(g[1] for g in gs)
    n_all += 1
    if all(g[2] for g in gs): n_par += 1
    v = number(gs, M - t)
    if v > 0: n_pos += 1
    vals.append((v, [g[0] for g in gs], M - t))
vals.sort(reverse=True)
print('structures with at least one full group: %d; with every full group of one parity: %d; with a number above 0: %d' % (n_all, n_par, n_pos))
assert (n_all, n_par, n_pos) == (2113, 197, 108)
top = [(v, gs, R) for v, gs, R in vals if v > 3552]
nonheavy = [(v, gs, R) for v, gs, R in top if R != 0]
print('above 3552 with elements outside the full group:', nonheavy)
assert nonheavy == [(4100, [(4, 4, 4, 4, 4)], 2), (3840, [(6, 4, 4, 4, 2)], 2), (3600, [(6, 6, 4, 2, 2)], 2), (3584, [(8, 4, 4, 2, 2)], 2)]
assert len(top) == 14 and all(len(gs) == 1 for v, gs, R in top)
nxt = max(v for v, gs, R in vals if v <= 3552)
print('the next number: %d' % nxt)
assert nxt == 3432
assert 3552 + 3466 + 330 + 92 + 8 + 2 == 7450
print('all asserted')
