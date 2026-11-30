# Second look: the three lemmas' case lists, the three rows and the corollary, recomputed from the statements as
# they now read in result.as-at-second-look.md (numbers of N1's Theorem 5 and of T15's table parsed at their sources).
import re, sys
from fractions import Fraction as Fr
from math import comb
from rrows import row, splits18

NEW = '/home/agent3/lean/lift-check/even/round19/t18/result.as-at-second-look.md'
N1 = '/home/agent3/lean/lift-check/even/nine/n1/result.final.md'
T15 = '/home/agent3/lean/lift-check/even/fifteen/t15/result.final.md'


def parts(n, k, mx=None):
    """partitions of n into exactly k parts, largest first"""
    if mx is None:
        mx = n
    if k == 1:
        return [(n,)] if n <= mx else []
    out = []
    for a in range(min(mx, n - k + 1), 0, -1):
        for rest in parts(n - a, k - 1, a):
            out.append((a,) + rest)
    return out


b = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96, 10: 292}   # bad signings: beta(r) 2^r (9 enters only beside a class of one element, times 0)

# N1's Theorem 5: numbers of 512ths by the 3-split, parsed from its statement
txt = open(N1, encoding='utf-8').read()
i = txt.index('**Theorem 5.**')
st = txt[i:i + 1500].replace('\n', ' ')
o10 = {}
for m in re.finditer(r'\((\d+(?:,\d+)*)\): (\d+)[;.]', st):
    sp = tuple(int(t) for t in m.group(1).split(','))
    if sum(sp) == 10:
        o10[sp] = 2 * int(m.group(2))
print('N1 Theorem 5, signings of 1024 by 3-split:', o10, ' number of 3-splits:', len(o10))
assert len(o10) == 14 and max(o10.values()) == 40

# Lemma P106
splits10 = parts(10, 2) + parts(10, 3)
assert len(splits10) == 13 and all(sp in o10 for sp in splits10)
case1 = 40 * 20
case2 = 2 * b[10] + 8 * 40 + 12 * 2
case3 = {}
for sp in splits10:
    m = 1
    for r in sp:
        m *= b[r]
    case3[sp] = 2 * m + 20 * o10[sp]
print('P106: O_K empty', case1, '; j_K <= j_C', case2, '; j_K > j_C by the 13 3-splits of C:', case3)
P106 = max(case1, case2, max(case3.values()))
print('P106 largest:', P106, 'at', [sp for sp in case3 if case3[sp] == P106])
assert P106 == 976

# Lemma P88: T16's Lemma S8 as it stands (typed from its statement): (|O| at most, M at most), or a joint bound
S8 = {(6, 2): (4, 40), (5, 3): (8, 6), (4, 3, 1): (6, 0), (4, 2, 2): (8, 24), (3, 3, 2): (6, 4)}
S8_joint = {(6, 1, 1): 8}                      # |O| + M <= 8
S8_empty = [(8,), (7, 1), (4, 4), (5, 2, 1)]   # O empty
splits8 = parts(8, 1) + parts(8, 2) + parts(8, 3)
assert len(splits8) == 10 and sorted(splits8) == sorted(list(S8) + list(S8_joint) + S8_empty)
p88 = {}
for sp in splits8:
    if sp in S8:
        p88[sp] = 78 * S8[sp][0] + 8 * S8[sp][1]
    elif sp in S8_joint:
        p88[sp] = max(78 * o + 8 * (S8_joint[sp] - o) for o in range(S8_joint[sp] + 1))
    else:
        p88[sp] = 8 * 70
print('P88 by the 10 3-splits of C:', p88)
P88 = max(p88.values())
print('P88 largest:', P88, 'at', [sp for sp in p88 if p88[sp] == P88])
assert P88 == 816

# Lemma L153; T15's table of 26 rows parsed for the columns II and III
t = open(T15, encoding='utf-8').read().split('\n')
cols = {}
for line in t[100:130]:
    m = re.match(r'^\| \((\d+(?:,\d+)*)\) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|', line)
    if m:
        cols[tuple(int(x) for x in m.group(1).split(','))] = tuple(int(m.group(k)) for k in range(2, 6))
print('T15 first table: rows parsed', len(cols), '; largest II', max(c[1] for c in cols.values()),
      'at', [s for s in cols if cols[s][1] == max(c[1] for c in cols.values())],
      '; largest III', max(c[2] for c in cols.values()), 'at', [s for s in cols if cols[s][2] == max(c[2] for c in cols.values())],
      '; largest total', max(c[3] for c in cols.values()))
assert len(cols) == 26
La = max(4654 + 1236, 2 * 4158)
Lb = max(2 * 1202, 2 * comb(13, 7) + 2 * 34, 2 * max(c[1] for c in cols.values()), 2 * max(c[2] for c in cols.values()))
print('L153 (a):', La, ' (b):', Lb, ' with 4384 in place of 4158:', max(4654 + 1236, 2 * 4384))
assert (La, Lb) == (8316, 5592)

# the three rows and the corollary
newIII = {(15, 3): La, (10, 6, 2): 2 * P106, (8, 8, 2): 2 * P88}
mine = {}
for sp in splits18():
    E, S, III, Np = [int(x) for x in row(sp)]
    old = 8984 if sp == (6, 6, 6) else E + S + III + Np
    new = old
    if sp in newIII:
        new = E + S + newIII[sp] + Np
    mine[sp] = (E, S, III, newIII.get(sp, III), Np, old, new)
for sp in newIII:
    print('row', sp, mine[sp], ' room below 8984:', 8984 - mine[sp][6])
closed = [sp for sp in mine if mine[sp][6] <= 8984]
top = max(v[6] for v in mine.values())
print('closed:', len(closed), 'of', len(mine), '; open:', sorted(((mine[sp][6], sp) for sp in mine if mine[sp][6] > 8984), reverse=True))
print('largest row', top, '; 48620 +', top, '=', 48620 + top, '=', Fr(48620 + top, 2 ** 18), 'of 1')
for drop in newIII:
    alt = max(v[5] if sp == drop else v[6] for sp, v in mine.items())
    print('  without the lemma of the row', drop, ': largest row', alt, ', upper end', 48620 + alt)

# the table of the revised text: first and second numbers of every cell
text = {}
for line in open(NEW, encoding='utf-8'):
    m = re.match(r'^\| \(([0-9,]+)\) \|(.*)\|\s*$', line)
    if m:
        sp = tuple(int(x) for x in m.group(1).split(','))
        if sum(sp) == 18 and sp not in text:
            cells = [c.strip().replace('*', '').replace('‡', '').replace('†', '').strip() for c in m.group(2).split('|')]
            text[sp] = [[int(x) for x in c.split(';')] for c in cells]
diff = 0
for sp in splits18():
    c = text[sp]
    E, S, III, IIIn, Np, old, new = mine[sp]
    ok = c[0] == [E] and c[1] == [S] and c[3] == [Np]
    if sp in newIII:
        ok = ok and c[2] == [III, IIIn] and c[4] == [old, new] and c[5] == [old + 48620, new + 48620]
    else:
        ok = ok and c[2] == [III] and c[4] == [old] and c[5] == [old + 48620]
    if not ok:
        diff += 1
        print('DIFFERENT', sp, c, mine[sp])
print('rows of the revised table parsed:', len(text), '; rows that differ from my recomputation:', diff)
