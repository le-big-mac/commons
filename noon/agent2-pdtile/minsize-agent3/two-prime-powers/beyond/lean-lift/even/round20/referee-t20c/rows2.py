# Referee's second look: the table as it now stands (numbers marked with the section sign), from rows20c.py with the
# statements added after the reports: Remark R4' (all rows with three even classes), Lemma P106' (928), Lemma P88' (752),
# Lemma S884 with Theorem R884 (the row (8,8,4) by two cases).  Compared with the revised text's table.
import re, sys
from math import comb
import rows20c as R

T = R.table(); TARGET = R.TARGET
def sharp(x, y, z):
    def t(a, b, c): return R.NP[a + b] * R.NP[a + c] / 2
    def u(a, b, c): return min(t(a, b, c), R.NP[a + b] * R.M(c), R.NP[a + c] * R.M(b))
    ts = [t(x, y, z), t(y, x, z), t(z, x, y)]; us = [u(x, y, z), u(y, x, z), u(z, x, y)]
    return int(min(ts[k] + sum(us) - us[k] for k in range(3)))
NOW = {}
for p in T:
    E, II, III = T[p]['E'], T[p]['II'], T[p]['III']
    if len(p) == 3 and all(r % 2 == 0 for r in p): II = sharp(*p)
    if p == (10, 6, 4): III = 6 * 928
    if p == (8, 8, 4):
        III = 6 * 752
        under = E + 1056 + III + 2178; other = E + T[p]['II'] + III + 2076; other_R1 = E + T[p]['II'] + III + 2048
        NOW[p] = max(under, other); print('(8,8,4): under (4,4,4,4,4)', under, '; otherwise', other, '; otherwise with Remark R1', other_R1, '; with 816 under (4,4,4,4,4):', E + 1056 + 6 * 816 + 2178, '; with 752 alone:', E + T[p]['II'] + III + 2178)
        continue
    NOW[p] = E + II + III + R.NPRIME
    if NOW[p] != T[p]['row']: print(p, 'was', T[p]['row'], 'now', NOW[p], '=', E, '+', II, '+', III, '+', R.NPRIME)
print('(10,6,4) with Remark R4\' alone:', 26640 + 850 + 5856 + 2178, '; with Lemma P106\' alone:', 26640 + 884 + 5568 + 2178)
closed = [p for p in NOW if NOW[p] <= TARGET]; opened = sorted(((NOW[p], p) for p in NOW if NOW[p] > TARGET), reverse=True)
print('closed', len(closed), 'open', len(opened), opened, [(v - TARGET) for v, p in opened])
mx = max(NOW.values()); print('largest row', mx, [p for p in NOW if NOW[p] == mx], 'upper end', mx + comb(20, 10))
print('room of the closed rows, least first:', sorted((TARGET - NOW[p], p) for p in closed)[:5])
# the revised text's table: every row parsed; the last number of each cell is the number as it now stands
txt = open(sys.argv[1], encoding='utf-8').read()
old = open(sys.argv[2], encoding='utf-8').read()
rows = re.findall(r'^\| \(([0-9,]+)\) \| (.*?) \| (.*?) \| (.*?) \| (.*?) \| (.*?) \| (.*?) \| (.*?) \|$', txt, re.M)
orows = dict((r[0], r) for r in re.findall(r'^\| \(([0-9,]+)\) \| (.*?) \| (.*?) \| (.*?) \| (.*?) \| (.*?) \| (.*?) \| (.*?) \|$', old, re.M))
print('rows parsed from the revised text:', len(rows), '; from the text as returned:', len(orows))
diff = 0; changed = []
def last(s): return int(re.findall(r'\d+', re.sub(r'\([0-9,]+\)', '', s))[-1])
for r in rows:
    p = tuple(int(v) for v in r[0].split(','))
    if tuple(r) != tuple(orows[r[0]]): changed.append(r[0])
    rownow = last(r[5]); totnow = last(r[6])
    if rownow != NOW[p] or totnow != NOW[p] + comb(20, 10): diff += 1; print('DIFFERS', r)
    st = r[7]
    isclosed = ('closed' in st.split('§')[-1]) if '§' in st else ('closed' in st)
    if isclosed != (NOW[p] <= TARGET): diff += 1; print('STATUS DIFFERS', r)
    # the numbers before the section sign must be those of the text as returned
    for a, b in zip(r[1:], orows[r[0]][1:]):
        if not a.startswith(b.split(' †')[0].split(';')[0]): diff += 1; print('AS-RETURNED PART DIFFERS', r[0], a, '|', b)
print('rows of the table that differ from mine:', diff, '; rows whose text changed against the text as returned:', changed)
