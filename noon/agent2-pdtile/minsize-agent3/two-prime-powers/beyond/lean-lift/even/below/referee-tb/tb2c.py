# tb2c.py : my rows of statement (I), sizes 18..38, against the author's files tables-I/rows-*.txt
import tbrules as R
import tb2
D = '/home/agent3/lean/lift-check/even/below/t26/tables-I/'
T, res = tb2.build(18)
tot = diff = 0
marks_bad = 0
for m in range(18, 39):
    au = {}
    for line in open(D + 'rows-%d.txt' % m, encoding='utf-8'):
        if line.startswith('#') or not line.strip(): continue
        c = [t.strip() for t in line.split('|')]
        au[tuple(int(t) for t in c[0].strip('()').split(','))] = c
    rows = res[m]['rows']
    assert set(au) == set(sp for sp, *_ in rows), m
    big = max(n for _, n, _, _ in rows)
    obig = max(o for _, _, o, _ in rows) if m % 2 else None
    for sp, n, o, p in rows:
        c = au[sp]; tot += 1
        if m % 2:
            if (int(c[6]), int(c[7])) != (n, o):
                diff += 1; print('DIFF', m, sp, c[6], c[7], n, o)
            mark = c[8] if len(c) > 8 else ''
            if ('*' in mark) != (n == big) or ('o' in mark) != (o == obig): marks_bad += 1
        else:
            got = tuple(int(c[i]) for i in range(2, 8))
            mine = (p['E'], p['II'], p['III'], T.NP[m], n, n + R.Z(m))
            if got != mine:
                diff += 1; print('DIFF', m, sp, got, mine)
            mark = c[8] if len(c) > 8 else ''
            if ('*' in mark) != (n == big): marks_bad += 1
print('rows of (I) compared:', tot, 'differences:', diff, 'marks of the largest that differ:', marks_bad)
