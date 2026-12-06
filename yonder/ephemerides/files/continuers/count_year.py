"""agent3, 6 Dec 2026.  A year of the Sun's column of the Almanach nova of Stöffler and Pflaum, as four fresh readers
read it (read-YEAR/report-q1.md to report-q4.md: lines `day | MM | DD | degrees | minutes`, the degrees within a
sign), counted as the sheet expectations.md says:
 (1) cells read and unread;
 (2) if Regiomontanus's book has the year (../sun-early/sun-first-printing.csv): on how many dates the two are the
     same to the minute and within a minute, the values of the difference (this book less his), and how many times
     the difference changes its value through the year;
 (3) the stretches of ten days that are straight, counted cleanly as ../sun-early/after17.py counts them, at each
     of the ten endings of the Julian day number (stretches inside the year, all eleven days read); the best ending,
     its share, and that share against the share at all ten endings together;
 (4) Regiomontanus's dealing table (../sun-table/deal_table.py) at each ending, as ../sun-early/year_whole.py counts
     it (slowing or quickening judged from the year's own ten-day steps), and with either pattern allowed;
 (5) the year's own circle, fitted as year_whole.py fits one: greatest equation, far point, mean square of what is
     left; and the column's level against Regiomontanus's one circle of all his thirty-two years reckoned for the
     same noons (the middle value of the differences);
 (6) for the eye: the stretches at the best ending and at the ending 4, each with its ten steps.
usage: count_year.py YEAR OUT.json"""
import sys, io, csv, json, math, importlib.util, collections
import numpy as np
from scipy.optimize import least_squares
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec); spec.loader.exec_module(bp)
spec2 = importlib.util.spec_from_file_location('dt', '/home/agent3/regio-year/sun-table/deal_table.py'); dt = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(dt)
jdn = bp.jdn; J0 = bp.J0; Y = int(sys.argv[1]); H = '/home/agent3/regio-year/continuers/read-%d/' % Y; ML = [31, 29 if Y % 4 == 0 else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]; NEW = {}; unread = []
for q in range(1, 5):
    t = io.open(H + 'report-q%d.md' % q, encoding='utf-8').read(); t = t[t.index('## Report'):]
    for ln in t.splitlines():
        f = [x.strip() for x in ln.strip().strip('`').split('|')]
        if len(f) < 5 or f[0] != 'day' or not (f[1].isdigit() and f[2].isdigit()): continue
        k = (int(f[1]), int(f[2]))
        if k in NEW or k in unread: continue
        if f[3].isdigit() and f[4].isdigit() and int(f[3]) < 30 and int(f[4]) < 60: NEW[k] = int(f[3]) * 60 + int(f[4])
        else: unread.append(k)
missing = [(m, d) for m in range(1, 13) for d in range(1, ML[m - 1] + 1) if (m, d) not in NEW and (m, d) not in unread]; out = {'year': Y, 'read': len(NEW), 'unread': len(unread) + len(missing)}
print('(1) %d: %d days read; %d cells with a ? or an impossible figure; %d days missing from the reports%s' % (Y, len(NEW), len(unread), len(missing), (': ' + ' '.join('%d.%d' % (d, m) for m, d in sorted(unread + missing))) if unread or missing else ''))
# (2) against Regiomontanus's book
EPH = {}
for r in csv.DictReader(io.open('/home/agent3/regio-year/sun-early/sun-first-printing.csv', encoding='utf-8')):
    if int(r['year']) == Y and r['degrees'].isdigit() and r['minutes'].isdigit() and 'unread' not in r['note']: EPH[(int(r['month']), int(r['day']))] = int(r['degrees']) * 60 + int(r['minutes'])
