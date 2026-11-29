# Referee: what Theorem W leans on, row by row (exact fractions; my own rows).
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/kwall/referee-combination')
from fractions import Fraction as Fr
import mytable as M
KP = M.KP
rs = M.rows('W1', 'D', 'W2')
def Rk(r, g=None, U=None):
    g = r.g if g is None else g; U = r.U if U is None else U
    return r.t1 + U + r.zeta * KP + g * (1 + KP)
print('rows that pass by route P only (R(kappa_p) > kappa_p):', [(r.label, M.fl(Rk(r)), M.fl(r.P)) for r in rs if Rk(r) > KP])
ronly = [r for r in rs if r.P > KP]
print('rows that pass by route R only (P > kappa_p): %d' % len(ronly))
print('   ', [r.label for r in ronly])
print('   largest size among them:', max(max(x for x in r.label) for r in ronly))
needD = [r for r in rs if min(Rk(r, g=r.gp), r.P) > KP]
print('rows that need Lemma D (fail with the product bound, both routes):', [(r.label, M.fl(Rk(r, g=r.gp)), M.fl(r.P)) for r in needD])
# rows that need W1's Theorem 6 or 5 (fail with W3's X^B, product bound AND Lemma D's form with X^B)
rb = M.rows('B', 'D', 'W2')
print('rows that fail with W3\'s X^B in place of W1\'s x (Lemma D\'s form kept):', [(r.label, M.fl(min(Rk(r), r.P))) for r in rb if min(Rk(r), r.P) > KP])
# the row (2,6) with W2's constant instead of U_1*
for r in rs:
    if r.label in [(2, 6)]:
        print('(2,6): R(kappa_p) with U_1* = %s; with 0.0218474 = %s' % (M.fl(Rk(r), 7), M.fl(Rk(r, U=M.UW2), 7)))
# largest y*(n >= 10) with which every row passes: solve for each needing row
import copy
def passes(y10):
    old = M.Y0
    M.Y0 = y10
    rr = M.rows('W1', 'D', 'W2')
    M.Y0 = old
    bad = [r.label for r in rr if min(r.t1 + r.U + r.zeta * KP + r.g * (1 + KP), r.P) > KP]
    return bad
lo, hi = Fr(14671, 10**6), Fr(17, 256)
for _ in range(22):
    mid = (lo + hi) / 2
    if passes(mid): hi = mid
    else: lo = mid
print('all rows pass with y* = %s for n >= 10; with y* = %s these fail: %s' % (M.fl(lo, 6), M.fl(hi, 6), passes(hi)))
# W1's Theorem 6 used only up to K
for K in (8, 10, 12, 14, 16, 18, 20, 22, 30):
    saved = dict(M.XBAR)
    for n in list(M.XBAR):
        if n > K: del M.XBAR[n]
    def XW1(n, flat_tail, XBAR=M.XBAR):
        if n in (2, 4): return Fr(0)
        if n in (6, 8): return Fr(1, 32)
        if n in XBAR: return min(XBAR[n], M.XB(n, flat_tail))
        return M.XB(n, flat_tail)
    keep = M.XW1; M.XW1 = XW1
    rr = M.rows('W1', 'D', 'W2')
    M.XW1 = keep; M.XBAR.clear(); M.XBAR.update(saved)
    bad = [r.label for r in rr if min(r.t1 + r.U + r.zeta * KP + r.g * (1 + KP), r.P) > KP]
    print('W1\'s Theorem 6 used up to n = %2d only (W3\'s X^B beyond): rows not passing: %d %s' % (K, len(bad), bad[:14]))
# U as a single number for the layers with a class of six or more: the largest U° with which every row passes
lo, hi = M.UW2, Fr(3, 100)
def passesU(u):
    bad = []
    for r in rs:
        U = r.U if r.U == M.U1S else u
        if min(r.t1 + U + r.zeta * KP + r.g * (1 + KP), r.phi + U + M.U2B) > KP: bad.append(r.label)
    return bad
for _ in range(40):
    mid = (lo + hi) / 2
    if passesU(mid): hi = mid
    else: lo = mid
print('largest constant for u_A (layers with n1+n2 > 8) with which every row passes at kappa_p: %s; first to fail above it: %s' % (M.fl(lo, 7), passesU(hi)))
