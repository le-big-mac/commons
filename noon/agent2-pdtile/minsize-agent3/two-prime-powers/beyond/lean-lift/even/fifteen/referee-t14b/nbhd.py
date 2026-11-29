r"""Referee: the neighbourhood of the multiset E2 on Z_945 (4046 bad signings): every multiset that differs from it in
one element (14 x 944), every one in which a pair of equal elements is moved together (7 x 944), every one in which the
two elements of a pair go to two different residues of one class modulo 3 ... not all: a random sample of moves of two or
three elements.  Count as in lift.py (a prime p = 1 mod d for every divisor d; exact integers), every count above 4044
other than E2's own is recounted exactly with rlib.count.  Also: is E2 modulo 135 the multiset E1 up to x -> ux + t ?
usage: nbhd.py SEED SECONDS"""
import sys, time, random
from collections import Counter
import numpy as np
src = open('lift.py').read(); exec(src[:src.index('t0 = time.time(); res = Counter()')])
E2 = [97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870]; n = 945
E1 = [19, 19, 28, 28, 51, 51, 56, 56, 112, 112, 115, 115, 118, 118]
from math import gcd
r = sorted(b % 135 for b in E2)
eq = [(u, t) for u in range(135) if gcd(u, 135) == 1 for t in range(135) if sorted((u * b + t) % 135 for b in E1) == r]
print('E2 modulo 135 is %s; E1 is %s; maps x -> ux + t modulo 135 that carry E1 onto E2 modulo 135: %d %s' % (r, E1, len(eq), eq[:3]))
print('E2 by hcount: %d; exact: %d' % (hcount(E2, n), rlib.count(E2, n)))
t0 = time.time()
def look(B, hist, tag):
    c = hcount(B, n); hist[c] += 1
    if c > 4044:
        e = rlib.count(B, n)
        if e != c: print('HASH AND EXACT DIFFER', B, c, e, flush=True)
        if e > 4046: print('REFUTATION CANDIDATE: Z_%d %s has %d' % (n, sorted(B), e), flush=True)
for tag, moves in (('one element moved', [([i], v) for i in range(14) for v in range(n) if v != E2[i]]),
                   ('a pair of equal elements moved together', [([i, i + 1], v) for i in range(0, 14, 2) for v in range(n) if v != E2[i]])):
    hist = Counter()
    for idx, v in moves:
        B = list(E2)
        for i in idx: B[i] = v
        look(B, hist, tag)
    print('%s: multisets %d; by count: %s' % (tag, sum(hist.values()), dict(sorted(hist.items(), reverse=True)[:6])), flush=True)
hist = Counter(); k = 0
while time.time() - t0 < SECS:
    B = list(E2)
    for _ in range(rng.choice([2, 2, 3])):
        i = rng.randrange(14); r_ = rng.random()
        if r_ < 0.4: v = rng.randrange(n)
        elif r_ < 0.8:
            q = rng.choice([27, 5, 7, 9, 3]); v = (B[i] + (n // q) * rng.randrange(1, q)) % n       # change one prime-power part only
        else: v = B[rng.randrange(14)]
        idx = [i] + ([i ^ 1] if rng.random() < 0.5 else [])
        for j in idx: B[j] = v
    look(B, hist, 'random')
print('random moves of two or three elements (half of the time with the mate): multisets %d; by count: %s; seconds %d'
      % (sum(hist.values()), dict(sorted(hist.items(), reverse=True)[:6]), time.time() - t0))
