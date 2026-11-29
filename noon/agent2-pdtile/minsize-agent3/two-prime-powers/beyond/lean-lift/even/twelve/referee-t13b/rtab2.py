"""Referee (part b), second table: every number of Lemma F by structure, against the author's printed tables; the terms of
Proposition 3 for fifteen elements (part 7 of the text); what the level of 5 gives when "bad at a power of 3" is used."""
from fractions import Fraction as F
from rlib import *
import re

# E3 up to 14 for the fifteen-element terms
for m in range(13, 15): E3[m] = max(term(s) for k in (2, 3) for s in parts(m, k))
rows = sorted(((term(s) * 32768, s) for k in (1, 2, 3) for s in parts(15, k)), reverse=True)
print('fifteen elements, terms of Proposition 3 by 3-split, signings of 32768, the five largest:', [(str(t), s) for t, s in rows[:5]])
print('   first less second:', rows[0][0] - rows[1][0])

print('\nLemma F by structure, signings of 8192 (every structure of 5, 7, 11, 13 for thirteen elements):')
allv = {}
for q in (5, 7, 11, 13):
    lst = []
    for R in range(0, 13 - q + 1):
        for s in parts(13 - R, q): lst.append((lamF(s, R), s, R)); allv[(q, s, R)] = lamF(s, R)
    lst.sort(key=lambda t: (-t[0], t[1]))
    print(' q = %d (%d structures):' % (q, len(lst)), ' '.join('%s;%d:%s' % (''.join(map(str, s)) if max(s) < 10 else s, R, v) for v, s, R in lst))

# the author's printed numbers in part 3 of the text (column "Lemma F allows"), read from result.md, compared with mine
txt = open('/home/agent3/lean/lift-check/even/twelve/t13/result.md').read()
cnt = 0; diff = []
for mm in re.finditer(r'\| (\d+):\(\(([\d,]+)\),(\d+)\) \| (\d+) \| (\d+) \| ([^|]+) \|', txt):
    q = int(mm.group(1)); s = tuple(int(t) for t in mm.group(2).split(',')); R = int(mm.group(3)); allowed = mm.group(6).strip()
    met = int(mm.group(5)); mine = allv[(q, s, R)]; cnt += 1
    if not allowed.startswith(str(mine)): diff.append((q, s, R, allowed, str(mine)))
    if met > mine: diff.append(('MET ABOVE', q, s, R, met, str(mine)))
print('\nrows of the table "first live levels" in part 3 of the text compared with my numbers:', cnt, ' different:', diff)

# the author's tables13.out compared with mine: every (value in 4096ths, sizes, R) triple printed there
out = open('/home/agent3/lean/lift-check/even/twelve/t13/tables13.out').read()
cnt = 0; diff = []
for line in out.splitlines():
    if not (line.startswith('q = ') or 'structures without a single element' in line): continue
    for mm in re.finditer(r"\('(\d+)', \(([\d, ]+)\), (\d+)\)", line):
        v = int(mm.group(1)); s = tuple(int(t) for t in mm.group(2).split(',') if t.strip()); R = int(mm.group(3))
        cnt += 1
        if allv[(len(s), s, R)] != 2 * v: diff.append((s, R, v, str(allv[(len(s), s, R)])))
print('triples of tables13.out (bounds by structure, 4096ths) compared with my numbers:', cnt, ' different:', diff)

# sharper: at a level of 5 the root x has order 3^j, so every derived signing is bad at a power of 3 (1 included)
P3 = {r: c(r) + E3[r] for r in range(1, 13)}
print('\nshare of signings bad at a power of 3 (1 included), c(r) + E3(r), r = 3..10:', [str(P3[r]) for r in range(3, 11)])
best = []
for R in range(0, 9):
    for s in parts(13 - R, 5):
        if 1 not in s: continue
        if R == 1: continue
        k = sum(1 for r in s if r == 1); f = F(1, 2 ** (k - 1))
        for r in s:
            if r >= 2: f *= P3[r + 1]
        best.append((f * (F(1, 2) if R >= 2 else 1) * 8192, s, R))
best.sort(reverse=True)
print('level of 5, structures with a single element, with c(r+1) + E3(r+1) in place of BB(r+1): the largest:', [(str(v), s, R) for v, s, R in best[:6]])
print('without a single element, with sigma(T) - sigma(P) = +-3 and E3(7): 352, 160, 86, 76, 136 (rtab.out)')
print('then: 756 + 352 + 78 + 6 + 2 =', 756 + 352 + 78 + 6 + 2)

# ---- (f1), (f2) for other sizes: the share of the event built from them, by enumeration
from itertools import product
def count_event(sizes, allowed):
    pos = []; t = 0
    for r in sizes: pos.append(range(t, t + r)); t += r
    cnt = 0
    for e in product((1, -1), repeat=t):
        sg = [sum(e[i] for i in rg) for rg in pos]; ok = True
        for i in range(len(sizes)):
            for j in range(len(sizes)):
                if sizes[i] == 2 and sizes[j] == 2 and sg[i] != sg[j]: ok = False
                if sizes[i] == 3 and sizes[j] == 2 and (sg[i] - sg[j]) not in allowed: ok = False
        if ok: cnt += 1
    return F(cnt, 2 ** t)
print('\neleven elements, ((3,2,2,2,2); 0): (f1), (f2) give', count_event((3, 2, 2, 2, 2), (3, -3, 5, -5)) * 1024, 'of 1024; with +-3 only:',
      count_event((3, 2, 2, 2, 2), (3, -3)) * 1024, '; the first text\'s Lemma 3 has 32')
print('twelve elements, ((3,3,2,2,2); 0): (f1), (f2) give', count_event((3, 3, 2, 2, 2), (3, -3, 5, -5)) * 2048, 'of 2048; with +-3 only:',
      count_event((3, 3, 2, 2, 2), (3, -3)) * 2048, '; Proposition 5 of the third text has', BB[5] ** 2 / 2 * 2048)

# ---- the largest multiset met for a 3-split other than (11,1,1): its counts by divisor
import numpy as np
B = [20150, 57728, 19229, 62000, 6335, 61430, 64655, 39501, 1652, 28310, 39270, 12985, 12180]; n = 75075
M = Mod(n); bad = M.bad(B); tot = np.zeros(4096, bool)
print('\nthe multiset', B, 'on Z_%d:' % n, '3-split', split3(B, n), '; full groups:', {q: {i: [(g[0], g[1]) for g in v] for i, v in fullgroups(B, n, q).items()} for q in (5, 7, 11, 13)})
for d in M.divs:
    if bad[d].any(): print('   bad at', d, ':', 2 * int(bad[d].sum()))
    tot |= bad[d]
print('   total', 2 * int(tot.sum()))
