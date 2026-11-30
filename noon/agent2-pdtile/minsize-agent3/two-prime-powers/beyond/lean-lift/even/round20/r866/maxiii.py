"""R866, Lemma III866: the function G of the proof for every weak order of the three levels (a_C, a_1, a_2), a level
"last" standing for a class without bad signings outside F_0 as well.
G = sum over the levels v of prod_t (o_t [v = a_t] + zeta_t(v)) - prod_t zeta_t(v), zeta_t(v) = Z_t for v < a_t, z_t for v >= a_t,
with (o, z, Z) = (8, 24, 70) for the class of eight and (2, 8, 20) for the classes of six.  Asserts max G = 4544.
Second part: the same maximum over ALL distributions of the o_t over levels 1..4 with first levels m_t (not only one level
per class), to check the two reduction steps of the proof by brute force."""
import itertools
PAR = [(8, 24, 70), (2, 8, 20), (2, 8, 20)]
def G(a):
    tot = 0
    for v in sorted(set(a)):
        p1 = p2 = 1
        for (o, z, Z), at in zip(PAR, a):
            zeta = Z if v < at else z; p1 *= (o if v == at else 0) + zeta; p2 *= zeta
        tot += p1 - p2
    return tot
vals = {}
for a in itertools.product(range(3), repeat=3):
    ranks = sorted(set(a)); key = tuple(ranks.index(x) for x in a)
    vals[key] = G(key)
for key, g in sorted(vals.items(), key=lambda t: -t[1]): print('ranks of (a_C, a_1, a_2) = %s: G = %d' % (key, g))
assert len(vals) == 13 and max(vals.values()) == 4544
print('weak orders: %d; largest G: %d' % (len(vals), max(vals.values())))
# brute force over distributions: levels 1..4, m_t in 1..4, o_t(v) >= 0 for v >= m_t with sum <= o_t (the class of eight in steps of 2)
L = 4; best = 0; n = 0
def dists(total, m, step):
    lv = list(range(m, L + 1))
    for d in itertools.product(range(0, total + 1, step), repeat=len(lv)):
        if sum(d) <= total: yield dict(zip(lv, d))
for m in itertools.product(range(1, L + 1), repeat=3):
    for dC in dists(8, m[0], 2):
        for d1 in dists(2, m[1], 1):
            for d2 in dists(2, m[2], 1):
                tot = 0
                for v in range(1, L + 1):
                    p1 = p2 = 1
                    for (o, z, Z), mt, d in zip(PAR, m, (dC, d1, d2)):
                        zeta = Z if v < mt else z; p1 *= d.get(v, 0) + zeta; p2 *= zeta
                    tot += p1 - p2
                n += 1; best = max(best, tot)
assert best == 4544
print('brute force over %d choices of first levels and distributions on four levels: largest value %d' % (n, best))
