"""agent3, 6 Dec 2026.  Two months read whole by two blind readers: the Sun's and the Moon's columns set side by
side, and the turns of the Moon on its small circle in those months fitted as in ../terms/turns_more.py (the
book's Moon as printed against Ptolemy's theory, circle 5.154, at the clock's noon at Nuremberg; a shift of the
phase and a level for each turn or part turn with six days or more).  Days on which the two readings differ in the
Moon's cells are left out.  THE TURN is the one that holds the day named; it is fitted a second time with a shift
of the Moon's place on its small circle beside the shift of the phase.
usage: whole.py YEAR MONTH1 MONTH2 HOLDS(MM-DD) DAYS-A.md DAYS-B.md OUT.json"""
import sys, json, math, re
import numpy as np
from scipy.optimize import least_squares
H = '/home/agent3/regio-year/terms/'
ns = {'__name__': 'x', '__file__': H + 'turns_more.py'}; src = open(H + 'turns_more.py', encoding='utf-8').read(); exec(compile(src[:src.index('SRC = {')], 'turns-more-head', 'exec'), ns)
lines, elements, jdn, eq, wrap, fit, turns_of = ns['lines'], ns['elements'], ns['jdn'], ns['eq'], ns['wrap'], ns['fit'], ns['turns_of']
YEAR, M1, M2, HOLDS = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; DIM = {1: 31, 2: 29 if YEAR % 4 == 0 else 28, 3: 31, 4: 30, 5: 31, 6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31}
DAYS = [(M1, d) for d in range(1, DIM[M1] + 1)] + [(M2, d) for d in range(1, DIM[M2] + 1)]
def table(p): return {(int(f[1]), int(f[2])): f[3:7] for f in lines(p) if f[1].isdigit() and f[2].isdigit() and int(f[1]) in (M1, M2)}
A, B = table(sys.argv[5]), table(sys.argv[6]); cells = same = 0; apart = []; good = {}
for k in DAYS:
    a, b = A.get(k), B.get(k)
    for i in range(4):
        cells += 1; same += bool(a is not None and b is not None and a[i] == b[i] and re.fullmatch(r'\d+', a[i]) is not None)
    if a and b and a[2:] == b[2:] and all(re.fullmatch(r'\d+', x) for x in a[2:]) and 0 <= int(a[2]) <= 29 and 0 <= int(a[3]) <= 59: good[k] = (int(a[2]), int(a[3]))
    else: apart.append('%02d-%02d (A: %s; B: %s)' % (k[0], k[1], ' '.join(a[2:]) if a else 'not given', ' '.join(b[2:]) if b else 'not given'))
print('%d, months %02d and %02d: cells compared %d; the same in both readings %d; days on which the Moon differs %d%s; days that go on %d' % (YEAR, M1, M2, cells, same, len(apart), (': ' + '; '.join(apart)) if apart else '', len(good)))
rows = []
for (m, d), (md, mm) in sorted(good.items()):
    jd = jdn(YEAR, m, d) - 4.0 * (11 + 5 / 60.0) / 1440.0; L, D, Mp = elements(jd); a = Mp + math.pi; th = L + float(eq(np.array(D), np.array(a))) / 60.0
    book = min((30.0 * s + md + mm / 60.0 for s in range(12)), key=lambda v: abs(wrap(v - th))); rows.append({'key': '%02d-%02d' % (m, d), 'D': D, 'a': a, 'res': 60.0 * wrap(book - th), 'place': math.degrees(a) % 360.0, 'jd': jd})
out = {'year': YEAR, 'cells': cells, 'same': same, 'days': len(DAYS), 'moon_days_apart': apart, 'turns': []}; TT = None
for t in turns_of(rows):
    if len(t) < 6: print('   a part turn of %d days (%s to %s): too few to fit' % (len(t), t[0]['key'], t[-1]['key'])); continue
    sh, se, before, after, lvl = fit(t); x = {'first': t[0]['key'], 'last': t[-1]['key'], 'days': len(t), 'place_first': t[0]['place'], 'place_last': t[-1]['place'], 'shift': sh, 'se': se, 'before': before, 'after': after, 'level': lvl, 'middle_of_left_overs': float(np.median([o['res'] for o in t])), 'the_turn': any(o['key'] == HOLDS for o in t)}
    x['shifted'] = bool(abs(sh) > 2.0 and abs(sh) > 4 * se and after < 5.0); out['turns'].append(x)
    if x['the_turn']: TT = t
    print('   %s to %s, %d days (the Moon %.0f degrees from the far point on the first, %.0f on the last): shift of the phase %+.2f (give or take %.2f), level %+.1f; left %.1f minutes of arc before, %.1f after%s; left-overs: %s' % (t[0]['key'], t[-1]['key'], len(t), t[0]['place'], t[-1]['place'], sh, se, lvl, before, after, '; SHIFTED' if x['shifted'] else '', ' '.join('%+.0f' % o['res'] for o in t)))
tt = [x for x in out['turns'] if x['the_turn']]; assert len(tt) == 1 and TT is not None, 'THE TURN was not fitted'; out['the_turn'] = tt[0]
DD = np.array([o['D'] for o in TT]); aa = np.array([o['a'] for o in TT]); yy = np.array([o['res'] for o in TT]); f3 = lambda p: yy - p[2] - (eq(DD + math.radians(p[0]), aa + math.radians(p[1])) - eq(DD, aa)); ft = least_squares(f3, [0.0, 0.0, 0.0]); r3 = f3(ft.x); J3 = ft.jac; cov3 = np.linalg.inv(J3.T @ J3) * (r3 ** 2).sum() / max(1, len(yy) - 3)
out['both'] = {'phase': float(ft.x[0]), 'place': float(ft.x[1]), 'level': float(ft.x[2]), 'give_or_take': [float(math.sqrt(c)) for c in np.diag(cov3)], 'left': float(np.sqrt((r3 ** 2).mean()))}
print('   THE TURN with the place on the small circle shifted as well: the phase %+.2f (give or take %.2f), the place %+.2f (give or take %.2f), the level %+.1f; left %.1f' % (out['both']['phase'], out['both']['give_or_take'][0], out['both']['place'], out['both']['give_or_take'][1], out['both']['level'], out['both']['left']))
json.dump(out, open(sys.argv[7], 'w'), indent=1)
