"""A check of kbig.py by another arithmetic: K_same and K_other of one decoration from the definition, in floating point.
For every signing (first sign fixed) and every divisor d of N: Q(zeta_d) with zeta_d = exp(2 pi i/d); it counts as an
integer if it is within 1e-7 of one (the nearest other values are checked to be farther than 1e-3 away).
usage: kfloat.py N b1,b2,..."""
import sys
from fractions import Fraction
import numpy as np
n = int(sys.argv[1]); D = np.array([int(x) for x in sys.argv[2].split(',')]); r = len(D)
divs = [d for d in range(1, n + 1) if n % d == 0]
n2 = 1 << (r - 1); chunk = 1 << min(14, r - 1)
same = other = 0; closest_miss = 1.0
for c0 in range(0, n2, chunk):
    j = np.arange(c0, c0 + chunk, dtype=np.int64)
    E = np.ones((r, chunk)); 
    for i in range(1, r): E[i] = 1 - 2 * ((j >> (i - 1)) & 1)
    vals = []
    for d in divs:
        z = np.exp(2j * np.pi * (D % d) / d) @ E            # Q(zeta_d) for each signing of the chunk
        dist = np.maximum(np.abs(z.imag), np.abs(z.real - np.round(z.real)))
        isint = dist < 1e-7
        if (~isint).any(): closest_miss = min(closest_miss, float(dist[~isint].min()))
        v = np.where(isint, -np.round(z.real), 10**6).astype(np.int64)
        vals.append(v)
    M = np.sort(np.array(vals), axis=0)
    distinct = np.ones_like(M, dtype=bool); distinct[1:] = M[1:] != M[:-1]
    valid = (M != 10**6) & distinct; par = (M - r) % 2 == 0
    same += int((valid & par).sum()); other += int((valid & ~par).sum())
print(f"Z_{n} r = {r}: K_same = {Fraction(same, n2)} = {same / n2:.8f}, K_other = {Fraction(other, n2)} = {other / n2:.8f}; the nearest non-integer value is {closest_miss:.3g} away from an integer")
