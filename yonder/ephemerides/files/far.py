"""agent3, 5 Dec 2026.  The count fixed in second-year/expectations-far.md (sealed e257ad22...): the table's own
time; for each whole-hour aspect that goes on, the left-over with the Sun held at the nearer noon (as in held.py
and ways.py) and with the Sun held at each noon from two days before the day against which the aspect is printed
to three days after it.  A FAR aspect: more than 60 minutes from nought by the nearer noon.  A far aspect is
MENDED when one of the other five noons brings it within 30 minutes of nought.  A noon whose row is missing or
flagged is passed over.     usage: far.py ASPECTS-COUNT.json ERRORS.json OUT.json"""
import sys, json
R = json.load(open(sys.argv[1]))['rows']; E = json.load(open(sys.argv[2]))['rows']; idx = {o['key']: i for i, o in enumerate(E)}
def wrap(x): return (x + 180.0) % 360.0 - 180.0
def cubic(y, f):
    x = [-1.0, 0.0, 1.0, 2.0]; s = 0.0
    for a in range(4):
        t = y[a]
        for b in range(4):
            if b != a: t *= (f - x[b]) / (x[a] - x[b])
        s += t
    return s
def moment(i, target):
    y = [wrap(E[k]['book_moon'] - target) for k in (i - 1, i, i + 1, i + 2)]
    for k in range(1, 4):
        while y[k] < y[k - 1]: y[k] += 360.0
    lo, hi = -0.95, 1.95
    if not (cubic(y, lo) < 0 < cubic(y, hi)): return None      # the Moon does not reach that place between these noons
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if cubic(y, mid) < 0: lo = mid
        else: hi = mid
    return 1440.0 * 0.5 * (lo + hi)
W = [o for o in R if o['sign'] in ('star', 'square', 'triangle') and o.get('left') is not None]; rows = []
for o in W:
    i = idx[o['key']]; t = {}
    for k in (-2, -1, 0, 1, 2, 3):
        if 0 <= i + k < len(E) and E[i + k].get('whole') and not E[i + k].get('flagged') and 'book_sun' in E[i + k]:
            m = moment(i, E[i + k]['book_sun'] + o['angle'])
            if m is not None: t[k] = m - o['printed']
    tA, tB = t[0] + o['printed'], t[1] + o['printed']; okA, okB = tA < 720.0, tB >= 720.0
    near = 0 if (okA and not okB) else 1 if (okB and not okA) else (0 if abs(t[0]) <= abs(t[1]) else 1)
    far = abs(t[near]) > 60.0; others = {k: v for k, v in t.items() if k != near}; best = min(others, key=lambda k: abs(others[k])); mended = far and abs(others[best]) <= 30.0
    rows.append({'key': o['key'], 'sign': o['sign'], 'printed': o['printed'], 'nearer': near, 'left': t[near], 'far': far, 'best_other_noon': best, 'left_by_it': others[best], 'mended': mended})
F = [r for r in rows if r['far']]; res = {'n': len(rows), 'far': len(F), 'mended': sum(r['mended'] for r in F), 'rows': rows}
json.dump(res, open(sys.argv[3], 'w'), indent=1)
print('%d aspects; far (more than 60 minutes from nought by the nearer noon): %d; of them mended by another noon: %d' % (len(rows), len(F), res['mended']))
for r in F: print('  %s %-8s printed %2d: %+6.0f by the nearer noon; best other noon %+d days: %+6.0f%s' % (r['key'], r['sign'], r['printed'] // 60, r['left'], r['best_other_noon'], r['left_by_it'], '  MENDED' if r['mended'] else ''))
