"""U20: a cross-check of the two exact counters on the multisets that the text names.
Twenty elements: for each multiset, by cnt22.bad_sets (N22's; two halves, candidates by powers modulo a prime, then the whole
integer vector) and by lib18.bad_at (R16a's; all signings at once, candidates by a random integer functional, then the whole
vector): the number of signings of N', the number with at least two minimal divisors (|Exc|), and the table
(|sum|, minimal divisors) -> number of signings.  ASSERTED: the two programs give the same three things.
Twenty-two elements: |N'| by cnt22.nprime and by lib18.bad_at.  ASSERTED: equal.
usage: xcheck.py FILE   (FILE: lines "20 n a1 a2 ..." or "22 n b1 b2 ...")"""
import sys
import numpy as np
from collections import Counter
import cnt22, lib18
def table20_cnt22(A, n):
    M = 20; h1 = (M - 1) // 2; h2 = M - 1 - h1
    divs = cnt22.divisors(n); bs = cnt22.bad_sets(A, n, divs); F0 = bs[1].ravel(); dl = [d for d in divs if d > 1]
    X = np.stack([bs[d].ravel() for d in dl], axis=1); sel = np.nonzero(X.any(axis=1) & ~F0)[0]
    S = cnt22.sign_rows(M, h1, sel >> h2, sel & ((1 << h2) - 1)); out = Counter()
    for t, s in enumerate(sel):
        D = [dl[i] for i in range(len(dl)) if X[s, i]]; mins = tuple(d for d in D if not any(d % x == 0 for x in D if x != d))
        out[(abs(int(S[t].sum())), mins)] += 2
    return out
def table20_lib18(A, n):
    AM = lib18.signs(20); SUM = AM.sum(axis=1, dtype=np.int64); dl = [d for d in lib18.divisors(n) if d > 1]
    X = np.stack([lib18.bad_at(A, d, AM) for d in dl], axis=1); sel = np.nonzero(X.any(axis=1) & (SUM != 0))[0]; out = Counter()
    for s in sel:
        D = [dl[i] for i in range(len(dl)) if X[s, i]]; mins = tuple(d for d in D if not any(d % x == 0 for x in D if x != d))
        out[(abs(int(SUM[s])), mins)] += 2
    return out
def nprime22_lib18(B, n):
    AM = lib18.signs(22); SUM = AM.sum(axis=1, dtype=np.int64); t = np.zeros(len(AM), dtype=bool)
    for d in lib18.divisors(n):
        if d > 1: t |= lib18.bad_at(B, d, AM)
    return 2 * int((t & (SUM != 0)).sum())
for line in open(sys.argv[1]):
    w = line.split()
    if not w or w[0].startswith('#'): continue
    m, n, X = int(w[0]), int(w[1]), [int(x) for x in w[2:]]; assert len(X) == m
    if m == 20:
        a = table20_cnt22(X, n); b = table20_lib18(X, n); assert a == b, (n, X)
        npr = sum(a.values()); exc = sum(v for (s, mins), v in a.items() if len(mins) >= 2)
        print('twenty, n = %d, A = %s: |N\'| = %d, |Exc| = %d by both programs; signings with at least two minimal divisors (|sum|, minimal divisors): %s' % (n, X, npr, exc, sorted((k, v) for k, v in a.items() if len(k[1]) >= 2)), flush=True)
    else:
        a = cnt22.nprime(X, n); b = nprime22_lib18(X, n); assert a == b, (n, X, a, b)
        print('twenty-two, n = %d, B = %s: |N\'| = %d by both programs' % (n, X, a), flush=True)
print('all equal (asserted)')
