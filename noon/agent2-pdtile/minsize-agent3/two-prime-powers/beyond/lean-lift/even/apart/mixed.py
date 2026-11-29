"""agent3, 29 November 2026.  Partly shared families for an odd number of marks: the single elements of 3, 5 and 7
are DIFFERENT elements (twelve of them), while 11 and 13 use these same twelve as their single elements.
Counted with eng.values (all sign patterns of the decoration, exact reduction modulo every cyclotomic polynomial)
for moduli up to 1155 and with eng2.values_w (a numeric filter, then every candidate checked exactly) beyond."""
import sys
from math import prod
from fractions import Fraction as Fr
from eng import values, share_bad
from eng2 import values_w
from shared import crt, family
def mixed(zero11, with11=True, with13=True):
    # twelve single elements: residues modulo 3, 5, 7
    res357 = [(1, 0, 0), (2, 0, 0)] + [(0, k, 0) for k in range(1, 5)] + [(0, 0, k) for k in range(1, 7)]
    mods = [3, 5, 7] + ([11] if with11 else []) + ([13] if with13 else [])
    D = []; c11 = 0
    for i, r in enumerate(res357):
        rr = list(r)
        if with11:
            if i in zero11: rr.append(0)
            else: c11 += 1; rr.append(c11)
        if with13: rr.append(i + 1)
        D.append(crt(rr, mods))
    return D, prod(mods)
if __name__ == '__main__':
    which = sys.argv[1]
    cases = {'u357': dict(zero11=(), with11=False, with13=False),
             'm13': dict(zero11=(), with11=False, with13=True),
             'm11a': dict(zero11=(0, 1), with11=True, with13=False),
             'full_a': dict(zero11=(0, 1), with11=True, with13=True),
             'full_b': dict(zero11=(2, 3), with11=True, with13=True),
             'full_c': dict(zero11=(0, 2), with11=True, with13=True),
             'full_d': dict(zero11=(6, 7), with11=True, with13=True),
             'full_e': dict(zero11=(0, 6), with11=True, with13=True),
             'full_f': dict(zero11=(2, 6), with11=True, with13=True)}
    D, L = mixed(**cases[which])
    if L <= 1155: c, r = values(D, L)
    else:
        mult = {}
        for b in D: mult[b] = mult.get(b, 0) + 1
        c, r = values_w(mult, L)
    print(which, 'L =', L, 'elements', D, 'values', dict(sorted(c.items())), flush=True)
    for m in (13, 15, 17, 19, 21, 23, 25):
        s = share_bad(c, r, m)
        print('  m = %d: %s = %d/2^%d' % (m, s, s * 2 ** m, m), flush=True)
