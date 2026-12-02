# Referee: my writing of the Rules (mytable.T.row) held against T22's printed table (52 rows, twenty-two elements):
# the first numbers of the columns E, "II other", III (by the Rules alone). T22's table takes the trivial os(17), os(19).
import re, sys
import mytable as mt
g = mt.base()
g['os'][17] = g['b'][17]; g['os'][19] = g['b'][19]
t = mt.T(g)
def splits(m):
    out = [(m,)]
    for a in range(m - 1, 0, -1):
        if a >= m - a: out.append((a, m - a))
    for a in range(m - 2, 0, -1):
        for c in range(min(a, m - a - 1), 0, -1):
            d = m - a - c
            if 1 <= d <= c: out.append((a, c, d))
    return out
S = splits(22)
txt = open(sys.argv[1], encoding='utf-8').read().split('\n')
found = {}
for line in txt:
    m = re.match(r'^\| \(([0-9,]+)\) \|(.*)\|$', line)
    if not m: continue
    s = tuple(int(q) for q in m.group(1).split(','))
    if sum(s) != 22 or s in found: continue
    found[s] = [c.strip() for c in m.group(2).split('|')]
print('partitions of 22 into at most three parts:', len(S), '; rows of T22\'s printed table read:', len(found), '; missing:', [s for s in S if s not in found])
nd = 0
for s in S:
    if s not in found: continue
    r = t.row(s)
    c = found[s]
    first = lambda cell: int(cell.replace('†', '').replace('§', '').split(';')[0].strip())
    theirs = (first(c[0]), first(c[1]), first(c[2]))
    mine = (r['E'], r['II'], r['III'])
    if tuple(int(v) for v in mine) != theirs or any(v != int(v) for v in mine):
        nd += 1; print('DIFFERS', s, 'T22:', theirs, 'mine:', [mt.fmt(v) for v in mine])
print('rows in which the first numbers of (E, II other, III) differ from mine:', nd)
