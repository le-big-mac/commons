#!/usr/bin/env python3
"""Gather the two typings of the list of CORRECTIONS "communicated by Dr. Busch after the Tables were printed" (his p. 56, in the copy
~/busch/lit/rich/rich.pdf, PDF 90; the first copy lacks the leaf) and write data/corrections.tsv.      usage: gatherc.py"""
import os, re, html
H = os.path.expanduser('~/busch/')
def rows(desk):
    f = H + 'type/desks/%s/reply.txt' % desk
    if not os.path.exists(f): return None
    s = html.unescape(open(f, encoding='utf-8').read())
    if 'BEGIN' not in s or 'END' not in s: return None
    out = []
    for line in s[s.index('BEGIN'):s.rindex('END')].split('\n'):
        c = [x.strip().replace('—', '-').replace('–', '-') for x in line.split('|')]
        if c[0] == 'C':
            assert len(c) == 6, (desk, line); out.append(c[1:])
    return out
a, b = rows('c56a'), rows('c56b'); opens = 0; out = []
if a is None or b is None: print('typings in hand', (a is not None) + (b is not None), 'of 2'); raise SystemExit(1)
if len(a) != len(b): print('the typings have %d and %d lines  OPEN' % (len(a), len(b))); raise SystemExit(1)
norm = lambda x: re.sub(r'[\s.]+$', '', re.sub(r'\s+', ' ', x)).lower().replace('æ', 'ae')
page = None; data = []
for k, (ra, rb) in enumerate(zip(a, b), 1):
    for j, (x, y) in enumerate(zip(ra, rb)):
        if norm(x) != norm(y): out.append('line %d cell %d: typings differ: %r / %r  OPEN' % (k, j + 1, x, y)); opens += 1
    if re.fullmatch(r'\d+\.?', ra[0]): page = int(ra[0].rstrip('.'))
    data.append((page, ra[1], ra[2], ra[3].rstrip('.') if not re.search(r'[A-Za-z]', ra[3]) else ra[3], ra[4].rstrip('.') if not re.search(r'[A-Za-z]', ra[4]) else ra[4]))
out.append('lines %d; open %d' % (len(data), opens)); print('\n'.join(out))
open(H + 'type/compare-corr.out', 'w').write('\n'.join(out) + '\n')
if opens == 0:
    with open(H + 'data/corrections.tsv', 'w') as g:
        g.write('# Busch 1838, p. 56 of the tables: "CORRECTIONS communicated by Dr. Busch after the Tables were printed", typed twice from the second copy: page of the tables, date or star, column, for, read\n')
        for r in data: g.write('\t'.join(str(x) for x in r) + '\n')
    print('written data/corrections.tsv')