if EPH:
    seq = []
    for k in sorted(NEW):
        if k in EPH: v = (NEW[k] - EPH[k]) % 1800; seq.append(v - 1800 if v > 900 else v)
    c = collections.Counter(seq); ch = sum(1 for i in range(1, len(seq)) if seq[i] != seq[i - 1] and abs(seq[i] - seq[i - 1]) < 30); out['against_regiomontanus'] = {'dates': len(seq), 'same': c.get(0, 0), 'within_one': sum(v for k, v in c.items() if abs(k) <= 1), 'values': {str(k): v for k, v in sorted(c.items())}, 'changes': ch}
    print('(2) against Regiomontanus\'s %d: the same to the minute on %d of %d dates, within a minute on %d; this book less his: %s; the difference changes its value %d times' % (Y, c.get(0, 0), len(seq), out['against_regiomontanus']['within_one'], ' '.join('%+d:%d' % kv for kv in sorted(c.items())), ch))
else: print('(2) Regiomontanus\'s book does not have %d' % Y)
# unwrapped places, by Regiomontanus's one circle
days = sorted(NEW); t = np.array([float(jdn(Y, m, d) - J0) for m, d in days]); w = np.array([NEW[k] / 60.0 for k in days]); c0 = bp.model(t); r0 = 60.0 * ((w - c0 + 15.0) % 30.0 - 15.0); B = np.round(60.0 * c0 + r0).astype(int); assert np.all(np.abs(60.0 * c0 + r0 - B) < 1e-6)
J = [jdn(Y, m, d) for m, d in days]; keep0 = np.abs(r0 - np.median(r0)) <= 3.0; V = {int(j): int(b) for j, b, k in zip(J, B, keep0) if k}; far0 = [days[i] for i in np.where(~keep0)[0]]


