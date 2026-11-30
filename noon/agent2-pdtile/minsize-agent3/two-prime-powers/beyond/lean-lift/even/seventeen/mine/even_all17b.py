"""agent3, 29 November 2026.  After even_all17.py (no kind of multiset with 17394 has a parity pattern whose twist of
the bad set misses the bad set; the least overlap is 8): the same for the multisets with 17392 of T17's Corollary 5,
if it stands.  Its three kinds, with conditions (i) to (iv), (vii), (viii) as before (U, S5, S7, Z5, z):
(alpha) the class of five of 13 holds both elements of U (then two of the six signings at 3.5.11 are among the 20 of 13);
(beta)  as for 17394, but no level of 17 is live: the two signings with seventeen equal signs are not bad;
(gamma) a level of 17 is live and 13 has two classes of three (eleven single elements): its signings are "the eleven
        have one sign v and each class of three adds up to v" (18), and the elements of U do not lie one in each class.
For every kind: the bad set as sign vectors, its size (it must be 17392), and by a Walsh transform the least overlap
|Bad meet chi.Bad| over the parity patterns chi other than the two constant ones.  A lift to an even modulus by chi has
2*|Bad| - overlap bad signings.  usage: even_all17b.py"""
import sys, time
from itertools import product, combinations
from collections import Counter
import numpy as np
from even_all17 import M, Z5, U, S5, S7, code, wht, least_overlap
def one_sign_rest_sum(out, fixed):
    free = [i for i in range(M) if i not in fixed]; k = len(free)
    for v in (1, -1):
        for minus in combinations(range(k), (k - v) // 2):
            eps = [v if i in fixed else 1 for i in range(M)]
            for j in minus: eps[free[j]] = -1
            out.add(code(eps))
def base(z):
    """the sets that do not depend on 13 and 17"""
    out = set(); S11 = [i for i in range(M) if i not in U + S5 + [z]]
    for fixed in (U, S5, S7, S11): one_sign_rest_sum(out, fixed)
    assert len(out) == 12870 + 3432 + 924 + 70
    for w, v7, s in product((1, -1), repeat=3):
        t = s + w + v7
        for sg in product((1, -1), repeat=5):
            if sum(sg) == t:
                eps = [0] * M
                for i in U: eps[i] = w
                for i in S7: eps[i] = v7
                for i in S5: eps[i] = s
                for i, x in zip(Z5, sg): eps[i] = x
                out.add(code(eps))
    for w, v11, s in product((1, -1), repeat=3):
        t = s + w + v11
        if t in (1, -1):
            eps = [0] * M
            for i in U: eps[i] = w
            for i in S11: eps[i] = v11
            for i in S5: eps[i] = s
            eps[z] = t; out.add(code(eps))
    assert len(out) == 12870 + 3432 + 924 + 70 + 70 + 6
    return out
CONST = {code([1] * M), code([-1] * M)}
def classes(z):
    return [[z], [i for i in Z5 if i != z], [i for i in S7 if i != z], U, S5]
def subsets_by_kind(z, size, forbid_both_U=None):
    """one representative of each orbit of subsets of the given size: how many from z, the rest of Z5, the rest of S7, U, S5"""
    cl = classes(z); reps = []
    for comp in product(*[range(len(c) + 1) for c in cl]):
        if sum(comp) == size:
            reps.append((comp, [x for c, n in zip(cl, comp) for x in c[:n]]))
    return reps
res = []; t0 = time.time()
for z in (0, 11):
    B0 = base(z)
    # (alpha) and (beta): one class of five at 13
    for comp, T13 in subsets_by_kind(z, 5):
        s13 = set(); one_sign_rest_sum(s13, [i for i in range(M) if i not in T13]); assert len(s13) == 20
        bothU = comp[3] == 2
        if bothU:
            bad = B0 | s13 | CONST; res.append(('alpha', len(bad), z, comp, None) + least_overlap(np.array(sorted(bad), dtype=np.int64)))
        else:
            bad = B0 | s13; res.append(('beta', len(bad), z, comp, None) + least_overlap(np.array(sorted(bad), dtype=np.int64)))
    # (gamma): two classes of three at 13, a level of 17 live
    seen = set()
    for compA, A in subsets_by_kind(z, 3):
        restpool = [i for i in range(M) if i not in A]
        for Bc in combinations(restpool, 3):
            cl = classes(z); compB = tuple(sum(1 for x in Bc if x in c) for c in cl)
            # canonical form of the unordered pair of classes of three under the symmetries: by the two compositions and the composition of what is left
            key = (z, tuple(sorted([compA, compB])))
            if key in seen: continue
            # the pair (A, Bc) is a representative only if B takes the FIRST free elements of each class after A
            want = []
            for c, na, nb in zip(cl, compA, compB): want += c[na:na + nb]
            if sorted(want) != sorted(Bc): continue
            seen.add(key)
            s13 = set(); S13 = [i for i in range(M) if i not in A and i not in Bc]
            for v in (1, -1):
                for sa in product((1, -1), repeat=3):
                    if sum(sa) != v: continue
                    for sb in product((1, -1), repeat=3):
                        if sum(sb) != v: continue
                        eps = [v] * M
                        for i, x in zip(A, sa): eps[i] = x
                        for i, x in zip(Bc, sb): eps[i] = x
                        s13.add(code(eps))
            assert len(s13) == 18
            bad = B0 | s13 | CONST
            res.append(('gamma', len(bad), z, compA, compB) + least_overlap(np.array(sorted(bad), dtype=np.int64)))
print('kinds: %d; %.0f s' % (len(res), time.time() - t0))
for name in ('alpha', 'beta', 'gamma'):
    rs = [r for r in res if r[0] == name]
    print('%s: %d kinds; by the number of bad signings: %s' % (name, len(rs), sorted(Counter(r[1] for r in rs).items())))
    r92 = [r for r in rs if r[1] == 17392]
    print('   those with 17392: %d; by their least overlap (overlap: kinds): %s' % (len(r92), sorted(Counter(r[5] for r in r92).items())))
    for r in sorted(r92, key=lambda r: r[5])[:4]:
        k = r[6]; chi = ''.join('-' if (k >> i) & 1 else '+' for i in range(M))
        print('      least overlap %d (for %d patterns): z = %d, compositions %s %s; a pattern: %s; a lift would have %d' % (r[5], r[7], r[2], r[3], r[4], chi, 2 * r[1] - r[5]))
best = max(2 * r[1] - r[5] for r in res)
print('the largest 2*|Bad| - overlap over these kinds: %d (twice 17394 is %d; the kinds with 17394 give at most %d)' % (best, 2 * 17394, 2 * 17394 - 8))
