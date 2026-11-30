"""R14a: the pieces of the row (14,2,2) for a multiset B of eighteen elements on Z_n (exact, lib18.bad_at).
For every signing (the half with first sign +, doubled):
  F0 = sum 0; N = bad at some e | n prime to 3; II = bad at some d with v_3(d) = j0; III = bad at some d with v_3(d) > j0.
  T = II, outside F0, three equal class sums;  S1 = II outside F0 with unequal sums (T18's S');  S = S1 outside N;
  W1 = III outside F0;  W = W1 outside N;  NP = N outside F0;  BAD = all bad outside F0."""
import numpy as np
from collections import Counter
import lib18
A18 = lib18.signs(18); SUM18 = A18.sum(axis=1, dtype=np.int64)
def v3(d):
    v = 0
    while d % 3 == 0: d //= 3; v += 1
    return v
def split_level(B, n):
    j = 1
    while n % 3 ** j == 0:
        c = Counter(b % 3 ** j for b in B)
        if len(c) > 1: return j, c
        j += 1
    return None, None
def masks(B, n):
    j0, cl = split_level(B, n)
    Nv = np.zeros(len(A18), dtype=bool); II = Nv.copy(); III = Nv.copy(); LOW = Nv.copy()
    for d in lib18.divisors(n):
        b = lib18.bad_at(B, d, A18); v = v3(d)
        if v == 0: Nv |= b
        elif j0 is None or v < j0: LOW |= b
        elif v == j0: II |= b
        else: III |= b
    return j0, cl, Nv, II, III, LOW
def pieces(B, n):
    j0, cl, Nv, II, III, LOW = masks(B, n)
    assert not (LOW & ~Nv).any()
    F0 = SUM18 == 0
    s = tuple(sorted(cl.values(), reverse=True))
    sums = [A18[:, [k for k in range(18) if B[k] % 3 ** j0 == c]].sum(axis=1, dtype=np.int64) for c in cl]
    eq = (sums[0] == sums[1]) & (sums[1] == sums[2])
    out = dict(split=s, j0=j0)
    out['T'] = 2 * int((II & ~F0 & eq).sum()); out['S1'] = 2 * int((II & ~F0 & ~eq).sum()); out['S'] = 2 * int((II & ~F0 & ~eq & ~Nv).sum())
    out['W1'] = 2 * int((III & ~F0).sum()); out['W'] = 2 * int((III & ~F0 & ~Nv).sum()); out['WnoS'] = 2 * int((III & ~F0 & ~Nv & ~II).sum())
    out['NP'] = 2 * int((Nv & ~F0).sum()); out['BAD'] = 2 * int(((Nv | II | III | LOW) & ~F0).sum())
    return out
def struct(B, n):
    return {q: lib18.classes(B, q) for q in (3, 9, 27, 81, 243, 5, 25, 7, 49, 11, 13) if n % q == 0}
if __name__ == '__main__':
    import sys
    for line in open(sys.argv[1]):
        line = line.strip()
        if not line or line[0] == '#': continue
        n, bs = line.split(':'); n = int(n); B = [int(x) for x in bs.split(',')]
        if lib18.classes(B, 3) != (14, 2, 2) and split_level(B, n)[1] is not None and tuple(sorted(split_level(B, n)[1].values(), reverse=True)) != (14, 2, 2): continue
        p = pieces(B, n); print(n, B, p, 'total with F0:', p['BAD'] + 48620, struct(B, n), flush=True)
