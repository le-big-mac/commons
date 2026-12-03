# twochk.py -- referee sab, second look: the two examples of Remark A10 (1), by my own vectors
# (X^b modulo Phi_d, as in ndcount.py), for the ONE signing each; and the doubled Z_35 (70 elements).
# Also the arithmetic for closing the tail beyond N = 301 by root/one's own bound.
import sys, re, math
from fractions import Fraction as F
import numpy as np
from ndcount import powvecs, divisors, structure

def bad_set(pairs, n):
    out = []
    for d in divisors(n):
        if d == 1:
            if sum(s for b, s in pairs) == 0:
                out.append(1)
            continue
        pv = powvecs(d)
        v = np.zeros(pv.shape[1], dtype=np.int64)
        for b, s in pairs:
            v += s * pv[b % d].astype(np.int64)
        if not v.any():
            out.append(d)
    return out

def least(badl):
    return [d for d in badl if not any(e != d and d % e == 0 for e in badl)]

txt = open('/home/agent3/lean/lift-check/even/below/referee-saa/twoleast.out').read()
pairs = [(int(a), int(b)) for a, b in re.findall(r'\((\d+), (-?1)\)', txt.split('\n')[0])]
n = 385
B = [b for b, s in pairs]
bl = bad_set(pairs, n)
print('saa\'s signing: elements %d, different %d, sum of signs %d, bad at %s, least divisors %s' % (len(B), len(set(B)), sum(s for b, s in pairs), bl, least(bl)))
print('   fully live among the bad ones:', [d for d in bl if structure(B, n, d)['fully_live']])
assert len(B) == 26 and len(set(B)) == 26 and sum(s for b, s in pairs) == 10 and bl == [5, 77] and least(bl) == [5, 77]
assert all(structure(B, n, d)['fully_live'] for d in (5, 77))
p35 = [(b, 1) for b in range(35)]
bl = bad_set(p35, 35)
print('Z_35, every residue once, all signs +: sum %d, bad at %s, least divisors %s' % (35, bl, least(bl)))
assert bl == [5, 7, 35] and least(bl) == [5, 7]
p70 = p35 + p35
bl = bad_set(p70, 35)
print('Z_35, every residue twice, all signs + (70 elements, even): sum %d, bad at %s, least divisors %s' % (70, bl, least(bl)))
assert bl == [5, 7, 35] and least(bl) == [5, 7]
# the five elements of Z_5 with H = {0}: n_5 by all signings
cnt = 0
for mask in range(32):
    pr = [(b, 1 if mask >> b & 1 else -1) for b in range(5)]
    if bad_set(pr, 5) == [5]:
        cnt += 1
print('0..4 on Z_5: signings bad at 5 and not at 1:', cnt)
# the tail beyond N = 301 by root/one's own bound: cnt(N) sqrt(N) 2^-(N-2) <= 2 sqrt(2u+1) (u+1) x^u,
# u = (N-1)/2, x < 0.5783, consecutive quotient at most 0.607 for u >= 31 (root/one, part 4)
x = 0.5783
u = 151
first = 2 * math.sqrt(2 * u + 1) * (u + 1) * x ** u
print('root/one\'s bound for the term N = 303 (u = 151): %.3e ; geometric sum from there, quotient 0.607: %.3e' % (first, first / (1 - 0.607)))
