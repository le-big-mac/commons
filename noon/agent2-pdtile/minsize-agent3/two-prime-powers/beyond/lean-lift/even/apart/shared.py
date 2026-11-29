"""agent3, 29 November 2026.  The shared family for an odd number of marks: for a set P of odd primes with largest
prime q, the elements x_1, ..., x_(q-1) with x_i = i modulo p for every p in P with p > i and x_i = 0 modulo the
other primes of P (so that each nonzero class of each prime holds exactly one element), and m - (q-1) copies of 0.
For P = {3, 5, 7}: 1, 2, 3, 39, 75, 90 on Z_105, which with one 0 is the multiset of seven elements with the
largest share (7/32, section 17).  Counted with eng2.values_w (all sign patterns; every value checked exactly)."""
from math import prod
from fractions import Fraction as Fr
from eng2 import values_w
from eng import share_bad
def crt(res, mods):
    L = prod(mods); x = 0
    for r, m in zip(res, mods):
        M = L // m; x += r * M * pow(M, -1, m)
    return x % L
def family(P):
    q = max(P); return [crt([i if p > i else 0 for p in P], list(P)) for i in range(1, q)], prod(P)
if __name__ == '__main__':
    from math import sqrt
    cnts = {}
    for P in ((3,), (3, 5), (3, 5, 7), (3, 5, 7, 11), (3, 5, 7, 11, 13)):
        D, L = family(P); m = {}
        for b in D: m[b] = m.get(b, 0) + 1
        c, r = values_w(m, L); cnts[P] = (c, r)
        print(P, 'L =', L, 'elements', D)
    for mm in (5, 7, 9, 11, 13, 15, 17, 21, 41, 101):
        print('m = %3d' % mm, ' '.join('%s=%.5f' % (share_bad(c, r, mm), float(share_bad(c, r, mm)) * sqrt(mm)) if mm >= r else '-' for P, (c, r) in cnts.items()))
    # the third text's multiset of ten elements on Z_45
    D = [2, 9, 15, 18, 20, 21, 22, 31, 33, 39]; m = {}
    for b in D: m[b] = m.get(b, 0) + 1
    c, r = values_w(m, 45); print('ten elements on Z_45: bad share', Fr(c.get(0, 0), 2 ** r), '(the text: 73/256)')
