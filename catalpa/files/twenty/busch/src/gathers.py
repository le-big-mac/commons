#!/usr/bin/env python3
"""Gather the two typings of Busch's table of sums (his pp. 11-12, PDF 21 and 22): compare cell by cell, hold each star's line "Sums" to the
lines above it, and write data/sums.tsv.      usage: gathers.py"""
import os, re, html
H = os.path.expanduser('~/busch/')
COLS = ['n', 'a', 'b', 'an', 'bn', 'ab', 'aa', 'bb', 'nn', 'm']
os.makedirs(H + 'type/typed', exist_ok=True)

def clean(x):
    return x.strip().replace('—', '-').replace('−', '-').replace('–', '-')

def rows(desk):
    f = H + 'type/desks/%s/reply.txt' % desk
    if not os.path.exists(f): return None
    s = html.unescape(open(f, encoding='utf-8').read())
    if 'BEGIN' not in s or 'END' not in s: return None
    out = []
    for line in s[s.index('BEGIN'):s.rindex('END')].split('\n'):
        c = [clean(x) for x in line.split('|')]
        if c[0] != 'S': continue
        assert len(c) == 13, (desk, line)
        out.append(c[1:])
    open(H + 'type/typed/%s.tsv' % desk, 'w').write(''.join('\t'.join(r) + '\n' for r in out))
    return out

def num(x):
    m = re.fullmatch(r'([+-]?)\s*(\d+)(?:\.(\d+))?', x)
    if not m: return None
    v = float(m.group(2) + '.' + (m.group(3) or '0'))
    return -v if m.group(1) == '-' else v

DEC = {}
f = H + 'type/decisions-sums.tsv'
if os.path.exists(f):
    for line in open(f, encoding='utf-8'):
        if line.startswith('#') or not line.strip(): continue
        p, k, col, val = line.rstrip('\n').split('\t')[:4]; DEC[(int(p), int(k), col)] = val

out = []; opens = 0; data = []; star = None
for p in (21, 22):
    got = [rows('s%d%s' % (p, s)) for s in 'ab']
    if any(g is None for g in got): out.append('PAGE %d: typings in hand %d of 2' % (p, sum(g is not None for g in got))); opens += 1; continue
    a, b = got
    if len(a) != len(b): out.append('PAGE %d: %d and %d lines  OPEN' % (p, len(a), len(b))); opens += 1; continue
    for k, (ra, rb) in enumerate(zip(a, b), 1):
        c = list(ra)
        for j, (x, y) in enumerate(zip(ra, rb)):
            col = (['star', 'period'] + COLS)[j]
            if (p, k, col) in DEC: c[j] = DEC[(p, k, col)]; out.append('  page %d line %2d: %s by the file of decisions: %s (typed %s / %s)' % (p, k, col, c[j], x, y)); continue
            if x != y:
                if j == 0 and re.sub(r'\W', '', x).lower()[:4] == re.sub(r'\W', '', y).lower()[:4]: continue        # a star's name spelled a little differently
                out.append('  page %d line %2d: typings differ: %s %s / %s  OPEN' % (p, k, col, x, y)); opens += 1
        if c[0] not in ('-', ''): star = c[0]
        per = c[1].strip('.').strip()
        v = [num(x) for x in c[2:]]
        if any(x is None for x in v): out.append('  page %d line %2d: a figure is missing or unread: %s  OPEN' % (p, k, ' | '.join(c))); opens += 1; continue
        data.append((star, per, p, k) + tuple(v))
# each star's line of sums against the lines above it
stars = []
for r in data:
    if r[0] not in stars: stars.append(r[0])
for s in stars:
    per = [r for r in data if r[0] == s and r[1].lower() != 'sums']; tot = [r for r in data if r[0] == s and r[1].lower() == 'sums']
    if not tot: continue
    for j, q in enumerate(COLS):
        mine = sum(r[4 + j] for r in per)
        if abs(mine - tot[0][4 + j]) > 0.0151 + 0.005 * len(per):
            out.append('  %s: his line of sums for (%s) is %.2f and the lines above it add to %.2f' % (s, q, tot[0][4 + j], mine))
out.append('lines %d; stars %d; open %d' % (len(data), len(stars), opens))
open(H + 'type/compare-sums.out', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
if opens == 0:
    with open(H + 'data/sums.tsv', 'w') as g:
        g.write('# Busch 1838, pp. 11-12 (PDF 21, 22), typed twice: star, period (I..IV or Sums), PDF page, line, (n), (a), (b), (an), (bn), (ab), (aa), (bb), (nn), (m)\n')
        for r in data: g.write('\t'.join(str(x) for x in r) + '\n')
    print('written data/sums.tsv:', len(data), 'lines')
