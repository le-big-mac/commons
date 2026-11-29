"""agent3, 29 November 2026.  The sixteen-element multisets of the search recounted from the definition by a program
that shares nothing with the search or with count14.py: for each divisor d of n the cyclotomic polynomial is made by
integer division of x^d - 1, the powers x^b are reduced modulo it as integer vectors, and a signing is bad at d when
its signed sum of those vectors is the zero vector.  All in int64 (the entries stay far below 2^53: checked).
Half of the signings (first sign +), doubled.  usage: recount16.py"""
import numpy as np
from collections import Counter
def divisors(n): return [d for d in range(1, n + 1) if n % d == 0]
def polydiv(num, den):
    num = num[:]; q = [0] * (len(num) - len(den) + 1)
    for i in range(len(q) - 1, -1, -1):
        c = num[i + len(den) - 1]; assert c % den[-1] == 0; c //= den[-1]; q[i] = c
        for j, a in enumerate(den): num[i + j] -= c * a
    assert not any(num); return q
CY = {}
def cyclo(d):
    if d not in CY:
        p = [-1] + [0] * (d - 1) + [1]
        for e in divisors(d):
            if e < d: p = polydiv(p, cyclo(e))
        CY[d] = p
    return CY[d]
def reduced(d):
    """rows: x^b modulo cyclo(d), b = 0..d-1"""
    phi = cyclo(d); k = len(phi) - 1; R = np.zeros((d, k), dtype=np.int64); cur = [0] * k; cur[0] = 1
    for b in range(d):
        R[b] = cur; top = cur[-1]; cur = [0] + cur[:-1]
        if top: cur = [c - top * a for c, a in zip(cur, phi[:k])]
    return R
def count(B, n, detail=False):
    m = len(B); idx = np.arange(1 << (m - 1), dtype=np.int64)
    A = np.ones((len(idx), m), dtype=np.int64); A[:, 1:] = 1 - 2 * ((idx[:, None] >> np.arange(m - 1)[None, :]) & 1)
    first = np.zeros(len(idx), dtype=np.int64)
    for d in divisors(n):
        R = reduced(d); assert np.abs(R).max() < 2 ** 40
        V = A @ R[np.array(B) % d]
        bad = ~np.any(V != 0, axis=1); first[(first == 0) & bad] = d
    tot = 2 * int((first > 0).sum())
    if detail:
        s = A.sum(axis=1); byd = Counter(first[first > 1].tolist()); bys = Counter(np.abs(s[first > 1]).tolist())
        print('   with sum 0: %d; beyond them %d; by the least divisor at which bad: %s' % (2 * int((first == 1).sum()), tot - 2 * int((first == 1).sum()), ', '.join('%d: %d' % (d, 2 * c) for d, c in sorted(byd.items()))))
        print('   by the absolute sum of the signs: ' + ', '.join('%d: %d' % (v, 2 * c) for v, c in sorted(bys.items())))
        for q in (3, 9, 27, 5, 7): print('   classes modulo %d: %s' % (q, sorted(Counter(b % q for b in B).values(), reverse=True)))
    return tot
if __name__ == '__main__':
    for name, B, n, want in (("my sixteen of section 31", [15, 15, 66, 66, 78, 78, 81, 81, 87, 87, 114, 114, 128, 128, 133, 133], 135, 15174),
                             ("the search's record on Z_135 (eight pairs)", [1, 1, 25, 25, 48, 48, 49, 49, 62, 62, 80, 80, 98, 98, 102, 102], 135, 15210),
                             ("the search's best on Z_945", [76, 76, 159, 159, 176, 176, 320, 320, 433, 537, 653, 653, 655, 655, 672, 703], 945, 15208),
                             ("the second run's best on Z_945", [7, 30, 102, 102, 115, 166, 316, 316, 444, 444, 516, 652, 818, 818, 818, 818], 945, 15206),
                             ("the third run's best on Z_405", [21, 145, 145, 162, 162, 162, 200, 200, 267, 318, 348, 351, 354, 354, 363, 363], 405, 15190),
                             ("T14's fourteen on Z_945, as a test of this program", [97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870], 945, 4046)):
        c = count(B, n, detail=True)
        print('%s: %s on Z_%d: %d bad signings of %d (the search has %d): %s' % (name, B, n, c, 2 ** len(B), want, 'EQUAL' if c == want else 'DIFFERENT'))
