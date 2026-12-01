# NUM-B: T23's rows (its Lemma S23, as returned) against my rules with T23's inputs (N = 240278, nu'(18) = 2412, no special rule
# for (17,3,3)), and against O23's rows; lists the rows where the two texts differ, column by column.
import re, sys
src = open('nb_table.py').read()
src = src[:src.rindex('main()')]
g = {}
exec(src, g)
t23 = open('../t23/result.as-returned.md').read()
rows23 = {}
for mm in re.finditer(r'\(([0-9,]+)\): (\d+) \+ (\d+), (\d+)', t23):
    sp = tuple(int(x) for x in mm.group(1).split(','))
    if sum(sp) == 23 and sp not in rows23:
        rows23[sp] = (int(mm.group(2)), int(mm.group(3)), int(mm.group(4)))
print('rows parsed from T23:', len(rows23))
# my rules with O23's inputs
o = {}
for sp in g['splits'](23):
    name, II, III = g['row'](sp)
    if name != 'single3':
        o[sp] = (II, III, g['NB'] + II + III)
# my rules with T23's inputs
g['NUP'][18] = 2412
g['NB'] = 240278
t = {}
for sp in g['splits'](23):
    name, II, III = g['row'](sp, special=False)
    if name != 'single3':
        t[sp] = (II, III, 240278 + II + III)
bad = [(k, t[k], rows23.get(k)) for k in t if rows23.get(k) != t[k]]
print('T23 rows that differ from my rules with T23 inputs:', len(bad), bad)
print('largest T23 row:', max((v[2], k) for k, v in rows23.items()))
nII = [(k, o[k][0], rows23[k][0]) for k in o if o[k][0] != rows23[k][0]]
nIII = [(k, o[k][1], rows23[k][1]) for k in o if o[k][1] != rows23[k][1]]
print('rows where column II differs (split, O23, T23):', len(nII))
for x in nII:
    print('   ', x, 'difference', x[2] - x[1])
print('rows where column III differs:', len(nIII), nIII)
print('rows where total differs by other than 2412:', [(k, o[k][2], rows23[k][2]) for k in o if rows23[k][2] - o[k][2] != 2412])
# what T23's table would read with 544 and with the (17,3,3) rule, N = 240278
g['NUP'][18] = 544
tt = {}
for sp in g['splits'](23):
    name, II, III = g['row'](sp)
    if name != 'single3':
        tt[sp] = 240278 + II + III
print('with N = 240278, nu\'(18) = 544 and the rule for (17,3,3): largest row', max((v, k) for k, v in tt.items()))
# robustness of O23's rows to the values for 18, 20, 21
g['NB'] = 237866
for r, alt, what in ((18, 57898, "T18's own 57898"), (20, 220314, "T20's own 220314")):
    old = g['B'][r]
    g['B'][r] = alt
    ch = []
    for sp in g['splits'](23):
        name, II, III = g['row'](sp)
        if name != 'single3' and (II, III, 237866 + II + III) != o[sp]:
            ch.append((sp, o[sp][2], 237866 + II + III))
    print('with', what, 'for b(%d): rows that change (split, O23 row, new row):' % r, ch)
    g['B'][r] = old
print('row (21,2) stays at most 798668 for b(21) up to', (798668 - 237866) // 2, 'and below 947100 for b(21) up to', (947098 - 237866) // 2,
      '; the first text\'s table bound 4*108221 =', 4 * 108221)
