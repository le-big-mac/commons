#!/usr/bin/env python3
"""Gather the two typings of Busch's printed equations for each star (his pp. 13-15, PDF 23-25) and write data/eqs.tsv.
Each equation: constant, the terms in y, y', y'', i', k (a hyphen where no term is printed).      usage: gathere.py"""
import os, re, html
H = os.path.expanduser('~/busch/')
def clean(x): return x.strip().replace('—', '-').replace('−', '-').replace('–', '-')
def rows(desk):
    f = H + 'type/desks/%s/reply.txt' % desk
    if not os.path.exists(f): return None
    s = html.unescape(open(f, encoding='utf-8').read())
    if 'BEGIN' not in s or 'END' not in s: return None
    out = []
    for line in s[s.index('BEGIN'):s.rindex('END')].split('\n'):
        c = [clean(x) for x in line.split('|')]
        if c[0] == 'E':
            assert len(c) == 8, (desk, line); out.append(c[1:])
    open(H + 'type/typed/%s.tsv' % desk, 'w').write(''.join('\t'.join(r) + '\n' for r in out))
    return out
def num(x):
    if x in ('-', ''): return ''
    m = re.fullmatch(r'([+-]?)\s*(\d+)(?:\.(\d+))?', x)
    if not m: return None
    return ('-' if m.group(1) == '-' else '') + m.group(2) + '.' + (m.group(3) or '0')
out = []; opens = 0; data = []; star = None
for p in (23, 24, 25):
    got = [rows('e%d%s' % (p, s)) for s in 'ab']
    if any(g is None for g in got): out.append('PAGE %d: typings in hand %d of 2' % (p, sum(g is not None for g in got))); opens += 1; continue
    a, b = got
    if len(a) != len(b): out.append('PAGE %d: %d and %d equations  OPEN' % (p, len(a), len(b))); opens += 1; continue
    for k, (ra, rb) in enumerate(zip(a, b), 1):
        for j, (x, y) in enumerate(zip(ra, rb)):
            if x != y and not (j == 0 and re.sub(r'\W', '', x).lower()[:5] == re.sub(r'\W', '', y).lower()[:5]):
                out.append('  page %d equation %2d: typings differ in cell %d: %s / %s  OPEN' % (p, k, j + 1, x, y)); opens += 1
        if ra[0] not in ('-', ''): star = ra[0]
        v = [num(x) for x in ra[1:]]
        if any(x is None for x in v): out.append('  page %d equation %2d: a term is unread: %s  OPEN' % (p, k, ' | '.join(ra))); opens += 1; continue
        data.append((star, p, k) + tuple(v))
# each star's equations among themselves: the term of unknown j in equation i is the term of unknown i in equation j
stars_ = []
for r in data:
    if r[0] not in stars_: stars_.append(r[0])
for s in stars_:
    e = [r[3:] for r in data if r[0] == s]; cols = [j for j in range(1, 6) if any(r[j] != '' for r in e)]
    if len(cols) != len(e): out.append('  %s: %d equations and %d unknowns' % (s, len(e), len(cols))); continue
    for i in range(len(e)):
        for j in range(i + 1, len(e)):
            if e[i][cols[j]] != e[j][cols[i]]: out.append('  %s: equation %d prints %s for unknown %d where equation %d prints %s for unknown %d' % (s, i + 1, e[i][cols[j]], j + 1, j + 1, e[j][cols[i]], i + 1))
out.append('equations %d; stars %d (%s); open %d' % (len(data), len(stars_), ', '.join(stars_), opens)); print('\n'.join(out))
open(H + 'type/compare-eqs.out', 'w').write('\n'.join(out) + '\n')
if opens == 0:
    with open(H + 'data/eqs.tsv', 'w') as g:
        g.write('# Busch 1838, pp. 13-15 (PDF 23-25), typed twice: star, PDF page, equation on the page, constant, y, y\', y\'\', i\', k (empty where no term is printed)\n')
        for r in data: g.write('\t'.join(str(x) for x in r) + '\n')
    print('written data/eqs.tsv')
