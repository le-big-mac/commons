# Lemma F86 where its two brackets with n' are active: X = (6,2,2) with five pairs in the five classes of 5 (ten equal
# signs bad at 5), Y = (4,2,2), Z = (2,2,2), the levels of Y and of Z below j_X or not, and every multiset of
# residues modulo 5 among 0..R-1 for the elements of Y, with Z in one class of 5 or with its pairs on two classes.
# For each triple count_T asserts the three bounds of Lemma F86 with the actual numbers, 61472, and (my remark)
# |T_C| <= first term + n' * 20 * w_Y where j_Y <= v_Z < j_X ("both brackets active").
import itertools, time
from tri86r import fam, count_T

t0 = time.time()
K, M = 5, 5
n = 3 ** K * M
Z0, Z1 = [0] * 6, [0, 1, 0, 1, 0, 1]
BLOCKS = [((2, 4, 1, 5), Z0, 3), ((4, 5, 1, 2), Z0, 3), ((4, 5, 1, 2), Z1, 3), ((3, 4, 1, 1), Z1, 3),
          ((3, 4, 1, 1), Z0, 2), ((4, 5, 2, 1), Z0, 2), ((4, 5, 2, 1), Z1, 2), ((2, 4, 1, 5), Z1, 2),
          ((4, 5, 2, 3), Z1, 2), ((3, 5, 2, 2), Z1, 2)]
for order, zres, R in BLOCKS:
    fours = list(itertools.combinations_with_replacement(range(R), 4))
    prs = list(itertools.combinations_with_replacement(range(R), 2))
    st = {'triples': 0, 'max T': 0, 'brackets needed': 0, 'largest part of T_C beyond its first term': 0, 'T_C at its bound': 0,
          'both brackets active': 0}
    best = None
    for f in fours:
        for a in range(len(prs)):
            for b in range(a, len(prs)):
                yres = list(f) + list(prs[a]) + list(prs[b])
                X, Y, Z = fam(order[0], order[1], order[2], order[3], K, M, [0, 1, 2, 3, 4], yres, zres)
                r = count_T(X, Y, Z, n)
                assert r['nprime'] == 2
                st['triples'] += 1
                st['both brackets active'] += r['once']
                if r['T'] > st['max T']:
                    st['max T'] = r['T']
                    best = yres
                ex = r['C'] - r['bC1']
                if ex > 0:
                    st['brackets needed'] += 1
                    st['largest part of T_C beyond its first term'] = max(st['largest part of T_C beyond its first term'], ex)
                st['T_C at its bound'] += r['C'] == r['bC1'] + r['t2'] + r['t3']
    print('order (j_X, v_6, a_Y, v_Z) = %s, residues of Z %s, residues of Y among 0..%d: %s; the largest at the residues of Y %s; %d s' % (
        order, zres, R - 1, st, best, time.time() - t0), flush=True)
print('every assertion held; %d s' % (time.time() - t0))
