#!/usr/bin/env python3
"""After the run: why does his aberration column for beta Draconis leave 1.9 seconds against the modern shape? Line by line.
usage: diag_beta.py > after/out/diag_beta.out"""
import os, sys, math
sys.path.insert(0, os.path.expanduser('~/wansted/src'))
import wansted as W
D = W.load(); rows = D['B']; tb = W.Table('B', rows, 'noon')
ok = [i for i in range(len(rows)) if rows[i].get('aber') is not None]
print('beta Draconis: %d lines; with a sign for the aberration from the line\'s arithmetic %d; without %d' % (len(rows), sum(rows[i]['sa'] is not None for i in ok), sum(rows[i]['sa'] is None for i in ok)))
bad = 0
for i in ok:
    r = rows[i]; mod = 19.4 / 0.9693 * tb.u[i]; his = None if r['sa'] is None else -W.NORTH['B'] * r['sa'] * r['aber']
    if his is None or abs(his - mod) > 1.0:
        bad += 1
        print('  p.%d line %2d  %d-%02d-%02d  his figure %5.1f  the sign in the line\'s arithmetic %s  northward by my reading %s  modern at 19.4: %+6.1f   reduced %.1f prec %.1f (sign %s) corrected %.1f' %
              (r['page'], r['line'], r['y'], r['m'], r['d'], r['aber'], r['sa'], 'none' if his is None else '%+.1f' % his, mod, r['reduced'], r['prec'], r['sp'], r['corr']))
print('lines more than a second from the modern shape, or with no sign: %d' % bad)
