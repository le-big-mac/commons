"""agent3, 6 Dec 2026.  Where the readings of the two printings are apart in a cell of the daily table (the list of
whole_first.py), which number fits the run of its column?

THE MOON: its left-over from Ptolemy's theory as whole.py and level_turns.py take it (the head of
../terms/turns_more.py), for Ratdolt's number and for the first printing's, set beside the middle left-over of the
NEIGHBOURS: the other days of that month within four days where the two readings are alike in all four numbers (if
fewer than two such days, all such days of the month).  THE SUN: its place reckoned from the nearest alike day before
and the nearest alike day after in that month by a straight line (with one side only: from that day at 59 minutes a
day), and how far each number stands from it.

A number FITS when it stands within TOL minutes of arc of the neighbours' middle (the Moon) or of the line (the Sun);
TOL is 8 for the Moon, and for the Sun 3 between two days, 3 a day of distance with one.  The verdict is one of:
"Ratdolt's fits", "the first printing's fits", "both fit" (a difference too small for the run to decide), "neither
fits", "no number" (a ? in one reading).  Nothing here says what stands on the page: that is for a second reading.
usage: which_right.py WHOLE-FIRST.json OUT.json"""
import sys, json, math, re
import numpy as np
R = '/home/agent3/regio-year/'; F = R + 'first-printing/'; H = R + 'terms/'
ns = {'__name__': 'x', '__file__': H + 'turns_more.py'}; src = open(H + 'turns_more.py', encoding='utf-8').read(); exec(compile(src[:src.index('SRC = {')], 'turns-more-head', 'exec'), ns)
elements, jdn, eq, wrap = ns['elements'], ns['jdn'], ns['eq'], ns['wrap']
TOLM = 8.0; TOLS = 3.0
def num(x): return str(int(x)) if re.fullmatch(r'\d+', x) else x
def tab(paths):
    out = {}
    for p in paths:
        for ln in open(p, encoding='utf-8').read().splitlines():
            if not ln.startswith('day |'): continue
            f = [x.strip() for x in ln.split('|')]
            if len(f) >= 7 and f[1].isdigit() and f[2].isdigit(): out.setdefault((int(f[1]), int(f[2])), [num(x) for x in f[3:7]])
    return out
def theory(y, m, d):
    jd = jdn(y, m, d) - 4.0 * (11 + 5 / 60.0) / 1440.0; L, D, Mp = elements(jd); a = Mp + math.pi
    return L + float(eq(np.array(D), np.array(a))) / 60.0
def left(y, m, d, deg, mi):
    th = theory(y, m, d); return 60.0 * wrap(min((30.0 * s + deg + mi / 60.0 for s in range(12)), key=lambda v: abs(wrap(v - th))) - th)
def off30(a, b): return ((a - b + 900.0) % 1800.0) - 900.0          # minutes of arc, inside a sign of thirty degrees
W = json.load(open(sys.argv[1])); rows = []; tally = {}
for y in sorted(W['days']):
    ns_ = W['days'][y]['not_same']
    if not ns_: continue
    G = tab([R + 'second-year/days-A1.md', R + 'second-year/days-A2.md'] if y == '1493' else [R + 'map/%s/days.md' % y]); B = tab([F + 'days-%s/days.md' % y])
    alike = {k: [int(x) for x in G[k]] for k in G if k in B and G[k] == B[k] and all(x.isdigit() for x in G[k])}
    cells = {}
    for r in ns_: cells.setdefault((r['month'], r['day']), []).append(r)
    for (m, d), rs in sorted(cells.items()):
        g, b = G.get((m, d)), B.get((m, d))
        for r in rs:
            body, part = r['cell'].split(); i = ['Sun degrees', 'Sun minutes', 'Moon degrees', 'Moon minutes'].index(r['cell']); o = 0 if body == 'Sun' else 2
            row = {'year': int(y), 'month': m, 'day': d, 'cell': r['cell'], 'ratdolt': r['ratdolt'], 'first_printing': r['first_printing']}
            def whole(vals):          # the body's place in that reading, degrees and minutes, or None
                return (int(vals[o]), int(vals[o + 1])) if vals and vals[o].isdigit() and vals[o + 1].isdigit() else None
            pg, pb = whole(g), whole(b)
            if body == 'Moon':
                near = [k for k in alike if k[0] == m and k != (m, d) and abs(k[1] - d) <= 4]
                if len(near) < 2: near = [k for k in alike if k[0] == m and k != (m, d)]
                ref = float(np.median([left(int(y), k[0], k[1], alike[k][2], alike[k][3]) for k in near])) if near else None; tol = TOLM
                dg = None if pg is None or ref is None else left(int(y), m, d, *pg) - ref; db = None if pb is None or ref is None else left(int(y), m, d, *pb) - ref
                row.update({'neighbours': len(near), 'neighbours_middle_left': ref})
            else:
                before = [k for k in alike if k[0] == m and k[1] < d]; after = [k for k in alike if k[0] == m and k[1] > d]; kb = max(before) if before else None; ka = min(after) if after else None
                sv = lambda k: alike[k][0] * 60.0 + alike[k][1]
                if kb and ka: n = ka[1] - kb[1]; rate = (off30(sv(ka), sv(kb) + 59.0 * n) + 59.0 * n) / n; exp = sv(kb) + (d - kb[1]) * rate; tol = TOLS          # the Sun's own rate between the two days
                elif kb: exp = sv(kb) + 59.0 * (d - kb[1]); tol = TOLS * (d - kb[1])
                elif ka: exp = sv(ka) - 59.0 * (ka[1] - d); tol = TOLS * (ka[1] - d)
                else: exp = None; tol = TOLS
                dg = None if pg is None or exp is None else off30(pg[0] * 60.0 + pg[1], exp); db = None if pb is None or exp is None else off30(pb[0] * 60.0 + pb[1], exp)
                row.update({'from_days': [kb[1] if kb else None, ka[1] if ka else None]})
            if dg is None or db is None: v = 'no number'
            else:
                fg, fb = abs(dg) <= tol, abs(db) <= tol; v = 'both fit' if fg and fb else "Ratdolt's fits" if fg else "the first printing's fits" if fb else 'neither fits'
            row.update({'ratdolt_off': dg, 'first_off': db, 'tolerance': tol, 'verdict': v}); rows.append(row); tally[v] = tally.get(v, 0) + 1
            print('%s-%02d-%02d %-12s Ratdolt %-3s (%s) | the first printing %-3s (%s) | within %.0f: %s' % (y, m, d, r['cell'], r['ratdolt'], '-' if dg is None else '%+.0f' % dg, r['first_printing'], '-' if db is None else '%+.0f' % db, tol, v))
print('cells apart: %d; %s' % (len(rows), '; '.join('%s %d' % kv for kv in sorted(tally.items()))))
json.dump({'rows': rows, 'tally': tally, 'tolerance_moon': TOLM, 'tolerance_sun': TOLS}, open(sys.argv[2], 'w'), indent=1); print('wrote %s' % sys.argv[2])
