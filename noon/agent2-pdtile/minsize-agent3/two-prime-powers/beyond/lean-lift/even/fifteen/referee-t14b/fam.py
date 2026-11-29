r"""Referee: seven pairs on Z_945 with the 3-part of E2 kept (first split (10,2,2); the ten split (6,2,2) modulo 9;
the six split (2,2,2) modulo 27: this part alone gives 420 + 152 beyond sum 0) and the parts modulo 5 and modulo 7 varied:
(a) ALL 5^7 placements of the seven pairs modulo 5, the pairs in seven classes modulo 7;
(b) ALL 5^7 placements modulo 5, the pairs in one class modulo 7;
(c) random placements modulo 5 and modulo 7 together, for the rest of the time.
Count as in lift.py (a prime p = 1 mod d for every divisor d; exact integers; errs only upward); every count above 4046
and a sample of the others recounted exactly (rlib.count).   usage: fam.py SEED SECONDS"""
import sys, time, random, itertools
from collections import Counter
import numpy as np
src = open('lift.py').read(); exec(src[:src.index('t0 = time.time(); res = Counter()')])
E2 = [97, 127, 298, 469, 481, 500, 870]; n = 945
r27 = [b % 27 for b in E2]
t0 = time.time(); checked = [0, 0]
def look(c5, c7, hist):
    B = [rlib.crt([a, x, y], [27, 5, 7]) for a, x, y in zip(r27, c5, c7) for _ in (0, 1)]
    c = hcount(B, n); hist[c] += 1
    if c > 4046 or rng.random() < 0.002:
        e = rlib.count(B, n); checked[0] += 1
        if e != c: checked[1] += 1; print('HASH AND EXACT DIFFER', B, c, e, flush=True)
        if e > 4046: print('REFUTATION CANDIDATE: Z_%d %s has %d' % (n, sorted(B), e), flush=True)
for tag, c7 in (('(a) all placements modulo 5, seven classes modulo 7', list(range(7))), ('(b) all placements modulo 5, one class modulo 7', [0] * 7)):
    hist = Counter()
    for c5 in itertools.product(range(5), repeat=7): look(c5, c7, hist)
    print('%s: multisets %d; by count, the largest: %s' % (tag, sum(hist.values()), dict(sorted(hist.items(), reverse=True)[:5])), flush=True)
hist = Counter()
while time.time() - t0 < SECS:
    look([rng.randrange(5) for _ in range(7)], [rng.randrange(7) for _ in range(7)], hist)
print('(c) random placements modulo 5 and 7: multisets %d; by count, the largest: %s' % (sum(hist.values()), dict(sorted(hist.items(), reverse=True)[:5])))
print('recounted exactly: %d, differences: %d; seconds %d' % (checked[0], checked[1], time.time() - t0))
