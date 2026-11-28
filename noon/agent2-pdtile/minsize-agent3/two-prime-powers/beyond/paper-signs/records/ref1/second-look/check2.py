# Referee 1, second look: (A) the three new sentences after the proposition on the prime 3;
# (B) the new lemma on the existence of a large pivot set (its statement, and the construction of its proof).
# Definitions from core.py (my own, read from the paper's text); exact integers; all signings.
import sys, time
from collections import Counter
from itertools import combinations_with_replacement, combinations, product
from math import comb
sys.path.insert(0, '/home/agent3/paper2/ref1')
from core import divisors, factor, signs, badmask, occupied, is_live, rank, Dstar, flat, is_pivot

t0 = time.time()

# ---------- (A1) the count over sizes: signings of x + y + z elements with three equal class sums
print('(A1) sign vectors with three equal sums, by sizes (all sign vectors, counted one by one)')
for m in range(3, 8):
    best = 0
    rows = []
    for x in range(1, m):
        for y in range(1, x + 1):
            z = m - x - y
            if z < 1 or z > y:
                continue
            cnt = 0
            for eps in product([1, -1], repeat=m):
                if sum(eps[:x]) == sum(eps[x:x + y]) == sum(eps[x + y:]):
                    cnt += 1
            # the same by the formula sum_v C(x,(x+v)/2) C(y,(y+v)/2) C(z,(z+v)/2)
            f = 0
            for v in range(-m, m + 1):
                if (x + v) % 2 == 0 and (y + v) % 2 == 0 and (z + v) % 2 == 0 and abs(v) <= z:
                    f += comb(x, (x + v) // 2) * comb(y, (y + v) // 2) * comb(z, (z + v) // 2)
            assert f == cnt
            rows.append(((x, y, z), cnt))
            best = max(best, cnt)
    print('  m = %d: %s; largest %d; (3/16) 2^m = %s' % (m, rows, best, 3 * 2 ** m / 16))

# ---------- (A2) the proposition itself for m = 3..6: every multiset on Z_3, Z_9, Z_27 (on Z_27 for m = 5, 6 only
# the multisets that contain 0: adding a constant to all exponents changes neither "bad at d" nor the classes)
print('(A2) signings bad at d, for d in D*(n) with flat pattern 3, m = 3..6')
S = Counter()
best = {}
for n in (3, 9, 27):
    for m in range(3, 7):
        if n == 27 and m >= 5:
            fams = ((0,) + rest for rest in combinations_with_replacement(range(n), m - 1))
            kind = 'containing 0'
        else:
            fams = combinations_with_replacement(range(n), m)
            kind = 'all'
        nf = 0
        for e in fams:
            nf += 1
            for d in Dstar(e, n):
                if flat(e, d) != 3:
                    continue
                i = factor(d)[0][1]
                b = int(badmask(e, d).sum())
                # Case 1 or Case 2 of the proof: is every element in one class modulo 3^(i-1)?
                case = 2 if len(occupied(e, 3, i - 1)) == 1 else 1
                S['m = %d: cases (family, d) with flat pattern 3' % m] += 1
                S['m = %d, Case %d' % (m, case)] += 1
                key = (m, case)
                if key not in best or b > best[key][0]:
                    best[key] = (b, e, n, d)
                if m >= 4 and b * 16 > 3 * 2 ** m:
                    print('FAIL bound for m >= 4', e, n, d, b)
                    S['FAIL'] += 1
        S['families on Z_%d, m = %d (%s)' % (n, m, kind)] += nf
for k in sorted(S):
    print('%9d  %s' % (S[k], k))
for key in sorted(best):
    b, e, n, d = best[key]
    print('  largest number of bad signings for m = %d in Case %d: %d of %d (bound %s) at %r on Z_%d, d = %d'
          % (key[0], key[1], b, 2 ** key[0], 3 * 2 ** key[0] / 16, e, n, d))
print('  the sentence on m = 3: exponents (0,1,2), d = 3: %d of 8 signings are bad at 3'
      % int(badmask((0, 1, 2), 3).sum()))

# ---------- (B) the lemma: a live level i of p has a pivot set with at least (p-1) rank_p(i) elements
print('(B) the new lemma on pivot sets')
S = Counter()


def construct(e, p, i, which):
    """the construction of the proof: one element in every occupied class modulo p^i; for every full class modulo
    p^(i-1) discard the chosen element of one of its subclasses (which = 0: the first subclass, 1: the last,
    2: the chosen elements are the last ones of their classes and the middle subclass is discarded)"""
    M, L = p ** i, p ** (i - 1)
    occM = occupied(e, p, i)
    chosen = {r: (mem[-1] if which == 2 else mem[0]) for r, mem in occM.items()}
    for c in occupied(e, p, i - 1):
        subs = [(c + t * L) % M for t in range(p)]
        if all(s in occM for s in subs):
            drop = subs[0] if which == 0 else subs[-1] if which == 1 else subs[p // 2]
            del chosen[drop]
    return sorted(chosen.values())


def families():
    for n, mhi in [(2, 8), (3, 8), (4, 7), (5, 6), (6, 6), (7, 6), (8, 6), (9, 6), (12, 5), (16, 5), (18, 4),
                   (25, 5), (27, 4), (30, 4), (36, 3), (49, 3)]:
        for m in range(0, mhi + 1):
            for e in combinations_with_replacement(range(n), m):
                yield e, n


for e, n in families():
    m = len(e)
    S['families'] += 1
    for p, vmax in factor(n) if n > 1 else ():
        for i in range(1, vmax + 2):          # also one level beyond the power of p in n
            if not is_live(e, p, i):
                continue
            need = (p - 1) * rank(e, p, i)
            S['live levels (family, p, i)'] += 1
            S['live levels with p = %d, rank %d' % (p, rank(e, p, i))] += 1
            for which in (0, 1, 2):
                J = construct(e, p, i, which)
                S['constructions checked'] += 1
                if not is_pivot(e, p, i, J) or len(J) < need:
                    print('FAIL construction', e, p, i, which, J)
                    S['FAIL'] += 1
            # the statement alone: is there any pivot set with at least `need` elements?  and how large can one be?
            if m <= 7:
                big = max(len(J) for size in range(m + 1) for J in combinations(range(m), size)
                          if is_pivot(e, p, i, J))
                S['levels where all subsets were searched'] += 1
                if big < need:
                    print('FAIL statement', e, p, i)
                    S['FAIL'] += 1
                if big == need:
                    S['levels where the largest pivot set has exactly (p-1) rank elements'] += 1
for k in sorted(S):
    print('%9d  %s' % (S[k], k))
print('seconds: %.0f' % (time.time() - t0))
