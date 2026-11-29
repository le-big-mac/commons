"""Referee's check of the ARITHMETIC of statement 7 and of the paragraph on the brief's error (own program).
right side = t1 + U + c1 c2 (S-1) + S * PG,  S - 1 = (4/3)(1/8 + U);  room = (S-1) - right side."""
import sys, re
from fractions import Fraction as Fr
from math import comb
U = Fr(sys.argv[1]); MODE = sys.argv[2]      # MODE: 'thm6' or 'chain'
S1 = Fr(4, 3) * (Fr(1, 8) + U); S = 1 + S1
def P(n, w): return Fr(comb(n, (n + w) // 2), 2 ** n) if (n + w) % 2 == 0 and abs(w) <= n else Fr(0)
def c(n): return Fr(comb(n, n // 2), 2 ** n)
XI = {}; TM = {}
for line in open('/home/agent3/lean/lift-check/even/quarter/one/rec3-240.out'):
    m = re.match(r'm =\s+(\d+)\s+xi =\s+(\d+)(?:/(\d+))? =', line)
    if m: XI[int(m.group(1))] = Fr(int(m.group(2)), int(m.group(3) or 1))
    m = re.match(r'm =\s+(\d+)\s+xi = (0\.\d+)', line)
    if m: XI[int(m.group(1))] = Fr(m.group(2)) + Fr(1, 10 ** 8)      # decimal, rounded up
def xi(m): return XI[m] if m in XI else min(c(m) / 2, Fr(309, 8192))
# Theorem 6's table (my recomputation, table-30.out)
XB = {}
for line in open('table-30.out'):
    m = re.match(r'n = (\d+)\s+xbar\* = (\d+)/(\d+)', line)
    if m: XB[int(m.group(1))] = Fr(int(m.group(2)), int(m.group(3)))
# W'(m) of quarter/one/table.out
WP = {}
for line in open('/home/agent3/lean/lift-check/even/quarter/one/table.out'):
    m = re.match(r"\s+m =\s+(\d+)\s+tbar =.*W' =\s+(\d+)(?:/(\d+))?\s+b =", line)
    if m: WP[int(m.group(1))] = Fr(int(m.group(2)), int(m.group(3) or 1))
TAIL = Fr(118569, 10 ** 6)
def xs(n):
    if n <= 4: return Fr(0)
    if n <= 8: return Fr(1, 32)
    if MODE == 'thm6':
        return XB[n] if n in XB else xi(n) + TAIL
    if MODE == 'chain61' and n == 10: return Fr(83, 256) - c(10)       # Remark 6.1 of quarter/three
    if MODE == 'chain61' and n == 12: return Fr(615, 2048) - c(12)
    return xi(n) + (WP[n] if n in WP else TAIL)
def ys(n): return Fr(0) if n <= 8 else min(Fr(14671, 10 ** 6), xs(n))
BBs = {0: Fr(1), 1: Fr(0), 2: Fr(1, 2), 3: Fr(1, 4), 4: Fr(3, 8), 5: Fr(1, 4), 6: Fr(11, 32), 7: Fr(7, 32), 8: Fr(39, 128), 9: Fr(55, 256), 11: Fr(105, 512), 13: Fr(831, 4096)}
def bb(r):
    if r in BBs: return BBs[r]
    if r % 2: return Fr(1, 4)
    return min(c(r) + XB[r], Fr(47, 128)) if r in XB else Fr(47, 128)
def hs(n):
    best = Fr(0)
    for r0 in range(n + 1):
        for r1 in range(0, n - r0 + 1):
            r2 = n - r0 - r1
            if not (r0 >= r1 >= r2): continue
            if r1 == 0: continue
            v = min(bb(n - r) * c(r) for r in (r0, r1, r2))
            best = max(best, v)
    return best
H = {n: hs(n) for n in range(2, 101, 2)}
neq = [n for n in range(4, 101, 2) if H[n] != c(n - 2) / 2]
print('h*(n) = c_(n-2)/2 for even 4 <= n <= 100 except n =', neq, '  h*(2) =', H[2])
def PGD(n1, n2):
    best = None
    for s, d in ((n1, n2), (n2, n1)):
        v = xs(s) * c(d) + xs(s) * xs(d) + H[s] * xs(d) + (c(s) - H[s]) * ys(d)
        best = v if best is None else max(best, v)
    return best
def PGC(n1, n2): return xs(n1) * c(n2) + c(n1) * xs(n2) + xs(n1) * xs(n2)
for name, PG in (('Lemma D', PGD), ('crude', PGC)):
    rooms = []
    for n1 in range(2, 101, 2):
        for n2 in range(n1, 101, 2):
            t1 = sum(P(n1, w) * P(n2, w) for w in range(-n1, n1 + 1) if w != 0)
            room = S1 - (t1 + U + c(n1) * c(n2) * S1 + S * PG(n1, n2))
            rooms.append((room, n1, n2))
    rooms.sort()
    fails = [r for r in rooms if r[0] < 0]
    print('%s, U = %s, S-1 = %.6f, x from %s: pairs %d, failing %d; least rooms: %s' % (name, float(U), float(S1), MODE, len(rooms), len(fails),
          ', '.join('(%d,%d) %+.5f' % (b, c_, float(a)) for a, b, c_ in rooms[:4])))
