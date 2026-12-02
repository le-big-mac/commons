r"""Z20b: the check of Statement 4 (Lemma A10) shared by t_a3.py and t_a3d.py, as the statement reads after the reports:
for a signing eta of U with sum != 0 that is bad at 5^k m (k >= 1, m prime to 5; here U lies in one class modulo 5^(i-1),
meets at most four classes modulo 5^i, D = its largest class modulo 5^i):
  if k < i:   eta is bad at m and m > 1                                  (clause (i); referee z20ba's F1: only there)
  if k >= i:  clause (ii) at this k, checked piece by piece: k > i; level k of 5 live for U; ten elements of D; D in one
              of the structures (a), (b), (c) at level k with the signs and the sum; in (c) 7 | m and the six with a single
              element in seven classes modulo some 7^j | m, in one class modulo 7^(j-1); every class V modulo 5^k of U \ D
              of two or four elements with sum 0 and eta|V bad at m;
              and the clause added after the reports (referee z20ba's F4): in (a) the five elements of each group are
              congruent modulo m; in (b) the five pairs have the same two residues modulo m; in (c) the four single
              elements are congruent modulo m.
check4 counts the failures (the callers assert that there are none, except in the control)."""
import numpy as np
from lib3 import *

def v5split(d):
    k = 0
    while d % 5 == 0: d //= 5; k += 1
    return k, d

def struct4(U, e, k, m, i):
    if k <= i: return None
    r = len(U); cl = {}
    for x in range(r): cl.setdefault(U[x] % 5 ** i, []).append(x)
    D = max(cl.values(), key=len)
    if len(D) != 10: return None
    q = 5 ** k; q1 = 5 ** (k - 1)
    grp = {}
    for x in range(r): grp.setdefault(U[x] % q1, set()).add(U[x] % q)
    if not any(len(v) == 5 for v in grp.values()): return None            # level k live
    cls = {}
    for x in range(r):
        if x not in D: cls.setdefault(U[x] % q, []).append(x)
    for v in cls.values():
        if len(v) not in (2, 4) or sum(e[x] for x in v) != 0: return None
        if m > 1 and not bad_vec([U[x] for x in v], [e[x] for x in v], m): return None
    low = {}; high = {}
    for x in D:
        low.setdefault(U[x] % q1, []).append(x); high.setdefault(U[x] % q, []).append(x)
    sizes = sorted((len(v) for v in high.values()), reverse=True); s = sum(e)
    if len(low) == 2 and sorted(len(v) for v in low.values()) == [5, 5] and len(high) == 10:
        v = e[D[0]]
        if all(e[x] == v for x in D) and s == 10 * v and all(len(set(U[x] % m for x in g)) == 1 for g in low.values()): return 'a'
    if len(low) == 1 and sizes == [2, 2, 2, 2, 2]:
        v = e[D[0]]
        if all(e[x] == v for x in D) and s == 10 * v and len(set(tuple(sorted(U[x] % m for x in g)) for g in high.values())) == 1: return 'b'
    if len(low) == 1 and sizes == [6, 1, 1, 1, 1]:
        six = [g for g in high.values() if len(g) == 6][0]; single = [x for x in D if x not in six]
        v = e[single[0]]
        if all(e[x] == v for x in single) and all(e[x] == -v for x in six) and s == -2 * v and m % 7 == 0 and len(set(U[x] % m for x in single)) == 1:
            j = 1
            while m % 7 ** j == 0:
                seven = six + [single[0]]
                if len(set(U[x] % 7 ** j for x in seven)) == 7 and len(set(U[x] % 7 ** (j - 1) for x in seven)) == 1: return 'c'
                j += 1
    return None

def check4(U, n, i, SIG):
    r = len(U); S = SIG[r]
    ds = [d for d in divisors(n) if d > 1]
    bad = {d: S.bad_at(U, d) for d in ds}
    sums = S.sums(); anyb = np.zeros(S.N, dtype=bool); eb = np.zeros(S.N, dtype=bool)
    for d in ds:
        anyb |= bad[d]
        if d % 5: eb |= bad[d]
    Np = anyb & (sums != 0)
    cnt = dict(Np=int(Np.sum()), E=int((Np & eb).sum()), a=0, b=0, c=0, fail=0, one=0, two=0)
    for s in np.flatnonzero(Np):
        e = [1 - 2 * ((int(s) >> x) & 1) for x in range(r)]; kinds = set()
        for d in ds:
            if d % 5 or not bad[d][s]: continue
            k, m = v5split(d)
            if k < i:
                cnt['one'] += 1
                if not (m > 1 and bad[m][s]): cnt['fail'] += 1
                continue
            cnt['two'] += 1
            st = struct4(U, e, k, m, i)
            if st is None: cnt['fail'] += 1
            else: kinds.add(st)
        if not eb[s] and not kinds: cnt['fail'] += 1
        for st in kinds: cnt[st] += 1
    return cnt

def lift(U, n):
    """the same multiset one level of 5 up: all of U in the class 1 modulo 5, its classes modulo 25 are the old classes modulo 5 (so i = 2)"""
    P = 1
    while n % (5 * P) == 0: P *= 5
    q = n // P
    return [crt([5 * (v % P) + 1, v % q], [5 * P, q]) for v in U], 5 * n
