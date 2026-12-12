#!/usr/bin/env python
"""Holds the program's table for the made-up stations against what was
put in.  Usage: python -I test_fakes.py FAKE_DIR  (after make_fakes.py and
hotday.py FAKE_DIR/kl FAKE_DIR/out)"""
import sys
import os
import math

import numpy as np

fake = sys.argv[1]
W = 2 * math.pi / 365


def read(path):
    with open(path) as f:
        head = f.readline().rstrip('\n').split('\t')
        return head, {l.split('\t')[0]: dict(zip(head, l.rstrip('\n').split('\t')))
                      for l in f if l.strip()}


eh, exp = read(os.path.join(fake, 'expected.tsv'))
th, got = read(os.path.join(fake, 'out', 'table.tsv'))
print('table header:', th)
fails = 0
cols = ['years', 'summer', 'winter', 'onewave', 'halfrange', 'summer_max',
        'summer_min', 'summer_6190', 'onewave_6190']
for sid in sorted(exp):
    e = exp[sid]
    tol = float(e['tolerance'])
    if sid not in got:
        print(sid, 'FAIL: not in the table')
        fails += 1
        continue
    g = got[sid]
    bits = []
    for c in cols:
        if e[c] == '' or g[c] == '':
            ok = e[c] == g[c]
        else:
            ok = abs(float(e[c]) - float(g[c])) <= (0 if c == 'years' else tol)
        bits.append('%s: put in %s, came out %s%s'
                    % (c, e[c] or '(empty)', g[c] or '(empty)',
                       '' if ok else '  <-- FAIL'))
        fails += not ok
    print(sid, '(tolerance %s)' % e['tolerance'])
    for b in bits:
        print('    ' + b)
for sid in sorted(got):
    if sid not in exp and sid != '90006':
        print(sid, 'FAIL: in the table but ought not to be')
        fails += 1
if '90004' in got:
    print('90004 FAIL: 27 years, yet in the table')
    fails += 1
else:
    print('90004: 27 years, not in the table (as it should be)')

# 90006: the curve itself
z = np.load(os.path.join(fake, 'out', 'curves.npz'))
curve = z['90006_9120_TMK']
d = np.arange(365)
diff = curve - (8.0 + 9.5 * np.cos(W * (d - 200.3)))
inside = diff[100:110]
outside = np.concatenate([diff[:100], diff[110:]])
ok = (np.abs(inside).max() < 1e-3 and np.abs(outside - 1.0).max() < 1e-3)
print('90006: curve less wave on days 100..109: %.5f to %.5f (ought 0); '
      'on the other days: %.5f to %.5f (ought 1)%s'
      % (inside.min(), inside.max(), outside.min(), outside.max(),
         '' if ok else '  <-- FAIL'))
fails += not ok
print('90006 line of the table:', got.get('90006'))

# years counted, every period and temperature, from all.tsv
ah, _ = read(os.path.join(fake, 'out', 'all.tsv'))
print('years that count (id period var years qualifies):')
with open(os.path.join(fake, 'out', 'all.tsv')) as f:
    f.readline()
    for l in f:
        p = l.split('\t')
        if p[0] in ('90002', '90003', '90004'):
            print('   ', p[0], p[1], p[2], p[3], p[4])
print('FAILS:', fails)
