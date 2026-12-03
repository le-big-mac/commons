# tbmore.py : (1) T24's table at 24 with the three single texts' own numbers; (2) the Rules alone from 18 on, odd sizes too;
# (3) which numbers each size takes, held against the lists of the theorem's (c)
import re
import tbrules as R
import tbrun as V

def t24_rows():
    s = R.rd(R.T24)
    a = s.index('| 3-split | equal sums | II other | III |')
    b = s.index('So **50 of the 61 first splits are closed')
    out = {}
    for line in s[a:b].split('\n'):
        c = [t.strip() for t in line.split('|')]
        if len(c) < 8 or not c[1].startswith('('):
            continue
        sp = tuple(int(t) for t in c[1].strip('()').split(','))
        cell = c[6]
        v = [int(x) for x in re.findall(r'\d+', cell)]
        out[sp] = (v[0], v[-1], '†' in cell)
    return out

print('== (1) twenty-four ==')
tab = t24_rows()
print('rows read from T24:', len(tab), '; rows with two numbers:', sum(1 for v in tab.values() if v[2]))
T, _ = V.base()
rows, _ = R.form(T, 24, {'D': False, 'R6pp': False})
mine = {sp: n for sp, n, _, _ in rows}
print('my Rules numbers ((R6) alone, no rule D) equal T24\'s first numbers in', sum(1 for sp in tab if tab[sp][0] == mine[sp]), 'of', len(tab), 'rows')
print('largest printed number (the last of a cell):', max((v[1], sp) for sp, v in tab.items()))
T3, _ = V.base(over={18: 57898, 20: 220294, 22: 851172})
rows3, _ = R.form(T3, 24, {'D': False, 'R6pp': False})
new = {sp: n for sp, n, _, _ in rows3}
ch = [(sp, mine[sp], new[sp], tab[sp]) for sp in tab if new[sp] != mine[sp]]
print('rows whose Rules number moves with b(18) = 57898, b(20) = 220294, b(22) = 851172 (split, before, after, T24 (first, last, two numbers)):')
for c in ch:
    print('   ', c)
# the largest row then: Rules' number where the cell has one number, T24's lemma number where it has two
fin = {sp: (tab[sp][1] if tab[sp][2] else new[sp]) for sp in tab}
# rows by a lemma with ONE printed number (L213, L195, R1842 are printed how?) are told below
print('largest row then (lemma numbers held in the nine rows with two numbers):', max((v, sp) for sp, v in fin.items()), '-> total', 2704156 + max(fin.values()))
print('rows with one printed number that is not my Rules number:', [(sp, tab[sp], mine[sp]) for sp in tab if not tab[sp][2] and tab[sp][0] != mine[sp]])
# with R's full Statement 4 (rule D, (R6'')) at 24
for lab, over in (('joined values', None), ('three upper numbers', {18: 57898, 20: 220294, 22: 851172})):
    Tx, _ = V.base(over=over)
    r, _ = R.form(Tx, 24)
    big = max(n for _, n, _, _ in r)
    print('Statement 4 alone at 24,', lab, ':', 2704156 + big, 'at', [sp for sp, n, _, _ in r if n == big])

print('== (2) the Rules alone from a first size on, even AND odd sizes (b by Statement 4 / Statement 2; NP, NU of T24) ==')
for first in (24, 23, 22, 21, 20, 19, 18, 17, 16, 14, 12, 10):
    T, _ = V.base()
    vals = []
    for m in range(first, 25):
        rows, took = R.form(T, m)
        big = max(n for (_, n, _, _) in rows)
        T.b[m] = R.Z(m) + big if m % 2 == 0 else big
        assert T.os.get(m, 0) <= T.b[m] if m % 2 else True
        vals.append((m, T.b[m]))
    res = V.recursion(T)
    X = [res[m]['X'] for m in range(26, 39, 2)]
    cl = [x * x * m < 4 ** m for x, m in zip(X, range(26, 39, 2))]
    print('  from', first, ':', vals)
    print('     X:', X, 'closes:', cl, 'shares:', [V.share_up(x, m) for x, m in zip(X, range(26, 39, 2))])

print('== (3) what each size takes, against the theorem\'s (c) ==')
T, _ = V.base()
res = V.recursion(T)
ok = True
for m in range(25, 39):
    tk = res[m]['took']
    kinds = {k: sorted(r for kk, r in tk if kk == k) for k in ('b', 'os', 'NP', 'NU')}
    if m % 2:
        exp_os = [m - 4, m - 2]
        good = (kinds['os'] == exp_os and max(kinds['b']) == m - 2 and max(kinds['NP']) == m - 1 and max(kinds['NU']) == m
                and (m - 2) in kinds['NU'])
    else:
        good = (max(kinds['os']) == m - 3 and max(kinds['b']) == m - 2 and max(kinds['NP']) == m and max(kinds['NU']) == m - 1)
    ok &= good
    print(m, 'b up to', max(kinds['b']), '| os', (kinds['os'] if m % 2 else 'up to %d' % max(kinds['os'])), '| NP up to', max(kinds['NP']), '| NU up to', max(kinds['NU']), '| as (c) says:', good)
print('all as (c) says:', ok)
# b(23) and the rows that take it at 25, 26
for m in (25, 26):
    T.cur = None
    cnt = 0
    for sp in R.splits(m):
        T.took = set()
        if m % 2: R.odd_row(T, sp, m, {})
        else: R.even_row(T, sp, m, {})
        if ('b', 23) in T.took:
            cnt += 1; print('   size', m, 'row', sp, 'takes b(23)')
