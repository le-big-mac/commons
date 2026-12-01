"""R1066: the list for Lemma S1066 (c).  B one full group at a level of 5 with the vectors k_X (ten elements), k_Y, k_Z
(six each) such that k_X + k_Y and k_X + k_Z are orders of (4,4,4,2,2), (6,4,2,2,2) or (8,2,2,2,2).
FF = the number of signings eps of B for which (eps|X, -eps|Y) and (eps|X, -eps|Z) both have five equal class sums +-2.
Prints the number of triples of vectors, the largest FF, and the largest FF for each s = k_X + k_Y + k_Z (sorted)."""
import itertools
from math import comb
LISTS = [(4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2)]
ORD = sorted(set(p for L in LISTS for p in itertools.permutations(L)))
def p(k, s):
    return comb(k, (k + s) // 2) if abs(s) <= k and (k + s) % 2 == 0 else 0
def FF(kx, ky, kz):
    tot = 0
    for u in (1, -1):
        for u2 in (1, -1):
            pr = 1
            for c in range(5):
                pr *= sum(p(kx[c], s) * p(ky[c], s - 2 * u) * p(kz[c], s - 2 * u2) for s in range(-kx[c], kx[c] + 1))
                if pr == 0: break
            tot += pr
    return tot
vecs10 = [k for k in itertools.product(range(9), repeat=5) if sum(k) == 10]
n = 0; best = 0; bys = {}; arg = None
for kx in vecs10:
    opts = [tuple(a - b for a, b in zip(o, kx)) for o in ORD if all(a >= b for a, b in zip(o, kx))]
    for ky in opts:
        for kz in opts:
            n += 1; f = FF(kx, ky, kz)
            s = tuple(sorted((a + b + c for a, b, c in zip(kx, ky, kz)), reverse=True))
            if f > bys.get(s, (-1,))[0]: bys[s] = (f, kx, ky, kz)
            if f > best: best, arg = f, (kx, ky, kz)
print('%d triples of vectors (k_X, k_Y, k_Z); the largest FF is %d, at %s' % (n, best, arg))
NB = {(6, 4, 4, 4, 4): 8206, (6, 6, 4, 4, 2): 7714, (8, 4, 4, 4, 2): 7682, (6, 6, 6, 2, 2): 7264, (8, 6, 4, 2, 2): 7234, (8, 8, 2, 2, 2): 6786,
      (10, 4, 4, 2, 2): 7522, (10, 6, 2, 2, 2): 7134, (12, 4, 2, 2, 2): 7242, (14, 2, 2, 2, 2): 7144}      # N22's Lemma N22 (b); 7998 for every other s (its (c))
worst = 0
for s in sorted(bys, key=lambda s: -(bys[s][0] + NB.get(s, 7998))):
    tot = bys[s][0] + 1408 + NB.get(s, 7998); worst = max(worst, tot)
    print('   s = %s (%s): largest FF %d at k_X %s, k_Y %s, k_Z %s; FF + 1408 + NB(s) = %d' % ((s, 'heavy' if s in NB else 'not heavy') + bys[s] + (tot,)))
assert worst <= 11054
assert all(bys[s][0] <= 1000 for s in bys if s not in ((12, 4, 2, 2, 2), (14, 2, 2, 2, 2))) and bys[(12, 4, 2, 2, 2)][0] == 1800 and bys[(14, 2, 2, 2, 2)][0] == 1772
print("ASSERTED: FF <= 1000 for every s but (12,4,2,2,2) (1800) and (14,2,2,2,2) (1772)")
print('%d vectors s occur; ASSERTED: FF + 1408 + NB(s) <= 11054 for every triple (the largest is %d)' % (len(bys), worst))
