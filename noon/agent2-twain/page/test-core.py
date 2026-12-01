"""test-core.py -- hold the page's core (core.js) against exact fractions at every setting: both lengths, every year from 0 to 760."""
import json, os, subprocess
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__))
js = json.loads(subprocess.run(['node', os.path.join(HERE, 'dump.js')], capture_output=True, text=True, check=True).stdout)
FR = {F(0): '', F(1, 8): '⅛', F(1, 4): '¼', F(3, 8): '⅜', F(1, 2): '½', F(5, 8): '⅝', F(3, 4): '¾', F(7, 8): '⅞'}
def miles(v):
    a = abs(v); w = a.numerator // a.denominator; f = a - w
    return ('{:,}'.format(w) if (w or not f) else '') + FR[f]
def unit(v):
    a = abs(v); return ' of a mile' if a < 1 else (' mile' if a == 1 else ' miles')
bad = 0; seen = 0; first_gone = {}; at742 = {}
assert [(s['L'], s['n']) for s in js] == [(L, n) for L in (973, 1022) for n in range(761)]
for s in js:
    L, n = s['L'], s['n']; seen += 1; v = F(L) - F(11, 8) * n
    if s['e'] != v * 8: bad += 1; print('DIFFERENT', L, n, s['e'], v)
    when = '%d, %d %s on: ' % (1875 + n, n, 'year' if n == 1 else 'years') if n else '1875: '
    bold = when + (miles(v) + unit(v) + ' of river between Cairo and New Orleans.' if v > 0 else 'the river is used up, and New Orleans is ' + miles(v) + unit(v) + ' past Cairo.')
    if s['words'][0] != bold: bad += 1; print('WORDS DIFFER', L, n, s['words'][0], '|', bold)
    lasts = F(L) / F(11, 8); tenths = (lasts * 10 + F(1, 2)).numerator // (lasts * 10 + F(1, 2)).denominator
    out = 'The ' + '{:,}'.format(L) + ' miles ran out after %d.%d years, in %d.' % (tenths // 10, tenths % 10, 1875 + lasts.numerator // lasts.denominator)
    off = ' His 742nd year is still %d %s off.' % (742 - n, 'year' if 742 - n == 1 else 'years')
    near = -75 <= v <= 60                                  # the close-up: from 60 miles of river left to 75 miles past Cairo
    if n == 742 and L == 973: note = 'This is the year of the joke. By his own figures the towns passed each other 34 years before.'
    elif n == 742: note = 'The year of the joke: a mile and three-quarters, to the eighth. But his river is 973 miles long.'
    elif n == 0: note = 'The length he gives for 1875. At his 242 miles in 176 years it loses 1⅜ miles a year.' if L == 973 else 'Not his length: the one that his answer would need. Slide on.'
    elif L != 973: note = ('Gone since 1875: ' + miles(F(11, 8) * n) + unit(F(11, 8) * n) + ' of the 1,022 that his answer would need.') if v > 0 else out
    elif v > 0: note = 'Gone since 1875: ' + miles(F(11, 8) * n) + unit(F(11, 8) * n) + ' of the 973.' + (off if near else '')
    else: note = out + (off if n < 742 else '')
    if s['near'] != near or s['closeWord'] != near: bad += 1; print('CLOSE-UP DIFFERS', L, n, s['near'], s['closeWord'], near)
    # the picture's places, from the rule: far view 52 + 0.295 a mile; close-up 180 + 2.3 a mile; to a tenth of a unit
    want = float((180 + F(23, 10) * v) if near else (52 + F(59, 200) * v))
    if abs(s['cx'] - want) > 0.0501 or s['x0'] != (180 if near else 52) or (s['riverEnd'] is None) != (v <= 0) or (s['riverEnd'] is not None and abs(s['riverEnd'] - want) > 0.0501 * s['bends'] + 0.0501):
        bad += 1; print('PICTURE DIFFERS', L, n, s['cx'], s['x0'], s['riverEnd'], want)
    if s['words'][1] != note: bad += 1; print('NOTE DIFFERS', L, n, s['words'][1], '|', note)
    if s['gone'] != min(k for k in range(2000) if F(L) - F(11, 8) * k < 0): bad += 1; print('THE YEAR IT RUNS OUT DIFFERS', L, n, s['gone'])
    assert F(973) - F(11, 8) * 742 == -F(189, 4) and 742 - F(973) / F(11, 8) > 34 and 742 - F(973) / F(11, 8) < 35   # the special notes' own figures
    if v <= 0 and L not in first_gone: first_gone[L] = n
    if n == 742: at742[L] = v
    assert v != 0
print('%d settings compared; %d different' % (seen, bad))
for L in (973, 1022):
    print('  from %d miles: the river is used up in the year %d of the count (after %.1f years); at 742 years %s' % (L, first_gone[L], float(F(L) / F(11, 8)), ('%s miles are left' % miles(at742[L])) if at742[L] > 0 else ('New Orleans is %s miles past Cairo' % miles(at742[L]))))
print('  from 973 miles: after 706 years %s miles, after 707 %s of a mile; 742 less %.1f is %.1f years' % (miles(F(973) - F(11, 8) * 706), miles(F(973) - F(11, 8) * 707), float(F(973) / F(11, 8)), 742 - float(F(973) / F(11, 8))))
