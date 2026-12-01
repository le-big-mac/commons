"""Role T23 (the twenty-one-element text's zq21.py, copied, with twenty-three for twenty-one as the default number of elements; the comment below is that text's).  The numbers of Lemma Z: for q = 11, 13, 17, 19 and twenty-one elements with the single structure at
3, 5 and 7 (two, four, six single elements), an upper bound for |Z_q| for every structure of the live level of q and
every way in which the sets S_3, S_5, S_7 can lie in its pieces, by Proposition M2:
   |Z_q| <= |F_q(empty)| + sum over the pairs P of primes that lie in pieces of |F_q(P)|.
A structure: k single elements of the full group, subclasses T_1.. of at least two elements (k + r = q), and the
occupied subclasses U_1.. of the elements outside the full group (each of at least two elements: a subclass of one
element outside the full group leaves no signing).  A placement: each of 3, 5, 7 lies in one piece (index) or in
none (None: it meets the single elements of q, or it is cut by the pieces)."""
from math import comb
from itertools import product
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
def table(q, m=23):
    out = []
    for r in range(0, q):
        k = q - r
        if k < 1: continue
        for tsum in (range(2 * r, m - k + 1) if r else [0]):
            for Ts in (parts_min2(tsum) if r else [()]):
                if len(Ts) != r: continue
                R = m - k - tsum
                if R == 1: continue
                for Us in parts_min2(R):
                    npieces = len(Ts) + len(Us)
                    for pl in product([None] + list(range(npieces)), repeat=3):
                        place = dict(zip((3, 5, 7), pl))
                        # capacities
                        ok = True; sizes = list(Ts) + list(Us)
                        for j in range(npieces):
                            if sum(p - 1 for p in (3, 5, 7) if place[p] == j) > sizes[j]: ok = False
                        if not ok: continue
                        # canonical: pieces of equal size and kind are interchangeable: skip is not needed for a maximum
                        f0 = F(q, Ts, Us, place, ())
                        val = f0; terms = {}
                        for P in ((3, 5), (3, 7), (5, 7)):
                            if place[P[0]] is not None and place[P[1]] is not None:
                                x = F(q, Ts, Us, place, P); val += x
                                if x: terms[P] = x
                        out.append((val, f0, tuple(sorted(terms.items())), (k, Ts, Us), tuple(pl)))
    return out
def loose(q, m=23):
    """for the setting M without "pairwise disjoint": the largest, over the structures, of
    |F_q(empty)| + sum over the three pairs of the largest |F_q(pair)| over the placements of that pair alone
    (the third set is not placed; two sets in one piece need room for both)"""
    best = {}
    for r in range(0, q):
        k = q - r
        for tsum in (range(2 * r, m - k + 1) if r else [0]):
            for Ts in (parts_min2(tsum) if r else [()]):
                if len(Ts) != r: continue
                R = m - k - tsum
                if R == 1: continue
                for Us in parts_min2(R):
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
def describe(k, Ts, Us, pl):
    names = ['T%d' % t for t in Ts] + ['U%d' % u for u in Us]
    return '((%s%s); %d%s) with %s' % (','.join(str(t) for t in Ts) + (',' if Ts else ''), '1^%d' % k, sum(Us), (' as ' + '+'.join(map(str, Us))) if len(Us) > 1 else '',
                                      ', '.join('S_%d in %s' % (p, names[j] + ('#%d' % j if names.count(names[j]) > 1 else '')) if j is not None else 'S_%d in no piece' % p for p, j in zip((3, 5, 7), pl)))
if __name__ == '__main__':
    for q in (11, 13, 17, 19):  # twenty-three: the same four primes; 23 is treated in the text
        tb = table(q); vals = sorted({t[0] for t in tb}, reverse=True)
        print('q = %d: structures with placements: %d; the values from the top: %s' % (q, len(tb), vals[:8]))
        for v in vals[:4]:
            seen = set()
            for t in sorted(tb, key=lambda t: (-t[0], repr(t))):
                if t[0] != v: continue
                key = (t[3], frozenset((p, (t[3][1] + t[3][2])[j] if j is not None else None, j is not None and j < len(t[3][1])) for p, j in zip((3, 5, 7), t[4])), t[2])
                if key in seen: continue
                seen.add(key)
                print('   %d = %d (P empty)%s : %s' % (v, t[1], ''.join(' + %d (P = %s)' % (x, P) for P, x in t[2]), describe(*t[3], t[4])))
        lo = loose(q); top = sorted(lo.items(), key=lambda kv: -kv[1][0])[:3]
        print('   without "pairwise disjoint" (each pair placed alone): the largest values by structure:', ['((%s1^%d); %d): %d = F(empty) + %s' % (','.join(map(str, s[1])) + (',' if s[1] else ''), s[0], sum(s[2]), v[0], v[1]) for s, v in top])
        # the largest value by structure, without any pair (P empty only), and the largest with a structure other than the top one
        bystruct = {}
        for t in tb: bystruct[t[3]] = max(bystruct.get(t[3], 0), t[0])
        top = sorted(bystruct.items(), key=lambda kv: -kv[1])[:6]
        print('   the largest value by structure:', ['((%s1^%d); %d): %d' % (','.join(map(str, s[1])) + (',' if s[1] else ''), s[0], sum(s[2]), v) for s, v in top])
