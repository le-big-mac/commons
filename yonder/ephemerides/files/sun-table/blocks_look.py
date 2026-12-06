"""agent3, 6 Dec 2026.  A LOOK, on no sheet, at the two years read whole: the ten daily steps between each tenth day
and the next (Julian day number ending in 4), written as the step less the block's lowest whole step: 0 = the lower
step, 1 = a minute more.  D is the sum of the ten.  Beside it the same block of the year's circle rounded to the
minute ("circle").  If the steps were dealt out by hand, blocks with the same number of ones should show the same
few patterns.     usage: blocks_look.py"""
import json, importlib.util, collections
import numpy as np
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec); spec.loader.exec_module(bp)
jdn = bp.jdn; R = bp.R; pats = collections.defaultdict(list); cpats = collections.defaultdict(list)
for y, ef in ((1498, 'errors.json'), (1493, 'second-year/errors.json')):
    E = json.load(open(R + ef)); fit = json.load(open(R + 'sun-circle/fit-%d.json' % y))['equal days']; j0 = jdn(y, 1, 1); e = fit['e']; B = {}; C = {}; lab = {}
    for x in E['rows']:
        j = jdn(y, x['month'], x['day']); t = j - j0; L = fit['L0'] + fit['n'] * t; a = np.radians(L - fit['far_point']); c = 60.0 * (L - np.degrees(np.arctan2(e * np.sin(a), 1 + e * np.cos(a)))); C[j] = int(round(c)); lab[j] = '%d.%d' % (x['day'], x['month'])
        if x.get('book_sun') is None or not x['whole'] or x['flagged']: continue
        b = 60.0 * x['book_sun']; B[j] = int(round(c + ((b - c + 10800.0) % 21600.0 - 10800.0)))
    print(y)
    for a0 in sorted(j for j in B if j % 10 == 4):
        if not all(a0 + k in B for k in range(11)): continue
        st = [B[a0 + k + 1] - B[a0 + k] for k in range(10)]; D = sum(st); lo = min(st); p = ''.join(str(s - lo) for s in st); cs = [C[a0 + k + 1] - C[a0 + k] for k in range(10)]; cp = ''.join(str(s - min(cs)) for s in cs)
        print('  from %-6s D=%d  lowest step %d  book %s  circle %s (D=%d)%s' % (lab[a0], D, lo, p, cp, sum(cs), '' if p == cp else '   *'))
        pats[(p.count('1'), max(st) - lo)].append(p); cpats[(cp.count('1'), max(cs) - min(cs))].append(cp)
print('patterns by the number of ones (book): ')
for k in sorted(pats): print('  %d ones (range %d): ' % k + '  '.join('%s x%d' % (p, n) for p, n in collections.Counter(pats[k]).most_common()))
print('patterns by the number of ones (rounded circle): ')
for k in sorted(cpats): print('  %d ones (range %d): ' % k + '  '.join('%s x%d' % (p, n) for p, n in collections.Counter(cpats[k]).most_common()))
