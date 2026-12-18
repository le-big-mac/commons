#!/usr/bin/env python3
"""Gather the typists' replies for Bradley's two tables (the print of 1728, typed twice; the reprint of 1832, typed once),
compare them cell by cell, and write the data file from the typings and the written decisions.
usage: gather.py        writes type/typed/DESK.tsv, type/compare.out, data/tables.tsv"""
import os, re, html, sys
from fractions import Fraction
H = os.path.expanduser('~/bradley/')
DESKS = {'G': ['t22a', 't22b', 'r141a'], 'E': ['t24a', 't24b', 'r142a']}        # G: gamma Draconis; E: eta Ursae Majoris
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']

def rows(desk):
    f = H + 'type/desks/%s/reply.txt' % desk
    if not os.path.exists(f):
        return None
    s = html.unescape(open(f, encoding='utf-8').read())
    i = s.index('BEGIN'); j = s.index('END', i)
    out = []; year = None; month = None; later = None
    for line in s[i:j].split('\n'):
        c = [x.strip() for x in line.split('|')]
        if c[0] == 'HEAD':               # a heading line may carry the year of its own block, or of both blocks side by side
            ys = [int(m.group(1)) for m in (re.fullmatch(r'(1727|1728)\.?', x) for x in c[1:]) if m]
            if ys: year = ys[0]
            if len(ys) == 2: later = ys[1]
        if c[0] == 'BLOCK' and later is not None:
            year = later
        if c[0] != 'R':
            continue
        assert len(c) == 6, (desk, line)
        if re.fullmatch(r'1727|1728', c[1]): year = int(c[1])
        if c[3] == '-':                      # a line that carries the year alone
            continue
        if c[2] not in ('-', 'DASH'):
            assert c[2] in MONTHS, (desk, line); month = c[2]
        day = c[3].replace('th', '')
        out.append((year, month, day, c[4], c[5]))
    open(H + 'type/typed/%s.tsv' % desk, 'w').write(''.join('\t'.join(str(x) for x in r) + '\n' for r in out))
    return out

def val(x):
    """a typed figure as a number, or None if it holds a question mark"""
    if '?' in x: return None
    p = x.split(); v = Fraction(0)
    for q in p: v += Fraction(q)
    return float(v)

DEC = {}
f = H + 'type/decisions.tsv'
if os.path.exists(f):
    for line in open(f, encoding='utf-8'):
        if line.strip() and not line.startswith('#'):
            t, k, col, v, why = line.rstrip('\n').split('\t'); DEC[(t, int(k), col)] = v
out = []; data = []; nd = 0
for T in 'GE':
    R = [rows(d) for d in DESKS[T]]
    have = [(d, r) for d, r in zip(DESKS[T], R) if r is not None]
    out.append('TABLE %s: typings in hand: %s' % (T, ', '.join('%s (%d lines)' % (d, len(r)) for d, r in have)))
    n = {len(r) for d, r in have}; assert len(n) == 1, n; n = n.pop()
    for k in range(n):
        cells = []
        for ci, col in enumerate(('year', 'month', 'day', 'obs', 'hyp')):
            vs = [r[k][ci] for d, r in have]
            if (T, k + 1, col) in DEC:
                v = DEC[(T, k + 1, col)]; out.append('  line %2d %-5s  typed %s  DECIDED %s' % (k + 1, col, ' / '.join(str(x) for x in vs), v)); nd += 1
            else:
                if len(set(str(x) for x in vs)) != 1 or '?' in str(vs[0]):
                    out.append('  line %2d %-5s  typed %s  OPEN' % (k + 1, col, ' / '.join(str(x) for x in vs))); v = None
                else:
                    v = vs[0]
            cells.append(v)
        data.append((T, k + 1) + tuple(cells))
    out.append('  %d lines' % n)
opens = sum(1 for l in out if l.endswith('OPEN'))
out.append('places decided by the file of decisions: %d; places still open: %d' % (nd, opens))
open(H + 'type/compare.out', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
if opens == 0 and all(os.path.exists(H + 'type/desks/%s/reply.txt' % d) for T in 'GE' for d in DESKS[T]):
    with open(H + 'data/tables.tsv', 'w') as g:
        g.write('# Bradley 1728, the two tables of his letter: table (G gamma Draconis, more SOUTHERLY than about 7 Sept 1727; E eta Ursae Majoris, more NORTHERLY than about 17 Jan 1728), line, year, month, day as printed, by observation, by the hypothesis (seconds)\n')
        for T, k, y, m, d, o, h in data:
            g.write('%s\t%d\t%s\t%s\t%s\t%s\t%s\n' % (T, k, y, m, d, val(o), val(h)))
    print('written data/tables.tsv:', len(data), 'lines')
