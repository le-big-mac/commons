"""Second look: the numbers of Remark F' recomputed, and set against what my ten runs of the first look met (their outputs)."""
import re, glob
from fractions import Fraction as F
from rlib import *
from itertools import combinations

P3 = {r: c(r) + E3[r] for r in range(1, 13)}
print('c(r) + E3(r), r = 3..12:', [str(P3[r]) for r in range(3, 13)])
print('c(r) + E3(r) <= BB(r) for r = 3..12:', all(P3[r] <= BB[r] for r in range(3, 13)), '; equal exactly for r =', [r for r in range(3, 13) if P3[r] == BB[r]])
def fprime(s, R, ten):
    if 1 not in s:
        return {((5, 2, 2, 2, 2), 0): F(160), ((4, 3, 2, 2, 2), 0): F(352), ((3, 3, 3, 2, 2), 0): F(86), ((3, 2, 2, 2, 2), 2): F(76),
                ((2, 2, 2, 2, 2), 3): F(136), ((4, 2, 2, 2, 2), 1): F(0), ((3, 3, 2, 2, 2), 1): F(0)}[(s, R)]
    if R == 1: return F(0)
    k = sum(1 for r in s if r == 1); f = F(1, 2 ** (k - 1))
    for r in s:
        if r >= 2: f *= (ten if r + 1 == 10 else P3[r + 1])
    return f * (F(1, 2) if R >= 2 else 1) * 8192
for ten, name in ((P3[10], 'c(10) + E3(10) = %s' % P3[10]), (F(145, 512), '145/512')):
    lst = sorted(((fprime(s, R, ten), s, R) for R in range(0, 9) for s in parts(13 - R, 5) if 1 in s), reverse=True)
    print('Remark F\' (1), with', name, ': the largest:', [(str(v), s, R) for v, s, R in lst[:5]])
allF = {(s, R): fprime(s, R, F(145, 512)) for R in range(0, 9) for s in parts(13 - R, 5)}
print('structures of 5:', len(allF), '; the largest number over all of them:', max(allF.values()), '; 756 + 352 + 78 + 6 + 2 =', 756 + 352 + 78 + 6 + 2, '; 160 + 32 =', 160 + 32)
print('structures where Remark F\' (1) is below Lemma F:', sorted([(s, R, str(lamF(s, R)), str(v)) for (s, R), v in allF.items() if 1 in s and v < lamF(s, R)], key=lambda t: -F(t[2]))[:12], '...')
# what my ten runs met at first live levels of 5 (the structure of the full group with the least number of Lemma F)
met = {}
for fn in sorted(glob.glob('run-*.out')):
    for line in open(fn):
        mm = re.match(r'^   5:\(([\d, ]+)\);(\d+) (\d+) (\d+) ', line)
        if mm:
            s = tuple(int(t) for t in mm.group(1).split(',')); R = int(mm.group(2))
            e = met.setdefault((s, R), [0, 0]); e[0] += int(mm.group(3)); e[1] = max(e[1], int(mm.group(4)))
above = [(s, R, v[1], str(allF[(s, R)])) for (s, R), v in met.items() if v[1] > allF[(s, R)]]
att = [(s, R, v[1]) for (s, R), v in met.items() if v[1] == allF[(s, R)] and v[1] > 0]
print('structures of 5 met in my ten runs of the first look:', len(met), ' multisets with a live level of 5:', sum(v[0] for v in met.values()))
print('structures where the largest |L| met is ABOVE the number of Remark F\':', above)
print('structures where it is attained:', sorted(att, key=lambda t: -t[2]))
print('no-single structures: met, allowed by Remark F\':', [(s, R, met[(s, R)][0], met[(s, R)][1], str(allF[(s, R)])) for (s, R) in allF if 1 not in s])
tot5 = 0
for fn in sorted(glob.glob('run-*.out')):
    for line in open(fn):
        if line.startswith('largest sum over the live levels of 5:'): tot5 = max(tot5, int(line.split()[-1]))
print('largest sum over the live levels of 5 met in those runs:', tot5, '(Remark F\' (3) allows 352)')
# does the number for ((3,3,2,2,2); 0) matter for the third text's bounds for twelve elements?  Psi_5(12) with Theorem 6's BB
BB6 = {1: F(0), 2: F(1, 2), 3: F(1, 4), 4: F(3, 8), 5: F(1, 4), 6: F(3, 8), 7: F(7, 32), 8: F(11, 32), 9: F(31, 128), 10: F(91, 256), 11: F(331, 1024)}
def lam12(s, R):
    om = F(1) if R == 0 else F(0) if R == 1 else F(1, 2)
    k = sum(1 for r in s if r == 1)
    if k:
        f = F(1, 2 ** (k - 1))
        for r in s:
            if r >= 2: f *= BB6[r + 1]
        return f * om
    best = None
    for i, j in combinations(range(5), 2):
        rest = [t for t in range(5) if t not in (i, j)]
        for a, b in combinations(rest, 2):
            v = BB6[s[i] + s[j]] * BB6[s[a] + s[b]]
            if best is None or v < best: best = v
    if s == (2, 2, 2, 2, 2): best = F(2, 1024) if R == 0 else F(34, 1024)
    if s == (4, 2, 2, 2, 2) and R == 0: best = F(2, 1024) + (BB6[6] - c(6)) / 8
    if s == (3, 3, 2, 2, 2): best = min(best, BB6[5] ** 2 / 2)
    return best * om
l12 = sorted(((lam12(s, R), s, R) for R in range(0, 8) for s in parts(12 - R, 5)), reverse=True)
print('twelve elements, third text: Psi_5(12) =', l12[0][0], '; structures with that number:', [(s, R) for v, s, R in l12 if v == l12[0][0]], '; the next:', [(str(v), s, R) for v, s, R in l12 if v < l12[0][0]][:3])
