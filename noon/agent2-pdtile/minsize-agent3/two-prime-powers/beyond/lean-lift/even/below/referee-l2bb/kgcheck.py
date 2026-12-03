# kgcheck.py -- referee: the two estimates (K) and (G) of part 3.3 as STATED, tried in floating point
# (a sanity look at the ranges and at the monotony, not a proof: the proof is by hand at L1's Statements 4, 2)
# (K): a >= c >= c0, a + c = n >= n0 >= 2 c0:  c_a c_c / c_n  <  K(n0, c0) = sqrt(2 (n0+1) / (pi c0 (n0 - c0)))
# (G): p >= q >= r, p+q+r = m >= m0, q + r >= s0, 3 s0 <= 2 m0:  c_p c_q c_r / c_m <= c_p c_(q+r) / c_m < sqrt(2 / (pi G(m0, s0)))
import math, sys

NMAX = 6100
lc = [0.0] * (NMAX + 1)              # log c_r, c_r = C(r, floor(r/2)) / 2^r
for r in range(1, NMAX + 1):
    lc[r] = math.lgamma(r + 1) - math.lgamma(r // 2 + 1) - math.lgamma(r - r // 2 + 1) - r * math.log(2)


def K(n0, c0):
    assert n0 >= 2 * c0
    return math.sqrt(2 * (n0 + 1) / (math.pi * c0 * (n0 - c0)))


def G(m0, s0):
    assert 3 * s0 <= 2 * m0
    return min(s0 * (m0 - s0), 2 * m0 * m0 / 9) / (m0 + 1)


worst_all = 0.0
for (n0, c0, step, name) in ((602, 202, 2, "(b')"), (602, 201, 2, "(c')"), (603, 201, 2, "(e')"), (601, 201, 2, "(O2')"),
                             (602, 201, 2, "(O5')"), (572, 101, 1, "(f')2a, n = x + y")):
    bound = K(n0, c0)
    worst = (0.0, None); npairs = 0
    for n in range(n0, 3001, step):
        for c in range(c0, n // 2 + 1):
            v = math.exp(lc[n - c] + lc[c] - lc[n])
            npairs += 1
            if v > worst[0]:
                worst = (v, (n, c))
    print('(K) %-18s K(%d,%d) = %.6f; pairs tried (n up to 3000) %d; largest c_a c_c/c_n %.6f at (n, c) = %s; ratio %.6f'
          % (name, n0, c0, bound, npairs, worst[0], worst[1], worst[0] / bound))
    assert worst[0] < bound
    worst_all = max(worst_all, worst[0] / bound)

for (m0, s0, name) in ((602, 202, "(d')"), (602, 201, "(f')1"), (601, 202, "(O3')"), (601, 201, "(O4')")):
    bound = math.sqrt(2 / (math.pi * G(m0, s0)))
    worst = (0.0, None); worst2 = (0.0, None); ntr = 0
    for m in (m0, m0 + 2, m0 + 4, m0 + 20, m0 + 100, 1000 + m0 % 2, 1500 + m0 % 2, 2400 + m0 % 2, 6000 + m0 % 2):
        for r in range(1, m // 3 + 1):
            for q in range(max(r, s0 - r), (m - r) // 2 + 1):
                p = m - q - r
                ntr += 1
                v2 = math.exp(lc[p] + lc[q + r] - lc[m])
                v = math.exp(lc[p] + lc[q] + lc[r] - lc[m])
                assert v <= v2 * (1 + 1e-12)
                if v2 > worst2[0]:
                    worst2 = (v2, (m, p, q, r))
                if v > worst[0]:
                    worst = (v, (m, p, q, r))
    print('(G) %-6s sqrt(2/(pi G(%d,%d))) = %.6f; triples tried %d; largest c_p c_(q+r)/c_m %.6f at %s (ratio %.6f); largest c_p c_q c_r/c_m %.6f at %s'
          % (name, m0, s0, bound, ntr, worst2[0], worst2[1], worst2[0] / bound, worst[0], worst[1]))
    assert worst2[0] < bound
    worst_all = max(worst_all, worst2[0] / bound)
print('RESULT kgcheck (floating point): no value above its estimate; the largest value/estimate is %.6f' % worst_all)
