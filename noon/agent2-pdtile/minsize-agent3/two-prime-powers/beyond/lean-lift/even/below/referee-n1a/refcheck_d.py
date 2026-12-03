# refcheck_d.py -- referee n1a: Lemma N2 (i), (ii), (iii) on EVERY list of p classes of one parity with at most
# RMAX elements (floating point; the tables He, Ho by layers over the sums).  Usage: refcheck_d.py
import math, time
from math import lgamma, log, exp, sqrt
import numpy as np
t0 = time.time()
LN2 = log(2.0)
NEG = float('-inf')


def lc(r):
    return lgamma(r + 1) - lgamma(r // 2 + 1) - lgamma(r - r // 2 + 1) - r * LN2


def run(p, rmax):
    w = p - 1
    U = rmax
    Pv = [None] * (rmax + 1)
    for n in range(1, rmax + 1):
        v = np.zeros(2 * U + 1)
        for x in range(n + 1):
            v[2 * x - n + U] = exp(lgamma(n + 1) - lgamma(x + 1) - lgamma(n - x + 1) - n * LN2)
        Pv[n] = v
    lSe = np.full(rmax + 1, NEG)
    lSo = np.full(rmax + 1, NEG)
    for n in range(1, rmax + 1):
        if n % 2 == 0:
            lSe[n] = log((Pv[n] ** w).sum() - Pv[n][U] ** w)
        else:
            lSo[n] = log((Pv[n] ** w).sum())

    def layers(base):
        cur = base.copy()
        for _ in range(w - 1):
            nxt = np.full(rmax + 1, NEG)
            for n in range(1, rmax + 1):
                if base[n] == NEG:
                    continue
                seg = nxt[n:]
                np.maximum(seg, cur[:rmax + 1 - n] + base[n], out=seg)
            cur = nxt
        return cur / w
    lHe, lHo = layers(lSe), layers(lSo)
    theta = 2.0 ** (-(p - 2)) * sqrt((2 * p - 1) / 3)
    st = dict(n=0, i=0.0, ii=0.0, iicR=0.0, iii=0.0, eq_ii=0)
    arg = {}

    def rec(parts, vec, par):
        if len(parts) == p:
            R = sum(parts)
            h = parts[0]
            s = R - h
            a = float(vec.sum())
            st['n'] += 1
            if par == 0:
                x = a - float(vec[U])
                r1 = x / exp(lc(h) + lHe[s])
                if r1 > st['i']:
                    st['i'] = r1
                    arg['i'] = list(parts)
                r3 = a / (theta * exp(lc(R)))
                if r3 > st['iii']:
                    st['iii'] = r3
                    arg['iii'] = list(parts)
            else:
                r2 = a / exp(lc(h) + lHo[s])
                if r2 > st['ii']:
                    st['ii'] = r2
                    arg['ii'] = list(parts)
                if abs(r2 - 1) < 1e-12:
                    st['eq_ii'] += 1
                r4 = a / exp(lc(R))
                if r4 > st['iicR']:
                    st['iicR'] = r4
                    arg['iicR'] = list(parts)
            return
        n = parts[-1]
        tot = sum(parts)
        left = p - len(parts)
        while n >= 1:
            if tot + n + (left - 1) <= rmax:
                rec(parts + [n], vec * Pv[n], par)
            n -= 2
    for par in (0, 1):
        n = rmax if rmax % 2 == par else rmax - 1
        while n >= 1:
            if n + (p - 1) <= rmax:
                rec([n], Pv[n].copy(), par)
            n -= 2
    print('p = %d, every list of %d classes of one parity with at most %d elements: %d lists; %.1f s' % (p, p, rmax, st['n'], time.time() - t0))
    print('   (i)   largest x / (c_h He(s))        = %.9f at %s' % (st['i'], arg['i']))
    print('   (ii)  largest a / (c_h Ho(s))        = %.9f at %s  (equal to 1 at %d lists)' % (st['ii'], arg['ii'], st['eq_ii']))
    print('   (ii)  largest a / c_R (odd classes)  = %.9f at %s' % (st['iicR'], arg['iicR']))
    print('   (iii) largest a / (theta_p c_R)      = %.9f at %s   (theta_p = %.6f)' % (st['iii'], arg['iii'], theta))


run(5, 100)
run(7, 70)
