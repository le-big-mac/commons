# Checks for the last replacements (after the referees' second looks).  Exact; integers and fractions.
#  1. T24's NP(r), r = 2..24, against 0.0046355*2^r and against the even number; T24's NU(r), r = 1..23: all even?
#  2. referee ja's reading of Remark J7: every decoration of at most three elements has K_same = 1 (a scan); contrasts
#  3. referee jb's consequence at m = 32: Corollary J5 with the constant 1.186869
import re, sys, time
from math import comb
from fractions import Fraction as Fr
from itertools import combinations_with_replacement, product
import numpy as np
from jlib import divisors, powvecs, M

A = Fr(9271, 10 ** 6)
t = re.sub(r'\s+', ' ', open('/home/agent3/lean/lift-check/even/round24e/t24/result.final.md', encoding='utf-8').read())
mm = re.search(r'\*\*NP\(r\)\*\* = ([0-9, ]+) for r = 2, 4, …, 24', t)
NP = [int(x) for x in mm.group(1).split(',')]
mu = re.search(r'\*\*NU\(r\)\*\* = ([0-9, ]+) for r = 1, 3, …, 23', t)
NU = [int(x) for x in mu.group(1).split(',')]
assert len(NP) == 12 and len(NU) == 12
print('1. T24\'s NP(2..24):', NP, '; all even:', all(x % 2 == 0 for x in NP))
print('   T24\'s NU(1..23):', NU, '; all even:', all(x % 2 == 0 for x in NU))
print('r | NP(r) | floor(0.0046355*2^r) | even number 2*floor(0.0046355*2^(r-1)) | 0.0046355*2^r / NP | even number / NP')
q1, q2 = [], []
for i, r in enumerate(range(2, 25, 2)):
    x = A / 2 * 2 ** r
    f = x.__floor__()
    e = 2 * (x / 2).__floor__()
    assert NP[i] <= e <= f
    if NP[i]:
        q1.append(float(x / NP[i]))
        q2.append(e / NP[i])
        print('%d | %d | %d | %d | %.4f | %.4f' % (r, NP[i], f, e, float(x / NP[i]), e / NP[i]))
    else:
        print('%d | %d | %d | %d | - | -' % (r, NP[i], f, e))
print('   quotients of 0.0046355*2^r, r = 10..24: %.4f to %.4f ; of the even number: %.4f to %.4f' % (min(q1), max(q1), min(q2), max(q2)))
print('   up to eight elements: NP = %s, even numbers = %s, floors = %s' % (NP[:4], [2 * (A / 2 * 2 ** (r - 1)).__floor__() for r in (2, 4, 6, 8)], [(A / 2 * 2 ** r).__floor__() for r in (2, 4, 6, 8)]))

print()
print('2. every decoration of r <= 3 elements on Z_L: is there, for some signing, an integer value v = r (mod 2) other than v_1?')
t0 = time.time()
moduli = list(range(1, 64, 2)) + [75, 81, 99, 105, 125, 135, 147, 175]
tot = {1: 0, 2: 0, 3: 0}
badcnt = {1: 0, 2: 0, 3: 0}
othercnt = {1: 0, 2: 0, 3: 0}
for L in moduli:
    for r in (1, 2, 3):
        D = np.array(list(combinations_with_replacement(range(L), r)), dtype=np.int64)     # every multiset of r elements of Z_L
        tot[r] += D.shape[0]
        for a in range(0, D.shape[0], 60000):
            Dc = D[a:a + 60000]
            hit = np.zeros(Dc.shape[0], dtype=bool)
            oth = np.zeros(Dc.shape[0], dtype=bool)
            for d in divisors(L):
                if d == 1:
                    continue
                V = powvecs(d)
                vec = [V[Dc[:, i] % d] for i in range(r)]
                for sg in product((1, -1), repeat=r):
                    S = sum(s * v for s, v in zip(sg, vec))
                    ex = ~np.any(S[:, 1:], axis=1)
                    val = -S[:, 0]
                    v1 = -sum(sg)
                    hit |= ex & ((val - r) % 2 == 0) & (val != v1)
                    oth |= ex & ((val - r) % 2 != 0)
            badcnt[r] += int(hit.sum())
            othercnt[r] += int(oth.sum())
print('   moduli: %d (every odd L up to 63 and 75, 81, 99, 105, 125, 135, 147, 175)' % len(moduli))
for r in (1, 2, 3):
    print('   r = %d: %d multisets; with a value of the parity of r other than v_1: %d ; with a value of the other parity: %d' % (r, tot[r], badcnt[r], othercnt[r]))
assert badcnt == {1: 0, 2: 0, 3: 0}
# contrasts
D4 = np.array(list(combinations_with_replacement(range(15), 4)), dtype=np.int64)
hit = np.zeros(D4.shape[0], dtype=bool)
for d in (3, 5, 15):
    V = powvecs(d)
    vec = [V[D4[:, i] % d] for i in range(4)]
    for sg in product((1, -1), repeat=4):
        S = sum(s * v for s, v in zip(sg, vec))
        ex = ~np.any(S[:, 1:], axis=1)
        val = -S[:, 0]
        hit |= ex & (val % 2 == 0) & (val != -sum(sg))
print('   contrast, r = 4 on Z_15: %d of %d multisets have a value of the parity of r other than v_1 (among them [5, 5, 10, 10]: %s)' % (int(hit.sum()), D4.shape[0], bool(hit[[tuple(x) for x in D4.tolist()].index((5, 5, 10, 10))])))
V = powvecs(3)
S = V[1] + V[2]
print('   the other parity, r = 2: [1, 2] on Z_3 with two plus signs has the vector %s at d = 3, that is the value %d (odd), where v_1 = -2' % (S.tolist(), -int(S[0])))
print('   %.0f s' % (time.time() - t0))

print()
print('3. Corollary J5 at m = 32 with the constant 1.186869 (Theorem V\' of the combination text)')


def c(h):
    return Fr(M(h), 2 ** h)


for K, name in ((Fr(1182175, 10 ** 6), '1.182175'), (Fr(1186869, 10 ** 6), '1.186869')):
    row = []
    for m in range(26, 39, 2):
        good = [h for h in range(1, m + 1) if K * K * c(h) * c(h) * m < 1]
        assert good == list(range(good[0], m + 1))
        row.append((m, good[0], m - good[0]))
    print('   constant %s: (m, h0, m - h0) = %s' % (name, row))
K = Fr(1186869, 10 ** 6)
print('   with 1.186869 at m = 32: h = 27: %s, h = 28: %s, h = 29: %s (1.186869^2 * c_h^2 * 32 < 1)' % tuple(K * K * c(h) * c(h) * 32 < 1 for h in (27, 28, 29)))
