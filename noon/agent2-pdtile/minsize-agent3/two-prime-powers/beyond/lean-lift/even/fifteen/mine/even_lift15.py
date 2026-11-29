"""agent3, 29 November 2026.  Fifteen elements on even moduli: a multiset with 4654 bad signings on Z_15015 (the kind
of T15's Theorem 2) lifted to Z_30030 with twice as many, if a parity pattern allows.  As in twelve/mine/even_lift13c.py:
the structure at 3, 5, 7 is fixed (two single elements of 3, four of 5, six of 7, twelve different elements, and three
further elements z1, z2, z3); what is free is which five elements share a class modulo 11 and which three modulo 13.
For each choice tried: the bad set on Z_15015 from the definition (twelve/mine/even_lift13.py's slice counter), the
least overlap of the bad set with a twist of itself over all parity patterns, and, for the first choice with overlap
0, the lift counted from the definition on Z_30030, every divisor, the even ones too.
usage: even_lift15.py"""
import sys, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/twelve/mine')
from math import prod
import numpy as np
from even_lift13 import bad_set
def crt(res, mods):
    L = prod(mods); x = 0
    for r, m in zip(res, mods):
        M = L // m; x += r * M * pow(M, -1, m)
    return x % L
M = 15; mods = [3, 5, 7, 11, 13]; L = 15015
# elements 0, 1, 2: z1, z2, z3; 3, 4: the single elements of 3; 5..8: of 5; 9..14: of 7
r3 = [0, 0, 0, 1, 2] + [0] * 10
r5 = [0] * 5 + [1, 2, 3, 4] + [0] * 6
r7 = [0] * 9 + [1, 2, 3, 4, 5, 6]
def build(T11, T13):
    r11 = [0] * M; k = 1
    for i in range(M):
        if i not in T11: r11[i] = k; k += 1
    r13 = [0] * M; k = 1
    for i in range(M):
        if i not in T13: r13[i] = k; k += 1
    return [crt([r3[i], r5[i], r7[i], r11[i], r13[i]], mods) for i in range(M)]
def code(eps): return sum(1 << i for i in range(M) if eps[i] < 0)
CHOICES = [((0, 1, 2, 3, 4), (0, 1, 2)), ((0, 1, 2, 5, 6), (0, 1, 2)), ((0, 5, 6, 7, 8), (0, 1, 2)), ((0, 1, 5, 6, 9), (0, 1, 2)), ((0, 1, 2, 5, 6), (0, 5, 6)), ((0, 1, 2, 9, 10), (0, 1, 2)),
           ((0, 1, 5, 6, 7), (2, 5, 6)), ((0, 1, 2, 5, 9), (0, 5, 9)), ((0, 5, 6, 9, 10), (1, 2, 5)), ((0, 1, 2, 3, 5), (0, 1, 5))]
t0 = time.time(); found = None
for T11, T13 in CHOICES:
    B = build(T11, T13); bad = bad_set(B, L)
    codes = np.array(sorted(code(e) for e in bad), dtype=np.int64)
    cnt = np.zeros(1 << M, dtype=np.int64)
    for c in codes: cnt += np.bincount(codes ^ c, minlength=1 << M)
    least = int(cnt.min())
    print('five of 11: %s, three of 13: %s: %d bad signings on Z_%d; least overlap with a twist of itself: %d (for %d parity patterns); %.0f s' % (T11, T13, len(bad), L, least, int((cnt == least).sum()), time.time() - t0), flush=True)
    if least == 0 and len(bad) == 4654 and found is None:
        found = (B, int(np.argmin(cnt))); break
if found:
    B, c = found; chi = [(-1 if (c >> i) & 1 else 1) for i in range(M)]
    B2 = sorted((b if ((b % 2 == 1) == (x == -1)) else b + L) % (2 * L) for b, x in zip(B, chi))
    assert sorted(x % L for x in B2) == sorted(B)
    c2 = len(bad_set(B2, 2 * L))
    print('the multiset: %s on Z_%d' % (B, L))
    print('   lifted: %s on Z_%d: %d bad signings of %d, counted from the definition: %s; %.0f s' % (B2, 2 * L, c2, 1 << M, 'twice 4654' if c2 == 9308 else 'not twice (%d less)' % (9308 - c2), time.time() - t0), flush=True)
else: print('no choice among those tried has overlap 0')
