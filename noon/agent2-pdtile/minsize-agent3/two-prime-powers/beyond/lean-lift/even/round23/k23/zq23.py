"""Role K23.  The numbers of Lemma Z23: for q = 11, 13, 17, 19 and twenty-three elements with the single structure at
3, 5 and 7 (two, four, six single elements), the number |Z_q| (for 13: |Z_13^0|) for every structure of the first live
level of q WITH ONE FULL GROUP THAT HAS A SINGLE ELEMENT and every way in which the sets S_3, S_5, S_7 can lie in its
pieces:   |Z_q| = |F_q(empty)| + sum over the admissible pairs P of |F_q(P)|.
(The structures of 11 that this table does not have, two full groups at the level and a full group without a single
element, are done by hand in the text: at most 4 and at most 2050 signings.)
A structure: k >= 1 single elements of the full group, subclasses T_1.. of at least two elements (k + r = q), and the
occupied subclasses U_1.. of the elements outside the full group (each of at least two elements: a subclass of one
element outside the full group leaves no signing).  A placement: each of 3, 5, 7 lies in one piece (index) or in
none (None: it meets the single elements of q, or it is cut by the pieces).
The functions are those of the twenty-one-element text K21 (its zq21.py, which has them from the nineteen-element
text's zq19.py), copied with M = 23; the printing at the end is changed (more values near the top, the numbers of W
for twenty-three)."""
from math import comb
from itertools import product
M = 23
def parts_min2(total, maxpart=None):
    """partitions of total into parts >= 2, largest first (the empty partition for total 0)"""
    if maxpart is None: maxpart = total
    if total == 0: yield (); return
    for first in range(min(maxpart, total), 1, -1):
        for rest in parts_min2(total - first, first): yield (first,) + rest
