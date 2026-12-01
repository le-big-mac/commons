# Referee's own program: the bound F of Lemma III886 over all distributions, and the 13 values of G.
# Written from the text's definitions (not from g886.py).
import itertools, sys
import numpy as np

Z = {'C': 70, 'D': 70, 'K': 20}      # signings of sum 0
OB = {'C': 8, 'D': 8, 'K': 2}        # bound for |O|
ZB = {'C': 24, 'D': 24, 'K': 8}      # bound for sum-0 signings bad from the first level on


def G(aC, aD, aK, none=()):
    """G for levels aC, aD, aK (integers); a class in `none` has no O (zeta = Z everywhere, o = 0)."""
    a = {'C': aC, 'D': aD, 'K': aK}
    tot = 0
    for v in sorted(set(a.values())):
        p = 1
        q = 1
        for t in 'CDK':
            if t in none:
                zeta = Z[t]
                o = 0
            else:
                zeta = Z[t] if v < a[t] else ZB[t]
                o = OB[t] if v == a[t] else 0
            p *= (o + zeta)
            q *= zeta
        tot += p - q
    return tot


def weak_orders():
    seen = {}
    for a in itertools.product(range(3), repeat=3):
        # normalise: ranks
        vals = sorted(set(a))
        r = tuple(vals.index(x) for x in a)
        seen[r] = None
    return sorted(seen)


def name(r):
    lab = ['C', "C'", 'K']
    groups = {}
    for x, l in zip(r, lab):
        groups.setdefault(x, []).append(l)
    return ' < '.join(' = '.join(groups[k]) for k in sorted(groups))


print("== the 13 weak orders")
vals = {}
for r in weak_orders():
    vals[r] = G(*r)
    print("  %-14s %6d" % (name(r), vals[r]))
assert len(vals) == 13
WANT = {(0, 1, 2): 16192, (1, 0, 2): 16192, (0, 2, 1): 16096, (2, 0, 1): 16096, (1, 2, 0): 15816, (2, 1, 0): 15816,
        (0, 1, 1): 14272, (1, 0, 1): 14272, (1, 1, 0): 13384, (0, 1, 0): 10496, (1, 0, 0): 10496, (0, 0, 1): 10112,
        (0, 0, 0): 5632}
assert vals == WANT, "one of the 13 values of G differs from the text"
assert 16192 == 8 * 70 * 20 + 8 * 24 * 20 + 2 * 24 * 24
print("  number of weak orders:", len(vals), " largest:", max(vals.values()),
      " attained at:", [name(r) for r in vals if vals[r] == max(vals.values())])
print("  sorted distinct values:", sorted(set(vals.values()), reverse=True))

print("== with classes without O")
for none in [('K',), ('D',), ('C',), ('D', 'K'), ('C', 'D'), ('C', 'K')]:
    best = 0
    arg = None
    for r in weak_orders():
        g = G(*r, none=none)
        if g > best:
            best, arg = g, r
    print("  without O:", none, " largest G:", best, " at", name(arg))
    assert best == {('K',): 15040, ('D',): 14560, ('C',): 14560, ('D', 'K'): 11200, ('C', 'D'): 9800, ('C', 'K'): 11200}[none]


def configs(t, L):
    """all (o, zeta) on L levels: 'none', or first level m and o >= 0 on levels >= m with sum <= OB."""
    out = []
    out.append(([0] * L, [Z[t]] * L, 0))          # none
    for m in range(L):
        k = L - m
        for o in itertools.product(range(OB[t] + 1), repeat=k):
            if sum(o) <= OB[t]:
                oo = [0] * m + list(o)
                zeta = [Z[t]] * m + [ZB[t]] * k
                nlev = sum(1 for x in oo if x > 0)
                out.append((oo, zeta, nlev))
    return out


print("== largest F over ALL distributions on L levels (steps of 1; a class without O included)")
for L in (1, 2, 3, 4, 5):
    c8 = configs('C', L)
    c6 = configs('K', L)
    o8 = np.array([c[0] for c in c8], dtype=np.int64)
    z8 = np.array([c[1] for c in c8], dtype=np.int64)
    P8 = o8 + z8
    best = -1
    arg = None
    for (o, zeta, _) in c6:
        o = np.array(o, dtype=np.int64)
        zeta = np.array(zeta, dtype=np.int64)
        M = (P8 * (o + zeta)) @ P8.T - (z8 * zeta) @ z8.T
        mx = int(M.max())
        if mx > best:
            best = mx
            i, j = np.unravel_index(int(M.argmax()), M.shape)
            arg = (c8[i][0], c8[j][0], list(o), c8[i][1], c8[j][1], list(zeta))
    nchoices = len(c8) * len(c8) * len(c6)
    assert best == {1: 11200, 2: 15040, 3: 16192, 4: 16192, 5: 16192}[L]
    assert nchoices == {1: 400, 2: 30250, 3: 968000, 4: 17892875, 5: 224448224}[L]
    print("  L = %d: %d choices (%d x %d x %d); largest F = %d at o_C=%s o_C'=%s o_K=%s (zeta: %s %s %s)" % (
        L, nchoices, len(c8), len(c8), len(c6), best, arg[0], arg[1], arg[2], arg[3], arg[4], arg[5]))
    sys.stdout.flush()

# the largest F when the o's (all three classes together) lie on exactly/at most E exponents, among 5 levels:
print("== by the number of exponents that carry some o (at most 3 levels suffice to see 1, 2 exponents; L = 4 here)")
L = 4
c8 = configs('C', L)
c6 = configs('K', L)
o8 = np.array([c[0] for c in c8], dtype=np.int64)
z8 = np.array([c[1] for c in c8], dtype=np.int64)
P8 = o8 + z8
s8 = (o8 > 0)
bestE = {}
for (o, zeta, _) in c6:
    o = np.array(o, dtype=np.int64)
    zeta = np.array(zeta, dtype=np.int64)
    M = (P8 * (o + zeta)) @ P8.T - (z8 * zeta) @ z8.T
    # number of exponents carrying o: union of supports
    sup = (s8[:, None, :] | s8[None, :, :] | (o > 0)[None, None, :]).sum(axis=2)
    for E in range(0, L + 1):
        sel = M[sup == E]
        if sel.size:
            bestE[E] = max(bestE.get(E, -1), int(sel.max()))
print("  largest F by number of exponents carrying levels:", bestE)
assert bestE[1] == 11200 and bestE[2] == 15040 and bestE[3] == 16192
print("ALL ASSERTED: the 13 values, the largest values without O, the largest F on 1..5 levels, the numbers of choices, 11200 / 15040 by exponents")
