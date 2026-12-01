import re, sys
t = open('../t23/result.as-returned.md', encoding='utf-8').read()
o = open('../o23/result.as-returned.md', encoding='utf-8').read()
# T23 rows: "(a,b,c): II + III, total"
start = t.index('(23): 0 + 0, 240278')
end = t.index('(number of 3-splits: 56')
rows_t = {}
for m in re.finditer(r'\(([\d,]+)\): (\d+) \+ (\d+), (\d+)', t[start:end]):
    rows_t[tuple(int(x) for x in m.group(1).split(','))] = (int(m.group(2)), int(m.group(3)), int(m.group(4)))
rows_o = {}
for m in re.finditer(r'^\| \(([\d,]+)\) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|', o, re.M):
    rows_o[tuple(int(x) for x in m.group(1).split(','))] = (int(m.group(2)), int(m.group(3)), int(m.group(4)), int(m.group(5)))
print('rows T23', len(rows_t), 'rows O23', len(rows_o), 'same keys', set(rows_t) == set(rows_o))
nd = 0
for k in sorted(rows_t, reverse=True):
    if k not in rows_o:
        print('missing in O23', k); continue
    ii_t, iii_t, tot_t = rows_t[k]
    n_o, ii_o, iii_o, tot_o = rows_o[k]
    assert tot_t == 240278 + ii_t + iii_t, k
    assert tot_o == n_o + ii_o + iii_o, k
    if (ii_t, iii_t) != (ii_o, iii_o):
        nd += 1
        print('differs', k, 'T23 II,III', ii_t, iii_t, 'O23 II,III', ii_o, iii_o, 'II diff', ii_t - ii_o, 'III diff', iii_t - iii_o, 'totals', tot_t, tot_o)
print('rows that differ in II or III:', nd, '; N column of O23:', set(v[0] for v in rows_o.values()))
print('largest T23', max((v[2], k) for k, v in rows_t.items()), 'largest O23', max((v[3], k) for k, v in rows_o.items()))
print('T23 rows above 798668:', sorted(((v[2], k) for k, v in rows_t.items() if v[2] > 798668), reverse=True))
