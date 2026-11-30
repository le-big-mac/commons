"""R866, ADDED AFTER THE REPORTS (the first referee's change 3 and its E1, E2, E3).
(1) The largest value of F = sum_v [prod_t (o_t(v) + zeta_t(v)) - prod_t zeta_t(v)] over ALL distributions in steps of 1 on L levels:
    for each class a first level m_t in 1..L or 'none' (then o_t = 0 and zeta_t = Z_t everywhere), o_t(v) >= 0 for v >= m_t with
    sum <= obar_t (the wider domain of Step 1: m_t need not be the least level of the support); zeta_t(v) = Z_t for v < m_t, zbar_t after.
    L = 4: 4544.  L = 1: 3200.  L = 2: 4160.  (Remark E2: on L levels = the levels of the three classes lie on at most L exponents.)
(2) By the 3-split of the class of eight (Remark E1): the largest G over the weak orders with the constants of Lemma L8 for that 3-split.
(3) Two classes of eight (Remark E3): 752; equal levels 448; one class without O: 560."""
import itertools
def dists(total, m, L):
    if m is None: yield {}; return
    lv = list(range(m, L + 1))
    for d in itertools.product(range(total + 1), repeat=len(lv)):
        if sum(d) <= total: yield dict(zip(lv, d))
def maxF(par, L):
    best = 0; n = 0; opts = []
    for (o, z, Z) in par:
        o_list = []
        for m in list(range(1, L + 1)) + [None]:
            for d in dists(o, m, L):
                o_list.append(([d.get(v, 0) for v in range(1, L + 1)], [Z if (m is None or v < m) else z for v in range(1, L + 1)]))
        opts.append(o_list)
    for combo in itertools.product(*opts):
        tot = 0
        for v in range(L):
            p1 = p2 = 1
            for (ov, zv) in combo: p1 *= ov[v] + zv[v]; p2 *= zv[v]
            tot += p1 - p2
        n += 1
        if tot > best: best = tot
    return best, n
def G(a, par):
    tot = 0
    for v in sorted(set(x for x in a if x is not None)):
        p1 = p2 = 1
        for (o, z, Z), at in zip(par, a):
            if at is None: zeta = Z; oo = 0
            else: zeta = Z if v < at else z; oo = o if v == at else 0
            p1 *= oo + zeta; p2 *= zeta
        tot += p1 - p2
    return tot
def maxG(par): return max(G(a, par) for a in itertools.product([0, 1, 2, None], repeat=len(par)))
PAR = [(8, 24, 70), (2, 8, 20), (2, 8, 20)]
for L, want in ((1, 3200), (2, 4160), (4, 4544)):
    b, n = maxF(PAR, L); print('L = %d levels: %d choices of first levels and distributions (steps of 1, "none" included): largest F = %d' % (L, n, b)); assert b == want
    assert max(G(a, PAR) for a in itertools.product(list(range(L)) + [None], repeat=3)) == want
print('the same three numbers as the largest G over the weak orders on at most L levels with classes without O allowed (asserted)')
SPL = {'(4,2,2)': (8, 24), '(6,2)': (4, 16), '(5,3)': (8, 6), '(6,1,1) [Lemma L8: O + M <= 8]': (8, 8), '(6,1,1) [with Remark E5]': (8, 0), '(4,3,1)': (6, 0), '(3,3,2)': (6, 4), 'O(C) empty': (0, 0)}
WANT = {'(4,2,2)': 4544, '(6,2)': 4176, '(5,3)': 4432, '(6,1,1) [Lemma L8: O + M <= 8]': 4432, '(6,1,1) [with Remark E5]': 4432, '(4,3,1)': 4304, '(3,3,2)': 4304, 'O(C) empty': 3920}
for k, (o, z) in SPL.items():
    g = maxG([(o, z, 70), (2, 8, 20), (2, 8, 20)]); print('class of eight of 3-split %s: constants (%d, %d): largest G = %d' % (k, o, z, g)); assert g == WANT[k]
P422 = PAR
vals = sorted(set(G(a, P422) for a in itertools.permutations((0, 1, 2))), reverse=True); print('(4,2,2), three different levels: G =', vals); assert vals == [4544, 4464, 4432]
assert max(G(a, P422) for a in itertools.product([0, 1, 2, None], repeat=3) if not (a[0] == 0 and None not in a and len(set(a)) == 3)) == 4464
print('(4,2,2): outside the two orders a_C < a_1 < a_2 and a_C < a_2 < a_1 the largest G is 4464 (asserted)')
E1 = {'|O_C| <= 7': 7 * 400 + 2 * 24 * 20 + 2 * 24 * 8, '|O_1| = 1': 8 * 400 + 1 * 24 * 20 + 2 * 24 * 8, '|O_2| = 1': 8 * 400 + 2 * 24 * 20 + 1 * 24 * 8, 'K_1 of 3-split (3,3)': 8 * 400 + 2 * 24 * 20 + 2 * 24 * 2}
print('the drops of Remark E1:', E1); assert list(E1.values()) == [4144, 4064, 4352, 4256]
P88 = [(8, 24, 70), (8, 24, 70)]
b, n = maxF(P88, 3); print('two classes of eight, 3 levels, %d choices: largest F = %d; equal levels: %d; one class without O: %d' % (n, b, G((0, 0), P88), G((0, None), P88)))
assert b == 752 == maxG(P88) and G((0, 0), P88) == 448 and G((0, None), P88) == 560 and maxF(P88, 1)[0] == 560
print('all asserted')
