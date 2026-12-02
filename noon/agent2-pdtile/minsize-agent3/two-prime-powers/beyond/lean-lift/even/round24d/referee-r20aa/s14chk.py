# Referee r20aa, second look: Lemma S14 (first part) for the six lists.  For A = C u P and A' = C u P' of each multiset
# of twenty-four elements in the files given: if it is one full group at a level of 5 with one of U22's six lists,
# every signing of N' of sum +-14 must be bad only at multiples of 7^(l_A), l_A the first live level of 7.
# All 2^22 signings, every divisor prime to 3 (cnt24.py).
import sys, collections
import numpy as np
from cnt24 import *

SIX = [(6,4,4,4,4), (6,6,4,4,2), (8,4,4,4,2), (6,6,6,2,2), (8,6,4,2,2), (8,8,2,2,2)]
FAILS = []
stat = collections.defaultdict(lambda: [0, 0, 0])   # list -> [multisets A, with signings of sum +-14, signings]

def first_live(M, n, p):
    l = 1
    while n % p ** l == 0:
        groups = {}
        for b in M:
            groups.setdefault(b % p ** (l - 1), set()).add(b % p ** l)
        if any(len(s) == p for s in groups.values()):
            return l
        l += 1
    return None

def level5(B, n):
    i = 1
    while n % 5 ** i == 0:
        cl = classes_mod(B, 5 ** i)
        if len(cl) > 1:
            return i, tuple(sorted([len(c) for c in cl.values()], reverse=True))
        i += 1
    return None, None

seen = set()
for fn in sys.argv[1:]:
    for line in open(fn):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        label, n, els = [x.strip() for x in line.split('|')]
        n = int(n); B = [int(x) % n for x in els.split()]
        j0, cls = three_split(B, n)
        if [len(c) for c in cls] != [20, 2, 2]:
            continue
        C, P, Pp = cls
        for A in (C + P, C + Pp):
            key = (n, tuple(sorted(A)))
            if key in seen:
                continue
            seen.add(key)
            i, lst = level5(A, n)
            if i is None or lst not in SIX:
                continue
            d = nprime_data(A, n)
            sg = 22 - 2 * popcount(d['Np'])
            rows = np.abs(sg) == 14
            k = int(rows.sum())
            stat[lst][0] += 1
            if k == 0:
                continue
            stat[lst][1] += 1; stat[lst][2] += k
            lA = first_live(A, n, 7)
            if lA is None:
                FAILS.append((label, 'sum +-14 and no live level of 7')); print('FAIL', label, 'no live level of 7', flush=True); continue
            for kk, e in enumerate(d['E1']):
                if e % 7 ** lA != 0 and d['D'][rows, kk].any():
                    FAILS.append((label, e)); print('FAIL', label, 'a signing of sum +-14 bad at', e, flush=True)
for lst in SIX:
    print(lst, 'multisets A with this list: %d; with signings of N\' of sum +-14: %d; such signings: %d' % tuple(stat[lst]))
print('RESULT: %d multisets of twenty-two elements with one of the six lists, %d failures' % (sum(v[0] for v in stat.values()), len(FAILS)))
