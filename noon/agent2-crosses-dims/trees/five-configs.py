# five-configs.py K H [OUT.json] : the explicit solution of five.py written out as WHOLE CONFIGURATIONS (a kind of column with the kinds of its
# K neighbours) with their shares in exact fractions, and checked against the balance in its first form (as in finite2.py), with no use of the
# pair formula W in the check:
#   (1) every configuration is legal: the K neighbours' sets are pairwise disjoint, each has its members three apart at least, and together
#       they are exactly the layers that the column itself leaves uncovered;
#   (2) the shares are non-negative and sum to 1;
#   (3) for every two kinds P, Q: the joinings from points of kind P to points of kind Q, counted at the P end, equal those counted at the Q end.
# The shares are made as five.py says: kind P with weight pi(P) (the product formula below, NOT the row sum of W), and each run of layers that P
# leaves uncovered coloured by its own steady rooms process run with all K colours.
import sys, json, itertools
from fractions import Fraction as F
from math import lcm
K = int(sys.argv[1]); H = int(sys.argv[2]); OUT = sys.argv[3] if len(sys.argv) > 3 else None; A = F(1, K - 1); assert K >= 5
r = [F(1), F(1), F(1)]
while len(r) <= H + 3: r.append(r[-1] - A * r[-2])
def types(h):
    out = [()]
    def rec(start, cur):
        for z in range(start, h + 1):
            out.append(tuple(cur + [z])); rec(z + 3, cur + [z])
    rec(1, []); return out
def uncovered(P):
    cov = set()
    for z in P: cov |= {z - 1, z, z + 1}
    return [z for z in range(1, H + 1) if z not in cov]
def runs(P):
    out = []
    for z in uncovered(P):
        if out and out[-1][-1] == z - 1: out[-1].append(z)
        else: out.append([z])
    return out
def pi(P):
    """the weight of kind P as a product over its gaps: k A^2 for a gap of four or more, A for a gap of three; k A at an end that leaves
    a layer uncovered (lowest member 3 or more; highest H-2 or less), 1 otherwise; k for the empty kind."""
    if not P: return F(K)
    w = (K * A if P[0] >= 3 else F(1)) * (K * A if P[-1] <= H - 2 else F(1))
    for a, b in zip(P, P[1:]): w *= (A if b - a == 3 else K * A * A)
    return w
ROOMS = {}
def rooms(L):
    if L in ROOMS: return ROOMS[L]
    cols = range(K); d = {}
    for u in cols:
        rest = [c for c in cols if c != u]
        for first in itertools.combinations(rest, 2):
            d[((u, first, tuple(c for c in rest if c not in first)), ())] = F(1, K * (K - 1) * (K - 2) // 2)
    theta = F(K - 5, K - 1)
    for _ in range(L):
        e = {}
        for ((u, first, second), seq), p in d.items():
            for f in second:
                others = [c for c in second if c != f]
                for g in first:
                    key = ((f, tuple(sorted([u] + [c for c in first if c != g])), tuple(sorted(others + [g]))), seq + (f,))
                    e[key] = e.get(key, 0) + p * F(1, len(second)) * (1 - theta) * F(1, 2)
                if theta:
                    for b in others:
                        key = ((f, tuple(sorted([u, b])), tuple(sorted([c for c in others if c != b] + list(first)))), seq + (f,))
                        e[key] = e.get(key, 0) + p * F(1, len(second)) * theta * F(1, len(others))
        d = e
    out = {}
    for (st, seq), p in d.items(): out[seq] = out.get(seq, 0) + p
    ROOMS[L] = out; return out
conf = {}
for P in types(H):
    rs = runs(P); partial = {tuple(() for _ in range(K)): pi(P)}
    for run in rs:
        nxt = {}
        for classes, w in partial.items():
            for seq, p in rooms(len(run)).items():
                cl = [list(c) for c in classes]
                for z, c in zip(run, seq): cl[c].append(z)
                key = tuple(tuple(c) for c in cl); nxt[key] = nxt.get(key, 0) + w * p
        # the colours are alike: keep the classes as a sorted tuple, so that the table stays small
        partial = {}
        for key, w in nxt.items():
            s = tuple(sorted(key)); partial[s] = partial.get(s, 0) + w
    for classes, w in partial.items(): conf[(P, classes)] = conf.get((P, classes), 0) + w
total = sum(conf.values()); conf = {c: w / total for c, w in conf.items()}
# (1) legal
for (P, classes), w in conf.items():
    assert len(classes) == K and w > 0
    seen = []
    for Q in classes:
        assert all(b - a >= 3 for a, b in zip(Q, Q[1:])); seen += list(Q)
    assert sorted(seen) == uncovered(P) and len(seen) == len(set(seen)), ('not a legal configuration', P, classes)
# (2) shares
assert sum(conf.values()) == 1
# (3) balance, from both ends
E = {}
for (P, classes), w in conf.items():
    for Q in classes: E[(P, Q)] = E.get((P, Q), 0) + w
bad = [(P, Q) for (P, Q) in E if E[(P, Q)] != E.get((Q, P), 0)]
assert not bad, ('the joinings do not balance', bad[:3])
D = lcm(*[w.denominator for w in conf.values()]); kinds = sorted(set(P for P, _ in conf))
print('K = %d, H = %d: %d kinds of column, %d configurations with a share, every one legal; the shares sum to 1; the joinings between every two kinds (%d ordered pairs) are counted alike from both ends; common denominator of the shares %d' % (
      K, H, len(kinds), len(conf), len(E), D))
if OUT:
    json.dump({'k': K, 'h': H, 'what': 'configurations [layers of the column, [layers of each of its k neighbours], share as "numerator/denominator"]',
               'configurations': [[list(P), [list(Q) for Q in classes], '%d/%d' % (w.numerator, w.denominator)] for (P, classes), w in sorted(conf.items())]}, open(OUT, 'w'))
    print('   written: %s' % OUT)
