# Referee's own computation of the table of Lemma Z23, from the text's definitions (Proposition M2 (c)):
# structures of a level of q with ONE full group that has a single element, twenty-three elements, no U-piece of one
# element; S_3, S_5, S_7 pairwise disjoint, each inside one piece or in none; value = |F(empty)| + sum over the pairs with
# both sets placed of |F(pair)|.  "Loose" (not pairwise disjoint): |F(empty)| + for each pair the largest |F(pair)| alone.
from math import comb
from itertools import product
M = 23

def N(f, s):
    if f < 0 or abs(s) > f or (f + s) % 2: return 0
    return comb(f, (f + s) // 2)

def parts(total, least, count=None, cap=None):
    """nonincreasing tuples of integers >= least with the given sum (and the given number of parts, if given)"""
    if cap is None: cap = total
    if count == 0 or (count is None and total == 0):
        if total == 0: yield ()
        return
    for first in range(min(cap, total), least - 1, -1):
        for rest in parts(total - first, least, None if count is None else count - 1, first):
            yield (first,) + rest

def structures(q):
    for k in range(1, q + 1):
        r = q - k
        for tsum in range(2 * r, M - k + 1):
            for T in parts(tsum, 2, r):
                for U in parts(M - k - tsum, 2):
                    yield k, T, U

def F(pieces, placed, P):
    """pieces: list of (size, kind); placed: dict p -> piece index; P: tuple of primes (all placed)"""
    s = 0
    for v in (1, -1):
        for e in product((1, -1), repeat=len(P)):
            pr = 1
            for k, (size, kind) in enumerate(pieces):
                free = size; tgt = v if kind == 'T' else 0
                for t, p in enumerate(P):
                    if placed[p] == k: free -= p - 1; tgt += e[t]
                pr *= N(free, tgt)
            s += pr
    return s

def name(k, T, U):
    def pw(x):
        out = []; i = 0
        while i < len(x):
            j = i
            while j < len(x) and x[j] == x[i]: j += 1
            out.append(str(x[i]) if j - i == 1 else '%d^%d' % (x[i], j - i)); i = j
        return ','.join(out)
    return '((%s); %s)' % (pw(T + (1,) * k), pw(U) if U else '0')

for q in (11, 13, 17, 19):
    structs = list(structures(q)); assert len(set(structs)) == len(structs)
    vals = {}; nplace = 0; loose = {}; bystruct = {}
    for k, T, U in structs:
        pieces = [(t, 'T') for t in T] + [(u, 'U') for u in U]
        f0 = F(pieces, {}, ())
        choices = [None] + list(range(len(pieces)))
        for pl in product(choices, repeat=3):
            placed = {p: x for p, x in zip((3, 5, 7), pl) if x is not None}
            ok = all(sum(p - 1 for p, x in placed.items() if x == kk) <= pieces[kk][0] for kk in range(len(pieces)))
            if not ok: continue
            nplace += 1
            v = f0; parts_ = [f0]
            for P in ((3, 5), (3, 7), (5, 7)):
                if all(p in placed for p in P):
                    x = F(pieces, placed, P); v += x; parts_.append((P, x))
            vals.setdefault(v, []).append((name(k, T, U), pl, parts_))
            bystruct[name(k, T, U)] = max(bystruct.get(name(k, T, U), 0), v)
        lo = f0
        for P in ((3, 5), (3, 7), (5, 7)):
            best = 0
            for a in range(len(pieces)):
                for b in range(len(pieces)):
                    if a == b and P[0] - 1 + P[1] - 1 > pieces[a][0]: continue
                    if pieces[a][0] < P[0] - 1 or pieces[b][0] < P[1] - 1: continue
                    best = max(best, F(pieces, {P[0]: a, P[1]: b}, P))
            lo += best
        loose[name(k, T, U)] = lo
    top = sorted(vals, reverse=True)
    print('q = %d: structures %d (least number of single elements %d); placements (structure with a feasible placement of S_3, S_5, S_7): %d; values from the top: %s' % (q, len(structs), min(k for k, _, _ in structs), nplace, top[:12]))
    for v in top[:2]:
        for nm, pl, pa in vals[v]: print('   %d: %s placed %s parts %s' % (v, nm, pl, pa))
    print('   the structures with the largest value at some placement: %s' % sorted(bystruct.items(), key=lambda t: -t[1])[:5])
    print('   loose (not pairwise disjoint) by structure, from the top: %s' % sorted(loose.items(), key=lambda t: -t[1])[:4])
    # the structures with exactly these numbers, for the comparison with the author's counts:
    print('   structures with a placement of nonzero value: %d' % sum(1 for v in bystruct.values() if v))
print('arithmetic: 2C(21,11), 2C(19,10), 2C(17,9) =', 2 * comb(21, 11), 2 * comb(19, 10), 2 * comb(17, 9), '; sum', 2 * comb(21, 11) + 2 * comb(19, 10) + 2 * comb(17, 9), '; E_357', 2 * comb(11, 7) + 6 * comb(11, 6))
print('943702 =', 938808 + 3774 + 1020 + 76 + 20 + 2 + 2, '; 947058 =', 942240 + 4718 + 100, '; 947106 =', 942240 + 3774 + 994 + 76 + 20 + 2, '; 947100 =', 942240 + 4764 + 76 + 20, '; 947100/8388608 = 236775/2097152:', 947100 * 2097152 == 236775 * 8388608)
