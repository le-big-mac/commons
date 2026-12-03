# Forms again the numbers of the sentences added after the second looks.  All of it written here from the definitions.
import re, sys, time
from math import comb
from fractions import Fraction as Fr
from itertools import combinations_with_replacement, product
import numpy as np
E = '/home/agent3/lean/lift-check/even/'
t0 = time.time()

# ---------- 1. T24's NP and NU, the quotients ----------
with open(E + 'round24e/t24/result.final.md', encoding='utf-8') as f:
    t24 = re.sub(r'\s+', ' ', f.read())
m = re.search(r'\*\*NP\(r\)\*\* = ([0-9, ]+) for r = 2, 4, …, 24', t24)
NP = [int(x) for x in m.group(1).split(',')]
m = re.search(r'\*\*NU\(r\)\*\* = ([0-9, ]+) for r = 1, 3, …, 23', t24)
NU = [int(x) for x in m.group(1).split(',')]
print('1. NP(2..24) =', NP, len(NP), 'all even:', all(x % 2 == 0 for x in NP))
print('   NU(1..23) =', NU, len(NU), 'all even:', all(x % 2 == 0 for x in NU))
c = Fr(46355, 10 ** 7)
qf, qe = [], []
for i, r in enumerate(range(2, 25, 2)):
    fl = (c * 2 ** r).numerator // (c * 2 ** r).denominator
    ev = 2 * ((c * 2 ** (r - 1)).numerator // (c * 2 ** (r - 1)).denominator)
    line = 'r=%2d NP=%6d floor=%6d even=%6d' % (r, NP[i], fl, ev)
    assert NP[i] <= ev
    if NP[i] > 0:
        a, b = float(c * 2 ** r / NP[i]), ev / NP[i]
        qf.append(a); qe.append(b)
        line += '  0.0046355*2^r/NP=%.4f  even/NP=%.4f  NP<even: %s' % (a, b, NP[i] < ev)
    print('   ' + line)
print('   quotients of 0.0046355*2^r for r=10..24: %.4f to %.4f ; of the even number: %.4f to %.4f' % (min(qf), max(qf), min(qe), max(qe)))
for mm in range(26, 40, 2):
    fl = (c * 2 ** mm).numerator // (c * 2 ** mm).denominator
    ev = 2 * ((c * 2 ** (mm - 1)).numerator // (c * 2 ** (mm - 1)).denominator)
    print('   m=%d floor=%d even=%d share=%.5f' % (mm, fl, ev, ev / comb(mm, mm // 2)))

# ---------- 2. thresholds of Corollary J5 with several constants ----------
def h0(mm, K):
    ok = [h for h in range(1, mm + 1) if K * K * Fr(comb(h, h // 2), 2 ** h) ** 2 * mm < 1]
    assert ok == list(range(ok[0], mm + 1))
    return ok[0]
print('2. thresholds h0(m), m = 26..38')
for K in ['1.182175', '1.186869', '1.182713', '1.182185', '1.18288', '1.182881', '1.188039']:
    print('   constant %s: %s' % (K, [(mm, h0(mm, Fr(K)), mm - h0(mm, Fr(K))) for mm in range(26, 40, 2)]))
print('   1.182175^2*c_27^2*32 = %.6f' % float(Fr('1.182175') ** 2 * Fr(comb(27, 13), 2 ** 27) ** 2 * 32))

# ---------- 3. decorations of r <= 3 elements: values of the parity of r other than v_1 ----------
# A value at an L-th root of unity is a value at a primitive d-th root for one d | L, and there it depends on the
# residues modulo d only.  So: every odd d, every tuple of r residues modulo d, every signing (first sign +, the
# negated signing has the negated values), zeta = exp(2 pi i/d): is eta.zeta^x an integer of the parity of r, and is
# it then the sum of the signs (that is, v = v_1)?
TOL = 1e-7
DMAX = 199
viol = {1: 0, 2: 0, 3: 0}
other = {1: 0, 2: 0, 3: 0}
ntup = {1: 0, 2: 0, 3: 0}
for d in range(1, DMAX + 1, 2):
    w = np.exp(2j * np.pi * np.arange(d) / d)
    # r = 1
    Q = w
    isint = (np.abs(Q.imag) < TOL) & (np.abs(Q.real - np.round(Q.real)) < TOL)
    v = np.round(Q.real).astype(np.int64)
    viol[1] += int(np.sum(isint & (v % 2 == 1) & (v != 1)))
    other[1] += int(np.sum(isint & (v % 2 == 0)))
    ntup[1] += d
    for s2 in (1, -1):
        Q = w[:, None] + s2 * w[None, :]
        isint = (np.abs(Q.imag) < TOL) & (np.abs(Q.real - np.round(Q.real)) < TOL)
        v = np.round(Q.real).astype(np.int64)
        viol[2] += int(np.sum(isint & (v % 2 == 0) & (v != 1 + s2)))
        other[2] += int(np.sum(isint & (v % 2 != 0)))
        ntup[2] += d * d
        for s3 in (1, -1):
            Q3 = Q[:, :, None] + s3 * w[None, None, :]
            isint = (np.abs(Q3.imag) < TOL) & (np.abs(Q3.real - np.round(Q3.real)) < TOL)
            v = np.round(Q3.real).astype(np.int64)
            viol[3] += int(np.sum(isint & (v % 2 != 0) & (v != 1 + s2 + s3)))
            other[3] += int(np.sum(isint & (v % 2 == 0)))
            ntup[3] += d ** 3
            del Q3, isint, v
print('3. every odd d up to %d, every tuple of r residues modulo d, signings with first sign +:' % DMAX)
for r in (1, 2, 3):
    print('   r = %d: tuples with signings %d ; integer value of the parity of r other than the sum of the signs: %d ; integer values of the other parity: %d' % (r, ntup[r], viol[r], other[r]))
print('   %.0f s' % (time.time() - t0))
# the author's 40 moduli: the numbers of multisets
mods = list(range(1, 64, 2)) + [75, 81, 99, 105, 125, 135, 147, 175]
print('   the 40 moduli: %d ; all odd and at most 175: %s ; multisets of 1, 2, 3 elements: %d, %d, %d' % (len(mods), all(x % 2 == 1 and x <= 175 for x in mods), sum(mods), sum(L * (L + 1) // 2 for L in mods), sum(L * (L + 1) * (L + 2) // 6 for L in mods)))
# a direct listing of multisets on Z_L, every signing, every L-th root, for small L (checks the reduction above)
def vals(D, eta, L, w):
    out = set()
    for k in range(L):
        q = sum(e * w[(k * b) % L] for e, b in zip(eta, D))
        if abs(q.imag) < TOL and abs(q.real - round(q.real)) < TOL:
            out.add(-int(round(q.real)))
    return out
def has_same_parity_value(D, L, w):
    r = len(D)
    for eta in product((1, -1), repeat=r):
        v1 = -sum(eta)
        if any((v - r) % 2 == 0 and v != v1 for v in vals(D, eta, L, w)):
            return True
    return False
tot = {1: [0, 0], 2: [0, 0], 3: [0, 0]}
for L in range(1, 28, 2):
    w = [complex(np.exp(2j * np.pi * k / L)) for k in range(L)]
    for r in (1, 2, 3):
        for D in combinations_with_replacement(range(L), r):
            tot[r][0] += 1
            tot[r][1] += has_same_parity_value(D, L, w)
print('   direct listing, every odd L up to 27: (multisets, with such a value) for r = 1, 2, 3:', tot)
L = 15
w = [complex(np.exp(2j * np.pi * k / L)) for k in range(L)]
n4 = 0; hit = 0; among = None
for D in combinations_with_replacement(range(L), 4):
    n4 += 1
    hsv = has_same_parity_value(D, L, w)
    hit += hsv
    if D == (5, 5, 10, 10):
        among = hsv
print('   r = 4 on Z_15: %d of %d multisets have a value of the parity of r other than v_1 ; 5,5,10,10 among them: %s' % (hit, n4, among))
w3 = [complex(np.exp(2j * np.pi * k / 3)) for k in range(3)]
print('   1, 2 on Z_3, two plus signs: values', sorted(vals((1, 2), (1, 1), 3, w3)), ' v_1 = -2')
print('   0,0,0,5,10 and six 0 beside 5,5,10,10 on Z_15 are not of the new sentences; not counted here')
print('   %.0f s' % (time.time() - t0))

# ---------- 4. the decoration of 28 elements on Z_175 and the ratios of part 0 item 5 ----------
def crt(a, pa, b, pb):
    return next(t for t in range(pa * pb) if t % pa == a and t % pb == b)
El = [crt(t, 25, 0, 7) for t in range(1, 5)] + [crt(5 * t, 25, 0, 7) for t in range(1, 5)] + [crt(0, 25, u, 7) for u in range(1, 7)]
print('4. the fourteen elements (each twice):', El)
k = len(El)
divs = [1, 5, 7, 25, 35, 175]
cnt = {}
same_total = 0
wsum = 0
CH = 3 ** 7
idx7 = np.array(list(product((-2, 0, 2), repeat=7)), dtype=np.int64)        # (2187, 7)
wt7 = np.prod(np.where(idx7 == 0, 2, 1), axis=1).astype(np.int64)
Z = [np.exp(2j * np.pi * (np.array(El) % d) / d) for d in divs]
for a in range(CH):
    S = np.concatenate([np.repeat(idx7[a][None, :], CH, axis=0), idx7], axis=1)   # (2187, 14)
    W = wt7[a] * wt7
    wsum += int(W.sum())
    isint, val = [], []
    for j, d in enumerate(divs):
        Q = S @ Z[j]
        ii = (np.abs(Q.imag) < 1e-6) & (np.abs(Q.real - np.round(Q.real)) < 1e-6)
        isint.append(ii)
        val.append(-np.round(Q.real).astype(np.int64))
    assert isint[0].all()
    for j in range(1, len(divs)):
        new = isint[j] & (val[j] != val[0])
        for i in range(1, j):
            new &= ~(isint[i] & (val[i] == val[j]))
        vv = val[j][new]
        ww = W[new]
        for v in np.unique(vv):
            s = int(ww[vv == v].sum())
            cnt[int(v)] = cnt.get(int(v), 0) + s
            if int(v) % 2 == 0:
                same_total += s
assert wsum == 2 ** 28
k1 = Fr(same_total, 2 ** 28)
print('   K_same - 1 = %s = %.10f ; /0.009271 = %.6f ; all values even: %s ; number of different values: %d' % (k1, float(k1), float(k1 / Fr(9271, 10 ** 6)), all(v % 2 == 0 for v in cnt), len(cnt)))
print('   counts of values:', sorted(cnt.items()))
def ratio(h):
    Np = sum(cv * comb(h, (h + v) // 2) for v, cv in cnt.items() if abs(v) <= h and (h + v) % 2 == 0)
    return Fr(Np * 10 ** 6, 9271 * comb(h, h // 2) * 2 ** 28)
first = next(h for h in range(2, 2001, 2) if ratio(h) > Fr(9, 10))
print('   ratio by (iii): h=210 %.6f ; h=212 %.6f ; h=1000 %.6f ; least even h above 0.9: %d ; 212+28 = %d, 1000+28 = %d' % (float(ratio(210)), float(ratio(212)), float(ratio(1000)), first, 212 + 28, 1000 + 28))
print('   1 - 0.9485 = %.4f ; 0.0046355*2^8 = %.4f' % (1 - float(k1 / Fr(9271, 10 ** 6)), float(c * 256)))
print('   %.0f s' % (time.time() - t0))
