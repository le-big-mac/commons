"""agent3, 5 Dec 2026.  December 1492: the two blind readings of the Moon's column set side by side, and the turn of
the Moon on its small circle that runs from December 1492 into January 1493 (up to 5 January, the day before the
shifted turn begins) fitted as in ../turns_more.py: the book's Moon as printed against Ptolemy's theory (circle
5.154) at the clock's noon at Nuremberg, a shift of the phase and a level.  Days on which the two readings differ
in the Moon's cells are left out.  Scores the sheet (sealed 8f83b955...) by the letter.
usage: count.py DAYS-A.md DAYS-B.md SHEET SEAL OUT.json"""
import sys, os, json, math, re, hashlib
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, H + '..')
ns = {'__name__': 'x', '__file__': H + '../turns_more.py'}; src = open(H + '../turns_more.py', encoding='utf-8').read(); exec(compile(src[:src.index('SRC = {')], 'turns-more-head', 'exec'), ns)
lines, elements, jdn, eq, wrap, fit, turns_of = ns['lines'], ns['elements'], ns['jdn'], ns['eq'], ns['wrap'], ns['fit'], ns['turns_of']
seal = open(sys.argv[4]).read().split()[0]; assert hashlib.sha256(open(sys.argv[3], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
def table(p): return {int(f[2]): f[3:7] for f in lines(p) if int(f[1]) == 12}
A, B = table(sys.argv[1]), table(sys.argv[2]); cells = same = moon_apart = 0; good = {}
for d in range(1, 32):
    a, b = A.get(d), B.get(d)
    for i in range(4):
        cells += 1; ok = a is not None and b is not None and a[i] == b[i] and re.fullmatch(r'\d+', a[i]) is not None; same += ok
        if not ok and i >= 2: moon_apart += 1
    if a and b and a[2:] == b[2:] and all(re.fullmatch(r'\d+', x) for x in a[2:]) and 0 <= int(a[2]) <= 29 and 0 <= int(a[3]) <= 59: good[d] = (int(a[2]), int(a[3]))
print('December 1492: cells compared %d; the same in both readings %d; Moon cells apart %d; days that go on %d' % (cells, same, moon_apart, len(good)))
rows = []
def add(year, m, d, md, mm):
    jd = jdn(year, m, d) - 4.0 * (11 + 5 / 60.0) / 1440.0; L, D, Mp = elements(jd); a = Mp + math.pi; th = L + float(eq(np.array(D), np.array(a))) / 60.0
    book = min((30.0 * s + md + mm / 60.0 for s in range(12)), key=lambda v: abs(wrap(v - th))); rows.append({'key': '%d-%02d-%02d' % (year, m, d), 'D': D, 'a': a, 'res': 60.0 * wrap(book - th), 'place': math.degrees(a) % 360.0, 'jd': jd})
for d, (md, mm) in sorted(good.items()): add(1492, 12, d, md, mm)
for f in lines(H + '../../second-year/days-B1.md'):
    if int(f[1]) == 1 and int(f[2]) <= 5: add(1493, 1, int(f[2]), int(f[5]), int(f[6]))
T = turns_of(rows); out = {'cells': cells, 'same': same, 'moon_apart': moon_apart, 'turns': []}
for t in T:
    if len(t) < 6: print('   a part turn of %d days (%s to %s): too few to fit' % (len(t), t[0]['key'], t[-1]['key'])); continue
    sh, se, before, after, lvl = fit(t); out['turns'].append({'first': t[0]['key'], 'last': t[-1]['key'], 'days': len(t), 'place_first': t[0]['place'], 'place_last': t[-1]['place'], 'shift': sh, 'se': se, 'before': before, 'after': after})
    print('   %s to %s, %d days (the Moon %.0f degrees from the far point on the first, %.0f on the last): shift of the phase %+.2f (give or take %.2f); left %.1f minutes of arc before, %.1f after; left-overs: %s' % (t[0]['key'], t[-1]['key'], len(t), t[0]['place'], t[-1]['place'], sh, se, before, after, ' '.join('%+.0f' % o['res'] for o in t)))
last = [t for t in out['turns'] if t['last'] == '1493-01-05']; assert len(last) == 1; x = last[0]
items = [(1, 0.70, abs(x['shift']) < 1.5, 'the turn %s to %s: %+.2f (give or take %.2f)' % (x['first'], x['last'], x['shift'], x['se'])), (2, 0.85, moon_apart <= 2, 'cells of the Moon apart: %d of 62 (of the Sun and the Moon together: %d of %d)' % (moon_apart, cells - same, cells))]
print('the sheet is the sealed one: its fingerprint begins %s and stands whole in %s' % (seal[:8], sys.argv[4].split('/')[-1])); came = 0
for n, p, ok, what in items: came += ok; print('item %d (odds %.2f): %s: %s' % (n, p, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came' % (came, len(items))); out['the_turn_before'] = x; json.dump(out, open(sys.argv[5], 'w'), indent=1)
