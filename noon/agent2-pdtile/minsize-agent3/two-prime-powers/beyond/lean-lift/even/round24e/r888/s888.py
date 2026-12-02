"""Role R888.  The table of Lemma S888 (d): for every heavy list L of twenty-four elements at a level i of 5 and every
way k (3 x 5, rows X_1, X_2, X_3 of sum 8, columns of sum L) in which the three classes of eight lie in the five classes
modulo 5^i, the bound W(L, k) for |S'| that the lemma proves, and the assertion W(L, k) + N24b(L) <= 48544
(48544 = 501954 - 396162 - 57248).
Kinds of a union A = X_j u X_l with the sizes s = k_j + k_l:
  'L'  s is a permutation of (4,4,4,2,2), (6,4,2,2,2), (8,2,2,2,2): large at level i; N_5 = five equal sums +-2; <= 8 others
  'I'  A lies in one class modulo 5^i (only for (16,2,2,2,2)):       |N'| <= 136, half of it with a given part
  'O'  every other:  A is not large, |N'| <= 96, half of it with a given part  (96 = NO; the variant R888_NO=118 is the form without Remark N16')
Bound for the pairs (eta, eta') in N'(A_jl) x N'(A_jm) with one part on X_j  (P_j):
  (L,L): Q + 8*min(a' + 8, 68) + 8*a    Q = pairs inside N_5 x N_5 (formula), a, a' = most signings of N_5 with a given part on X_j
  (L,O): min(96*(a + 8), 48*(|N_5| + 8));  (L,I): min(136*(a + 8), 68*(|N_5| + 8));  (O,O): 96*48;  (O,I): 96*68 (= 136*48)
Nothing is counted over signings here except in the self-check (--check), which recounts a and Q on some k by going
through all signings of the classes by their class sums in another way (direct enumeration of sign vectors of X_j)."""
import sys, os, itertools
from math import comb
from functools import lru_cache
HEAVY = [((6,6,4,4,4),30928), ((8,4,4,4,4),30784), ((10,4,4,4,2),29800), ((6,6,6,4,2),29056), ((8,6,4,4,2),28936),
         ((12,4,4,2,2),28552), ((10,6,4,2,2),28216), ((14,4,2,2,2),27616), ((16,2,2,2,2),26984), ((8,6,6,2,2),27256),
         ((8,8,4,2,2),27144), ((12,6,2,2,2),27096), ((10,8,2,2,2),26696)]
