# Referee's own table for Lemma S1086 (c), (d): written from the statement.
import sys
from math import comb
from itertools import product

LISTS = [(6,6,4,4,4),(8,4,4,4,4),(10,4,4,4,2),(6,6,6,4,2),(8,6,4,4,2),(12,4,4,2,2),(10,6,4,2,2),
         (14,4,2,2,2),(16,2,2,2,2),(8,6,6,2,2),(8,8,4,2,2),(12,6,2,2,2),(10,8,2,2,2)]
N24B = [30928,30784,29800,29056,28936,28552,28216,27616,26984,27256,27144,27096,26696]
# N24 "without the two propositions" for the four lists with a class of twelve or more
N24B_WITHOUT = {(12,4,4,2,2):28584,(14,4,2,2,2):27904,(16,2,2,2,2):27368,(12,6,2,2,2):27126}
N24B_ASRET = {(12,4,4,2,2):28584,(14,4,2,2,2):27952,(16,2,2,2,2):27432,(12,6,2,2,2):27126}

def p(k, s):
    if (k + s) % 2 or abs(s) > k:
        return 0
    return comb(k, (k + s) // 2)

def vecs(total, caps):
    # all vectors v <= caps (entrywise) with sum total
    if len(caps) == 1:
        if 0 <= total <= caps[0]:
            yield (total,)
        return
    for a in range(0, min(total, caps[0]) + 1):
        for rest in vecs(total - a, caps[1:]):
            yield (a,) + rest

def kind(v):
    nz = [a for a in v if a > 0]
    if len(nz) == 1:
        return 'inclass'
    if len(nz) == 5 and all(a % 2 == 0 for a in v):
        return 'full'
    return 'small'

def n5(v):
    # signings with five equal class sums 2u, u = +-1
    t = 0
    for u in (1, -1):
        q = 1
        for a in v:
            q *= p(a, 2 * u)
        t += q
    return t

def wsum(kA, kZ, third):
    # sum over u and over (z_c) of prod p(kZ(c), z_c) p(kA(c), z_c + 2u) * p(third, sum z_c)
    tot = 0
    for u in (1, -1):
        dist = {0: 1}
        for a, z in zip(kA, kZ):
            nd = {}
            for zc in range(-z, z + 1):
                w = p(z, zc) * p(a, zc + 2 * u)
                if w:
                    for s, c in dist.items():
                        nd[s + zc] = nd.get(s + zc, 0) + c * w
            dist = nd
        tot += sum(c * p(third, s) for s, c in dist.items())
    return tot

def p55(kX, kY, kZ):
    tot = 0
    for u in (1, -1):
        for u2 in (1, -1):
            q = 1
            for x, y, z in zip(kX, kY, kZ):
                q *= sum(p(z, zc) * p(x, zc + 2 * u) * p(y, zc + 2 * u2) for zc in range(-z, z + 1))
            tot += q
    return tot

def bounds(kX, kY, kZ, c16=96, c14=22):
    vXZ = tuple(a + b for a, b in zip(kX, kZ)); vYZ = tuple(a + b for a, b in zip(kY, kZ))
    kxz = kind(vXZ); kyz = kind(vYZ)
    if kxz == 'full':
        SX = wsum(kX, kZ, 8) + 8 * 70; nu1 = n5(vXZ) + 8
    elif kxz == 'inclass':
        SX = 136 * 70; nu1 = 136
    else:
        SX = c16 * 70; nu1 = c16
    if kyz == 'full':
        SY = wsum(kY, kZ, 10) + 2 * 45; nu2 = n5(vYZ) + 2
    elif kyz == 'inclass':
        SY = 34 * 252; nu2 = 34
    else:
        SY = c14 * 252; nu2 = c14
    SZ = nu1 * nu2 // 2
    assert (nu1 * nu2) % 2 == 0
    if kxz == 'full' and kyz == 'full':
        SZ = min(SZ, p55(kX, kY, kZ) + 8 * 17 + 2 * 68)
    return SX, SY, SZ, kxz, kyz

def table(III=61472, c16=96, c14=22, n24=None, verbose=True):
    allp = 0; rowmax = 0; smax = 0; res = {}
    for L, nb in zip(LISTS, N24B):
        if n24 is not None:
            nb = n24.get(L, nb)
        best = (-1,); cnt = 0; where = []
        for kZ in vecs(6, L):
            rest = tuple(a - b for a, b in zip(L, kZ))
            for kY in vecs(8, rest):
                kX = tuple(a - b for a, b in zip(rest, kY))
                assert sum(kX) == 10 and min(kX) >= 0
                cnt += 1
                SX, SY, SZ, a, b = bounds(kX, kY, kZ, c16, c14)
                s = SX + SY + SZ
                if s > best[0]:
                    best = (s, SX, SY, SZ, a, b, kX, kY, kZ); where = [(a, b)]
                elif s == best[0]:
                    where.append((a, b))
        allp += cnt
        row = 393840 + III + best[0] + nb
        rowmax = max(rowmax, row); smax = max(smax, best[0])
        res[L] = (cnt, best[0], row)
        if verbose:
            print(L, 'placements', cnt, 'max S', best[0], '=', best[1], '+', best[2], '+', best[3], best[4], best[5],
                  'at', best[6], best[7], best[8], 'kinds of all maxima', sorted(set(where)), 'N24', nb, 'row', row, 'spare', 501954 - row)
    nh = 393840 + III + 20400 + 17440
    if verbose:
        print('placements in all', allp, 'max S heavy', smax, 'row max heavy', rowmax, 'not heavy', nh, 'row', max(rowmax, nh), 'spare', 501954 - max(rowmax, nh))
    return res, allp, smax, max(rowmax, nh)

if __name__ == '__main__':
    print('== theorem (III 61472, 96, 22)')
    res, allp, smax, row = table()
    print('== (iii) III 60176'); r = table(60176, verbose=False); print(r[2], r[3], {L: v[2] for L, v in r[0].items()})
    for name, a in (('V1 118/22', (61472, 118, 22)), ('V2 96/30', (61472, 96, 30)), ('V3 118/30', (61472, 118, 30)),
                    ('V2 60176 96/30', (60176, 96, 30)), ('V3 60176 118/30', (60176, 118, 30))):
        r = table(*a, verbose=False)
        print('==', name, 'max S', r[2], 'row', r[3], 'spare', 501954 - r[3], 'lists above', [L for L, v in r[0].items() if v[2] > 501954],
              {L: (v[1], v[2]) for L, v in r[0].items()})
    print('== V4: rules alone', 393840 + 61472 + 20400 + 30928, 393840 + 60176 + 20400 + 30928)
    print('== V4: S1086 with 112368 for III\\F0:', {L: 393840 + 112368 + v[1] + nb for (L, v), nb in zip(res.items(), N24B)})
    print('== N24 without the two propositions'); r = table(n24=N24B_WITHOUT, verbose=False); print(r[3], 501954 - r[3], {L: r[0][L][2] for L in N24B_WITHOUT})
    print('== N24 as returned'); r = table(n24=N24B_ASRET, verbose=False); print(r[3], 501954 - r[3], {L: r[0][L][2] for L in N24B_ASRET})
    # maxima of each piece alone over all splits of a full union (any level): argument of the referee
    mx = 0; arg = None
    for L in [(4,4,4,2,2),(6,4,2,2,2),(8,2,2,2,2)]:
        from itertools import permutations
        for P in set(permutations(L)):
            for kZ in vecs(6, P):
                kX = tuple(a - b for a, b in zip(P, kZ))
                v = wsum(kX, kZ, 8) + 560
                if v > mx: mx = v; arg = (P, kX, kZ)
    print('largest SX over all splits of a large union', mx, arg)
    my = 0; arg = None
    for L in [(4,4,2,2,2),(6,2,2,2,2)]:
        for P in set(permutations(L)):
            for kZ in vecs(6, P):
                kY = tuple(a - b for a, b in zip(P, kZ))
                v = wsum(kY, kZ, 10) + 90
                if v > my: my = v; arg = (P, kY, kZ)
    print('largest SY over all splits of a full union of fourteen', my, arg)
    print('20400 =', 70 * 136 + 252 * 34 + 136 * 17, ' E =', 2 * (210 * 56 * 15 + 120 * 28 * 6 + 45 * 8 * 1),
          sum(comb(10, (10 + s) // 2) * comb(8, (8 + s) // 2) * comb(6, (6 + s) // 2) for s in (-6, -4, -2, 2, 4, 6)))