def C(n, s):
    """signings of n elements with sum s"""
    if n < 0 or abs(s) > n or (n + s) % 2: return 0
    return comb(n, (n + s) // 2)
def F(q, Ts, Us, place, P):
    """|F_q(P)| summed over the signs; place: prime -> piece index (T pieces first, then U pieces)"""
    pieces = [(t, 1) for t in Ts] + [(u, 0) for u in Us]
    tot = 0
    for v in (1, -1):
        for es in product((1, -1), repeat=len(P)):
            w = 1
            for j, (size, isT) in enumerate(pieces):
                free = size; target = v * isT
                for p, e in zip(P, es):
                    if place[p] == j: free -= p - 1; target += e
                w *= C(free, target)
                if w == 0: break
            tot += w
    return tot
def structures(q, m=M):
    """all (k, Ts, Us): k single elements, T-pieces Ts (sizes >= 2, k + len(Ts) = q), U-pieces Us (sizes >= 2)"""
    out = []
    for r in range(0, q):
        k = q - r
        for tsum in (range(2 * r, m - k + 1) if r else [0]):
            for Ts in (parts_min2(tsum) if r else [()]):
                if len(Ts) != r: continue
                R = m - k - tsum
                if R < 0 or R == 1: continue
                for Us in parts_min2(R): out.append((k, Ts, Us))
    return out
def table(q, m=M):
    out = []
    for (k, Ts, Us) in structures(q, m):
        npieces = len(Ts) + len(Us); sizes = list(Ts) + list(Us)
        for pl in product([None] + list(range(npieces)), repeat=3):
            place = dict(zip((3, 5, 7), pl))
            if any(sum(p - 1 for p in (3, 5, 7) if place[p] == j) > sizes[j] for j in range(npieces)): continue
            f0 = F(q, Ts, Us, place, ())
            val = f0; terms = {}
            for P in ((3, 5), (3, 7), (5, 7)):
                if place[P[0]] is not None and place[P[1]] is not None:
                    x = F(q, Ts, Us, place, P); val += x
                    if x: terms[P] = x
            out.append((val, f0, tuple(sorted(terms.items())), (k, Ts, Us), tuple(pl)))
    return out
def loose(q, m=M):
    """for the setting M without "pairwise disjoint": for each structure
    |F_q(empty)| + sum over the three pairs of the largest |F_q(pair)| over the placements of that pair alone
    (the third set is not placed; two sets in one piece need room for both)"""
    best = {}
    for (k, Ts, Us) in structures(q, m):
        sizes = list(Ts) + list(Us); val = F(q, Ts, Us, {}, ()); terms = []
        for P in ((3, 5), (3, 7), (5, 7)):
            bp = 0
            for j0 in range(len(sizes)):
                for j1 in range(len(sizes)):
                    need = {}
                    need[j0] = need.get(j0, 0) + P[0] - 1; need[j1] = need.get(j1, 0) + P[1] - 1
                    if any(need[j] > sizes[j] for j in need): continue
                    bp = max(bp, F(q, Ts, Us, {P[0]: j0, P[1]: j1}, P))
            val += bp; terms.append(bp)
        best[(k, Ts, Us)] = (val, terms)
    return best
def sname(k, Ts, Us):
    return '((%s1^%d); %d%s)' % (','.join(str(t) for t in Ts) + (',' if Ts else ''), k, sum(Us), (' as ' + '+'.join(map(str, Us))) if len(Us) > 1 else '')
def describe(k, Ts, Us, pl):
    names = ['T%d' % t for t in Ts] + ['U%d' % u for u in Us]
    return '%s with %s' % (sname(k, Ts, Us), ', '.join('S_%d in %s' % (p, names[j] + ('#%d' % j if names.count(names[j]) > 1 else '')) if j is not None else 'S_%d in no piece' % p for p, j in zip((3, 5, 7), pl)))
def canon(t):
    """a key under which placements that differ by exchanging pieces of equal size and kind are one"""
    k, Ts, Us = t[3]; sizes = list(Ts) + list(Us); nT = len(Ts)
    groups = {}
    for p, j in zip((3, 5, 7), t[4]):
        if j is not None: groups.setdefault(j, []).append(p)
    return (t[3], tuple(sorted((sizes[j], j < nT, tuple(ps)) for j, ps in groups.items())), tuple(p for p, j in zip((3, 5, 7), t[4]) if j is None))
if __name__ == '__main__':
    for q in (11, 13, 17, 19):
        st = structures(q)
        assert all(k >= 1 and k + len(Ts) == q and all(t >= 2 for t in Ts) and all(u >= 2 for u in Us) and k + sum(Ts) + sum(Us) == M for k, Ts, Us in st)
        assert len(set(st)) == len(st)
        tb = table(q); vals = sorted({t[0] for t in tb}, reverse=True)
        print('q = %d: structures: %d (the least number of single elements among them: %d); structures with placements: %d; the values from the top: %s' % (q, len(st), min(k for k, Ts, Us in st), len(tb), vals[:12]))
        top = vals[0]
        for v in vals[:4]:
            seen = set()
            for t in sorted(tb, key=lambda t: (-t[0], repr(t))):
                if t[0] != v: continue
                key = canon(t)
                if key in seen: continue
                seen.add(key)
                print('   %d = %d (P empty)%s : %s' % (v, t[1], ''.join(' + %d (P = %s)' % (x, P) for P, x in t[2]), describe(*t[3], t[4])))
        lo = loose(q); topl = sorted(lo.items(), key=lambda kv: -kv[1][0])[:3]
        print('   without "pairwise disjoint" (each pair placed alone): the largest values by structure:', ['%s: %d = F(empty) + %s' % (sname(*s), v[0], v[1]) for s, v in topl])
        bystruct = {}
        for t in tb: bystruct[t[3]] = max(bystruct.get(t[3], 0), t[0])
        tops = sorted(bystruct.items(), key=lambda kv: -kv[1])[:8]
        print('   the largest value by structure:', ['%s: %d' % (sname(*s), v) for s, v in tops])
        bystruct0 = {}
        for t in tb: bystruct0[t[3]] = max(bystruct0.get(t[3], 0), t[1])
        print('   the largest |F_q(empty)| by structure:', ['%s: %d' % (sname(*s), v) for s, v in sorted(bystruct0.items(), key=lambda kv: -kv[1])[:6]])
        byk = {}
        for t in tb: byk[t[3][0]] = max(byk.get(t[3][0], 0), t[0])
        print('   the largest value by the number of single elements:', sorted(byk.items()))
    L = {q: max(v[0] for v in loose(q).values()) for q in (11, 13, 17, 19)}
    T = {q: max(t[0] for t in table(q)) for q in (11, 13, 17, 19)}
    print('the largest values: pairwise disjoint: %s, sum %d; without "pairwise disjoint" (loose): %s, sum %d' % (T, sum(T.values()), L, sum(L.values())))
    e3, e5, e7 = 2 * comb(21, 11), 2 * comb(19, 10), 2 * comb(17, 9); w1 = e3 + e5 + e7; e357 = 2 * comb(11, 7) + 6 * comb(11, 6)
    print('|E_3| + |E_5| + |E_7| = %d + %d + %d = %d; |E_357| = %d; together %d' % (e3, e5, e7, w1, e357, w1 + e357))
    print('pairwise disjoint: the plain sum %d + %d + 2 (the prime 23) = %d; not pairwise disjoint: at most %d + %d + 2 + 2 = %d' % (w1 + e357, sum(T.values()), w1 + e357 + sum(T.values()) + 2, w1, sum(L.values()), w1 + sum(L.values()) + 4))