assert len(HEAVY) == 13 and all(sum(L) == 24 for L, v in HEAVY)
ROOM = 501954 - 396162 - 57248
NO = int(os.environ.get('R888_NO', '96'))      # the bound for |N'| of a union of sixteen that is not large: 96 (118 without Remark N16')
HO = NO // 2
assert ROOM == 48544
LARGE = {(4,4,4,2,2): 128, (6,4,2,2,2): 120, (8,2,2,2,2): 112}
def p(k, s):
    if abs(s) > k or (k + s) % 2: return 0
    return comb(k, (k + s) // 2)
assert all(2 * __import__('math').prod(p(x, 2) for x in s) == v for s, v in LARGE.items())
def comps(total, caps):
    if len(caps) == 1:
        if total <= caps[0]: yield (total,)
        return
    for x in range(min(total, caps[0]) + 1):
        for rest in comps(total - x, caps[1:]): yield (x,) + rest
def kind(s):
    if tuple(sorted(s, reverse=True)) in LARGE: return 'L'
    if sorted(s)[3] == 0: return 'I'
    return 'O'
@lru_cache(maxsize=None)
def amax(kj, kl):
    """most signings of N_5(X_j u X_l) (five equal sums 2u) with one given part on X_j: max over the class sums sig of the part"""
    best = 0
    for sig in itertools.product(*[range(-x, x + 1, 2) for x in kj]):
        v = 0
        for u in (1, -1):
            t = 1
            for c in range(5): t *= p(kl[c], 2 * u - sig[c])
            v += t
        best = max(best, v)
    return best
@lru_cache(maxsize=None)
def Q(kj, kl, km):
    """pairs (eta, eta') of N_5(X_j u X_l) x N_5(X_j u X_m) with one part on X_j = signings eps of B with, for some u, u',
    on every class c: sum on X_l = sum on X_j - 2u, sum on X_m = sum on X_j - 2u'"""
    tot = 0
    for u in (1, -1):
        for u2 in (1, -1):
            t = 1
            for c in range(5):
                t *= sum(p(kj[c], s) * p(kl[c], s - 2 * u) * p(km[c], s - 2 * u2) for s in range(-kj[c], kj[c] + 1, 2))
            tot += t
    return tot
def Pbound(kj, kl, km):
    s1 = tuple(a + b for a, b in zip(kj, kl)); s2 = tuple(a + b for a, b in zip(kj, km)); t1, t2 = kind(s1), kind(s2)
    if t1 != 'L' and t2 == 'L': kl, km, s1, s2, t1, t2 = km, kl, s2, s1, t2, t1
    if t1 == 'L' and t2 == 'L':
        return Q(kj, kl, km) + 8 * min(amax(kj, km) + 8, 68) + 8 * amax(kj, kl), 'LL'
    if t1 == 'L':
        n5 = LARGE[tuple(sorted(s1, reverse=True))]; a = amax(kj, kl)
        if t2 == 'O': return min(NO * (a + 8), HO * (n5 + 8)), 'LO'
        return min(136 * (a + 8), 68 * (n5 + 8)), 'LI'
    if t1 == 'I' and t2 == 'I': raise AssertionError('two unions inside one class')
    if t1 == 'I' or t2 == 'I': return NO * 68, 'OI'
    return NO * HO, 'OO'
def run():
    worst_all = 0; nk_all = 0
    print('list | N24 (b) | room for S\' | ways k | ways with a large union | largest W | W + N24 (b) | 396162 + 57248 + W + N24 (b) | to spare | where (rows X_1, X_2, X_3; kinds of A_12, A_13, A_23)')
    for L, nb in HEAVY:
        best = (-1, None); nk = 0; nlarge = 0; bestlarge = (-1, None)
        for k1 in comps(8, L):
            r1 = tuple(a - b for a, b in zip(L, k1))
            for k2 in comps(8, r1):
                k3 = tuple(a - b for a, b in zip(r1, k2)); assert sum(k3) == 8
                nk += 1
                ks = (k1, k2, k3)
                kinds = (kind(tuple(a + b for a, b in zip(k1, k2))), kind(tuple(a + b for a, b in zip(k1, k3))), kind(tuple(a + b for a, b in zip(k2, k3))))
                W = Pbound(k1, k2, k3)[0] + Pbound(k2, k1, k3)[0] + Pbound(k3, k1, k2)[0]
                if 'L' not in kinds and 'I' not in kinds: assert W == 3 * NO * HO
                else:
                    nlarge += 1
                    if W > bestlarge[0]: bestlarge = (W, (ks, kinds))
                assert NO != 96 or W + nb <= ROOM, (L, ks, W)
                if W > best[0]: best = (W, (ks, kinds))
        W = best[0]; nk_all += nk; worst_all = max(worst_all, 396162 + 57248 + W + nb)
        print(f'{L} | {nb} | {ROOM - nb} | {nk} | {nlarge} | {W} | {W + nb} | {396162 + 57248 + W + nb} | {501954 - (396162 + 57248 + W + nb)} | {best[1]}')
        print(f'    with a large union or a union inside one class: largest W {bestlarge[0]} at {bestlarge[1]}')
    print('ways k in all:', nk_all, ' largest sum over the heavy lists:', worst_all, (' ASSERTED for every list and every k: W + N24 (b) <= 48544' if NO == 96 else f' VARIANT with {NO} for 96: nothing asserted against 48544; a negative number in the column "to spare" is a list that this variant does not close'))
    print('not heavy (H24: 17440): with the Rules\' 27744 for S\': 396162 + 57248 + 27744 + 17440 =', 396162 + 57248 + 27744 + 17440, '; with 3 *', NO, '*', HO, '=', 3 * NO * HO, 'for S\' (Lemma S888; s888g.py):', 396162 + 57248 + 3 * NO * HO + 17440)
    print('every multiset: 396162 + 57248 +', 3 * NO * HO, '+ 30928 =', 396162 + 57248 + 3 * NO * HO + 30928, ' against 501954:', 501954 - (396162 + 57248 + 3 * NO * HO + 30928))
def check():
    """a and Q recounted by going through the sign vectors"""
    import random
    random.seed(5); done = 0
    def signs(k): return list(itertools.product((1, -1), repeat=k))
    for L, nb in HEAVY:
        allk = []
        for k1 in comps(8, L):
            r1 = tuple(a - b for a, b in zip(L, k1))
            for k2 in comps(8, r1): allk.append((k1, k2, tuple(a - b for a, b in zip(r1, k2))))
        for k1, k2, k3 in random.sample(allk, 6):
            # class sums of every signing of X_j as tuples with multiplicity
            def sums(k):
                d = {}
                for sig in itertools.product(*[range(-x, x + 1, 2) for x in k]):
                    w = 1
                    for c in range(5): w *= p(k[c], sig[c])
                    d[sig] = w
                return d
            S1, S2, S3 = sums(k1), sums(k2), sums(k3); assert sum(S1.values()) == 256
            q = 0
            for a, wa in S1.items():
                n2 = sum(wb for b, wb in S2.items() if any(all(a[c] - b[c] == 2 * u for c in range(5)) for u in (1, -1)))
                n3 = sum(wb for b, wb in S3.items() if any(all(a[c] - b[c] == 2 * u for c in range(5)) for u in (1, -1)))
                q += wa * n2 * n3
            assert q == Q(k1, k2, k3), (k1, k2, k3, q, Q(k1, k2, k3))
            am = max(sum(wb for b, wb in S2.items() if any(all(a[c] - b[c] == 2 * u for c in range(5)) for u in (1, -1))) for a in S1)
            assert am == amax(k1, k2)
            done += 1
    print('self-check: Q and a recounted on', done, 'ways k (six for each list, drawn with seed 5): equal, asserted')
if __name__ == '__main__':
    run()
    if '--check' in sys.argv: check()
