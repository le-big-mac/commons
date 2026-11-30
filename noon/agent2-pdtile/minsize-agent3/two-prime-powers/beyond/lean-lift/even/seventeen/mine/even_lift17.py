"""agent3, 29 November 2026.  A check from the definition of what even_all17.py and even_all17b.py compute from T17's
description of the bad sets.  Two multisets of seventeen elements:
 (A) one with T17's nine conditions on Z_255255 (the further element of the class of seven of 11 is one of the five
     of Z5; the class of five of 13 is three single elements of 5 and two of 7), which by even_all17.py has 17394 bad
     signings and least overlap 8 with a twist of its bad set;
 (B) the same structure at 3, 5, 7, 11, 13 on Z_15015, without the prime 17 (kind (beta) of T17's Corollary 5),
     which by even_all17b.py has 17392 and least overlap 4.
For each: the bad set from the definition (twelve/mine/even_lift13.py's slice counter, squarefree moduli), held
against the set that the description gives (even_all17.bad_codes; for (B) without the two constant signings); the
least overlap of the bad set with a twist of itself over all parity patterns, computed from the definition's set; and
the lift by a best pattern, counted from the definition on the even modulus, every divisor.
usage: even_lift17.py A|B"""
import sys, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/twelve/mine')
from math import prod
import numpy as np
from even_lift13 import bad_set
from even_all17 import M, Z5, U, S5, S7, bad_codes, code, wht
def crt(res, mods):
    L = prod(mods); x = 0
    for r, m in zip(res, mods):
        Mm = L // m; x += r * Mm * pow(Mm, -1, m)
    return x % L
which = sys.argv[1]; z = 0; T13 = (7, 8, 9, 11, 12)
T11 = U + S5 + [z]
def numbered(inside):
    r = [0] * M; k = 1
    for i in range(M):
        if i not in inside: r[i] = k; k += 1
    return r
r3 = numbered([i for i in range(M) if i not in U]); r5 = numbered([i for i in range(M) if i not in S5]); r7 = numbered([i for i in range(M) if i not in S7])
r11 = numbered(T11); r13 = numbered(T13); r17 = list(range(M))
assert sorted(r3) == [0] * 15 + [1, 2] and sorted(r5) == [0] * 13 + [1, 2, 3, 4] and sorted(r11) == [0] * 7 + list(range(1, 11)) and sorted(r13) == [0] * 5 + list(range(1, 13))
if which == 'A':
    mods = [3, 5, 7, 11, 13, 17]; B = [crt([r3[i], r5[i], r7[i], r11[i], r13[i], r17[i]], mods) for i in range(M)]; want = 17394
else:
    mods = [3, 5, 7, 11, 13]; B = [crt([r3[i], r5[i], r7[i], r11[i], r13[i]], mods) for i in range(M)]; want = 17392
L = prod(mods); t0 = time.time()
bad = bad_set(B, L); codes = np.array(sorted(code(e) for e in bad), dtype=np.int64)
desc, n = bad_codes(z, T13)
if which == 'B': desc = np.array([c for c in desc.tolist() if c not in (0, (1 << M) - 1)], dtype=np.int64)
print('(%s) %s on Z_%d: %d bad signings from the definition (expected %d); the set that the description gives has %d; the two sets are %s; %.0f s'
      % (which, B, L, len(codes), want, len(desc), 'EQUAL' if np.array_equal(codes, desc) else 'DIFFERENT', time.time() - t0), flush=True)
f = np.zeros(1 << M); f[codes] = 1; F = wht(f); c = np.rint(wht(F * F) / (1 << M)).astype(np.int64); assert c[0] == len(codes)
c[0] = c[(1 << M) - 1] = 10 ** 9; k = int(np.argmin(c)); least = int(c[k])
print('   least overlap of the bad set with a twist of itself, from the definition\'s set: %d (for %d parity patterns)' % (least, int((c == least).sum())), flush=True)
chi = [(-1 if (k >> i) & 1 else 1) for i in range(M)]
B2 = sorted((b if ((b % 2 == 1) == (x == -1)) else b + L) % (2 * L) for b, x in zip(B, chi))
assert sorted(x % L for x in B2) == sorted(B)
c2 = len(bad_set(B2, 2 * L))
print('   lifted: %s on Z_%d: %d bad signings of %d, counted from the definition; twice %d less the overlap is %d: %s; %.0f s'
      % (B2, 2 * L, c2, 1 << M, len(codes), 2 * len(codes) - least, 'EQUAL' if c2 == 2 * len(codes) - least else 'DIFFERENT', time.time() - t0), flush=True)