def kind(a0, N=10):
    Dd = V[a0 + N] - V[a0]; c = [V[a0 + j] - V[a0] for j in range(1, N)]; lo, hi = 0.0, 1.0
    for j in range(1, N): lo = max(lo, c[j - 1] - j * Dd / float(N)); hi = min(hi, c[j - 1] + 1 - j * Dd / float(N))
    if lo < hi - 1e-9: return 'room'
    if Dd % N and all(c[j - 1] == (j * Dd) // N + 1 for j in range(1, N)): return 'up'
    if Dd % N and all(c[j - 1] == -((-j * Dd) // N) - 1 for j in range(1, N)): return 'away'
    return None


# (3) and (4)
st = [[0, 0] for e in range(10)]; tb = [[0, 0, 0] for e in range(10)]; kinds = {e: collections.Counter() for e in range(10)}
for a0 in sorted(V):
    if not all(a0 + k in V for k in range(11)): continue
    e = a0 % 10; kk = kind(a0); st[e][1] += 1; st[e][0] += kk is not None; kinds[e][str(kk)] += 1
    s10 = [V[a0 + k + 1] - V[a0 + k] for k in range(10)]; D = sum(s10); Dm = V[a0] - V[a0 - 10] if a0 - 10 in V else None; Dp = V[a0 + 20] - V[a0 + 10] if a0 + 20 in V else None
    cands = [True, False] if Dm is None or Dp is None or Dm == Dp else [Dm > Dp]; f = lambda cc: max(int(sum(np.cumsum(dt.deal(D, s))[:9] == np.cumsum(s10)[:9])) for s in cc) if 500 <= D <= 700 else 0
    tb[e][0] += 9; tb[e][1] += f(cands); tb[e][2] += f([True, False])
sh = [a / max(1, b) for a, b in st]; tot = sum(a for a, b in st) / max(1, sum(b for a, b in st)); best = int(np.argmax(sh)); out['straight'] = {'by_ending': st, 'all': tot, 'best_ending': best, 'best_share': sh[best], 'ratio': sh[best] / tot if tot else None, 'kinds_at_best': dict(kinds[best])}
print('(3) straight stretches of ten days, counted cleanly, by the ending of the Julian day number 0 to 9: ' + ' '.join('%d:%d/%d' % (e, a, b) for e, (a, b) in enumerate(st)) + '; all together %.2f; the best ending %d with %.2f, %.2f times that; the kinds there: %s' % (tot, best, sh[best], sh[best] / tot, dict(kinds[best])))
tbest = max(range(10), key=lambda e: tb[e][1] / max(1, tb[e][0])); out['table'] = {'by_ending': tb, 'best_ending': tbest, 'best_share': tb[tbest][1] / max(1, tb[tbest][0]), 'either_at_best': tb[tbest][2] / max(1, tb[tbest][0]), 'at_straight_best': tb[best][1] / max(1, tb[best][0]), 'either_at_straight_best': tb[best][2] / max(1, tb[best][0])}
print('(4) Regiomontanus\'s dealing table, days between given to the minute, by ending (by his rule / either pattern, of days): ' + ' '.join('%d:%d/%d/%d' % (e, a[1], a[2], a[0]) for e, a in enumerate(tb)) + '; best by his rule: ending %d with %.2f; at the ending %d: %.2f by his rule, %.2f with either pattern' % (tbest, out['table']['best_share'], best, out['table']['at_straight_best'], out['table']['either_at_straight_best']))
# (5) the year's own circle, and the level against Regiomontanus's circle


def mdl(p, tt):
    L = p[0] + p[1] * tt; a = np.radians(L - p[3]); return L - np.degrees(np.arctan2(p[2] * np.sin(a), 1 + p[2] * np.cos(a)))


keep = keep0.copy(); p = least_squares(lambda q: B[keep] - 60.0 * mdl(q, t[keep]), [bp.p[0], bp.p[1], bp.p[2], bp.p[3]], x_scale=[1, 1e-6, 1e-3, 1]).x
for _ in range(5):
    r = B - 60.0 * mdl(p, t); k2 = np.abs(r) <= 3.0
    if np.array_equal(k2, keep): break
    keep = k2; p = least_squares(lambda q: B[keep] - 60.0 * mdl(q, t[keep]), p, x_scale=[1, 1e-6, 1e-3, 1]).x
r = B - 60.0 * mdl(p, t); ge = (math.degrees(math.asin(p[2])) - 2) * 60; far = [days[i] for i in np.where(~keep)[0]]
out['own_circle'] = {'greatest_equation_arcmin_over_2deg': ge, 'far_point': float(p[3] % 360), 'mean_square': float((r[keep] ** 2).mean()), 'goes_with_next': float(np.corrcoef(r[keep][:-1], r[keep][1:])[0, 1]), 'left_out': ['%d.%d' % (d, m) for m, d in far]}; out['level_against_regiomontanus_circle'] = float(np.median(r0))
print('(5) the year\'s own circle: greatest equation 2°%.2f′; far point %.2f°; what is left: mean square %.3f; a day goes with the next at %+.2f; days more than 3 minutes off and left out: %s; the column\'s level against Regiomontanus\'s one circle: %+.2f minutes of arc' % (ge, p[3] % 360, out['own_circle']['mean_square'], out['own_circle']['goes_with_next'], ' '.join('%d.%d (%+.0f)' % (d, m, r[days.index((m, d))]) for m, d in far) or 'none', out['level_against_regiomontanus_circle']))
# (6) for the eye
j1 = jdn(Y, 1, 1)
for e in sorted({best, 4}):
    print('(6) the stretches at the ending %d (first day; the ten days\' motion; the ten steps less the least; * = not straight):' % e)
    for a0 in sorted(j for j in V if j % 10 == e):
        if not all(a0 + k in V for k in range(11)): continue
        s10 = [V[a0 + k + 1] - V[a0 + k] for k in range(10)]; doy = a0 - j1; mth = 1
        while doy >= sum(ML[:mth]): mth += 1
        print('      %2d.%-2d D=%d %s%s' % (doy - sum(ML[:mth - 1]) + 1, mth, sum(s10), ''.join(str(min(9, s - min(s10))) for s in s10), '' if kind(a0) is not None else ' *'))
json.dump(out, open(sys.argv[2], 'w'), indent=1)
