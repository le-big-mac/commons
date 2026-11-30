# a first look only: T18's row rules with the numbers one size up; NSTAR and OS17 are placeholders here
from math import comb
import sys
NSTAR = int(sys.argv[1]); OS17 = int(sys.argv[2])
Z = lambda r: comb(r, r // 2) if r % 2 == 0 else 0
M = lambda r: comb(r, r // 2)
BADO = {1: 0, 2: 0, 3: 2, 4: 0, 5: 8, 6: 2, 7: 28, 8: 8, 9: 96, 10: 40, 11: 344, 12: 154, 13: 1260, 14: 614, 15: 4654, 16: 2348, 17: 17394, 18: 8984, 19: 65526}
NP = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 34, 16: 136, 18: 544}
NUODD = {1: 0, 3: 0, 5: 2, 7: 8, 9: 26, 11: 92, 13: 330, 15: 1202, 17: 4448, 19: 16668}
NU = lambda r: NUODD[r] if r % 2 else Z(r) + NP[r]
OS = {1: 0, 3: 0, 5: 2, 7: 8, 9: 30, 11: 124, 13: 626, 15: 4384, 17: OS17}
def PP(a, b):
    v = 2 * BADO[a] * BADO[b] - (BADO[a] - OS[a]) * (BADO[b] - OS[b]); assert v % 2 == 0; return v // 2
def equal_sums(s):
    tot = 0
    for t in range(-min(s), min(s) + 1):
        if t == 0 or any((r - t) % 2 for r in s): continue
        w = 1
        for r in s: w *= comb(r, (r + t) // 2)
        tot += w
    return tot
def sprime(s):
    us = []; ts = []
    for i in range(3):
        x = s[i]; y, z = [s[j] for j in range(3) if j != i]
        t = min(NP[x + y] * (NP[x + z] // 2), NP[x + z] * (NP[x + y] // 2)); ts.append(t)
        us.append(min(t, NP[x + y] * M(z), NP[x + z] * M(y)))
    return min(sum(ts), sum(us) + min(ts))
def row(split):
    s = [c for c in split if c > 0]
    if len(s) == 1: return (0, 0, 0)
    if len(s) == 2:
        a, b = s
        if b == 1: return (0, 0, 0)
        if a % 2 == 0: return (0, 0, (Z(a) + BADO[a]) * (Z(b) + BADO[b]) - Z(a) * Z(b))
        return (0, 0, PP(a, b))
    a, b, c = s
    if c == 1: return (0, 2 * (NU(a + 1) // 2) * (NU(b + 1) // 2), 0)
    if a % 2 == 0 and b % 2 == 0 and c % 2 == 0:
        III = (Z(a) + BADO[a]) * (Z(b) + BADO[b]) * (Z(c) + BADO[c]) - Z(a) * Z(b) * Z(c)
        return (equal_sums(s), sprime(s), III)
    x = [r for r in s if r % 2 == 0][0]; y, z = [r for r in s if r % 2]
    II = min(NU(x + y) * min(NU(x + z) // 2, M(z) + NP[y + z] // 2, 2 ** z), NU(x + z) * min(NU(x + y) // 2, M(y) + NP[y + z] // 2, 2 ** y))
    III = Z(x) * PP(y, z) + BADO[x] * BADO[y] * BADO[z]
    return (0, II, III)
SPLITS = [(20,)] + [(a, 20 - a) for a in range(19, 9, -1)] + [(a, b, 20 - a - b) for a in range(18, 6, -1) for b in range(a, 0, -1) if 0 < 20 - a - b <= b]
print(len(SPLITS), 'splits')
for s in SPLITS:
    e, ii, iii = row(s); t = e + ii + iii + NSTAR
    print(s, e, ii, iii, NSTAR, t, 'closed' if t <= 34434 else 'OPEN by %d' % (t - 34434))
