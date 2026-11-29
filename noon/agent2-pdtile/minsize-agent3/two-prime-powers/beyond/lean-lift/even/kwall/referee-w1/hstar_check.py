"""h*(n) of Lemma C under three sets of bounds bb for even r >= 10 (own program)."""
import re
from fractions import Fraction as Fr
from math import comb
c = lambda n: Fr(comb(n, n // 2), 2 ** n)
XB = {}
for line in open('table-30.out'):
    m = re.match(r'n = (\d+)\s+xbar\* = (\d+)/(\d+)', line)
    if m: XB[int(m.group(1))] = Fr(int(m.group(2)), int(m.group(3)))
B1 = {}
for line in open('/home/agent3/lean/lift-check/even/quarter/one/table.out'):
    m = re.match(r"\s+m =\s+(\d+)\s+tbar =.*b =\s+(\d+)/(\d+) =", line)
    if m: B1[int(m.group(1))] = Fr(int(m.group(2)), int(m.group(3)))
BBs = {0: Fr(1), 1: Fr(0), 2: Fr(1, 2), 3: Fr(1, 4), 4: Fr(3, 8), 5: Fr(1, 4), 6: Fr(11, 32), 7: Fr(7, 32), 8: Fr(39, 128), 9: Fr(55, 256), 11: Fr(105, 512), 13: Fr(831, 4096)}
def mk(variant):
    def bb(r):
        if r in BBs: return BBs[r]
        if r % 2: return Fr(1, 4)
        if variant == 'thm6' and r in XB: return min(c(r) + XB[r], Fr(47, 128))
        if variant == 'texts':
            if r == 10: return Fr(83, 256)
            if r == 12: return Fr(615, 2048)
            if r in B1: return min(B1[r], Fr(47, 128))
        return Fr(47, 128)
    return bb
for variant in ('thm6', 'texts', '47/128'):
    bb = mk(variant); eq = []; ne = []
    for n in range(4, 61, 2):
        best = Fr(0)
        for r0 in range(n + 1):
            for r1 in range(0, min(r0, n - r0) + 1):
                r2 = n - r0 - r1
                if r2 > r1 or r1 == 0: continue
                best = max(best, min(bb(n - r) * c(r) for r in (r0, r1, r2)))
        (eq if best == c(n - 2) / 2 else ne).append(n)
    print('%-7s h*(n) = c_(n-2)/2 for n in %s; not for n in %s (n up to 60)' % (variant, eq, ne))
