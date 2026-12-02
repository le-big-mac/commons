"""Z20: the table of Theorem 7, formed from the table of T20's Theorem A20 (round20/t20/result.final.md, read here as data):
for the 36 first splits that are not three even classes, the bound for |Z(C)| is the column III (two classes) or the sum
of the columns "equal sums", "II other", "III" (three classes), each cell with its LAST number (the one with the lemma
that T20's proof names, or with the referees' statements marked there);
for the eight first splits of three even classes: E + S + III with the numbers named in the text (S: a bound for |S'(C)|;
III: a bound for |Z_III(C)|).  Prints the rows in falling order and the two maxima."""
import re
import iitab
T20 = '/home/agent3/lean/lift-check/even/round20/t20/result.final.md'
rows = {}
for line in open(T20, encoding='utf-8'):
    m = re.match(r'\| \(([0-9,]+)\) \|(.*)\|\s*$', line)
    if not m: continue
    k = tuple(int(x) for x in m.group(1).split(','))
    cells = [c.strip() for c in m.group(2).split('|')]
    if len(cells) < 7 or sum(k) != 20 or k in rows: continue      # the first table only: the table of Theorem A20
    def last(c):
        c = c.split('under')[0] if 'under' in c else c
        return int(re.findall(r'\d+', c.replace('**', ''))[-1])
    def first(c): return int(re.findall(r'\d+', c)[0])
    rows[k] = dict(E=first(cells[0]), S=first(cells[1]) if 'under' in cells[1] else last(cells[1]), III=last(cells[2]), raw=cells[:3])
assert len(rows) == 44, len(rows)
even3 = {k: v for k, v in rows.items() if len(k) == 3 and all(x % 2 == 0 for x in k)}
assert sorted(even3) == sorted(k for k, _, _ in iitab.ROWS)
for k in even3: assert rows[k]['E'] == iitab.E(k)
# three even classes: (S for all C, how; III for Z, how)
GEN = {(16, 2, 2): (1088, 8904), (14, 4, 2): (816, 6960), (12, 6, 2): (680, 7408), (12, 4, 4): (816, 5256),
       (10, 8, 2): (1072, 7008), (10, 6, 4): (850, 4968), (8, 8, 4): (1120, 4512), (8, 6, 6): (468, 4544)}
for k, (s, iii) in GEN.items():
    assert s <= rows[k]['S'] and iii <= rows[k]['III'] or k == (16, 2, 2), (k, rows[k])
    if s != rows[k]['S']: print('   row %s: S %d here, T20\'s column has %d' % (k, s, rows[k]['S']))
    if iii != rows[k]['III']: print('   row %s: III %d here, T20\'s column has %d' % (k, iii, rows[k]['III']))
out = []
for k, v in rows.items():
    if k in GEN: out.append((v['E'] + GEN[k][0] + GEN[k][1], k, v['E'], GEN[k][0], GEN[k][1], 'three even classes'))
    elif len(k) <= 2: out.append((v['III'], k, 0, 0, v['III'], 'column III'))
    else: out.append((v['E'] + v['S'] + v['III'], k, v['E'], v['S'], v['III'], 'the three columns'))
out.sort(reverse=True)
print('bound for |Z(C)| | 3-split | E | S | III | how')
for r in out: print(' | '.join(str(x) for x in r))
others = [r for r in out if r[1] not in GEN]
print('largest of all: %d at %s; largest outside the eight rows of three even classes: %d at %s; rows above 31776: %s'
      % (out[0][0], out[0][1], others[0][0], others[0][1], [r[1] for r in out if r[0] > 31776]))
print('with T20\'s columns alone (no row text):', sorted(((v['E'] + v['S'] + v['III'] if len(k) == 3 else v['III']), k) for k, v in rows.items())[-8:])
assert out[0][0] == 32872 and others[0][0] == 30688
