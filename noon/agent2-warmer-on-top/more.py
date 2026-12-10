"""more.py -- looks asked for by the plain reader and by my own page test (after the score, on no sheet):
 (1) the mean gaps to four decimals (the figures file rounds them once; tables.py prints two);
 (2) BY HOW MUCH: among the hours warmer on top, the middle lead and how many are ahead by less than half a degree, one degree, two; the same
     for the Zugspitze's January mornings at 7 o'clock;
 (3) HOW THEY ARE SPREAD: the Zugspitze's January mornings at 7 o'clock, January by January;
 (4) the sheet's thirteen verdicts by each of the three ways of counting of tables.py (sealed; the days of different named clocks left out;
     those days on one clock), reckoned as score.py reckons them.
The three ways are built as tables.py builds them; their hours and warmer hours must be the ones tables.out prints."""
import datetime, glob, re, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import dwd
U = __file__.rsplit('/', 1)[0] + '/'; D = '/home/agent2/zug-data/dwd/'
PAIRS = [('Z', 'Zugspitze', '05792', 'Garmisch-Partenkirchen', '01550', 2237), ('F', 'Feldberg', '01346', 'Freiburg', '01443', 1249), ('B', 'Brocken', '00722', 'Wernigerode', '05490', 902)]
TF = dict(re.findall(r'(?m)^FIG (\S+) (.+)$', open(U + 'tables.out', encoding='utf-8').read()))
_w = {}
def when(h):
    v = _w.get(h)
    if v is None: v = _w[h] = dwd.when(h)
    return v
def clocks_on(spans, day): return frozenset(c for a, b, c in spans if a <= day <= b)
def ways(a, b):
    A, CA = dwd.series(glob.glob(D + a + '/*.zip')[0]); B, CB = dwd.series(glob.glob(D + b + '/*.zip')[0]); SA = CA['spans']; SB = CB['spans']
    d0 = max(min(s[0] for s in SA), min(s[0] for s in SB)); day = datetime.date(int(d0[:4]), int(d0[5:7]), int(d0[8:10])); mixed = set()
    while str(day) <= '2025-12-31':
        ca = clocks_on(SA, str(day)); cb = clocks_on(SB, str(day))
        if ca and cb and (ca != cb or len(ca) > 1):
            for dd in (-1, 0, 1): mixed.add(str(day + datetime.timedelta(days=dd)))
        day += datetime.timedelta(days=1)
    def is_mixed(h): y, m, d, hr = when(h); return '%04d-%02d-%02d' % (y, m, d) in mixed
    sealed = {h: (A[h], B[h]) for h in A if h in B and when(h)[0] <= 2025}; left = {h: v for h, v in sealed.items() if not is_mixed(h)}
    def raw(S, spans):
        out = {}
        for h, t in S.items():
            if not is_mixed(h): continue
            y, m, d, hr = when(h); c = clocks_on(spans, '%04d-%02d-%02d' % (y, m, d))
            if c == frozenset(['MEZ']): out[h + 1] = t
            elif c == frozenset(['UTC']): out[h] = t
        return out
    RA = raw(A, SA); RB = raw(B, SB); one = dict(left)
    for rr in RA:
        if rr in RB and (rr - 1) not in one and when(rr - 1)[0] <= 2025: one[rr - 1] = (RA[rr], RB[rr])
    return {'sealed': sealed, 'left_out': left, 'one_clock': one}
def stats(P, dh):
    """as score.py reckons a pair"""
    n = w = 0; nm = [0] * 13; wm = [0] * 13; gm = [0.0] * 13; nh = [0] * 24; wh = [0] * 24; n7 = w7 = 0; gsum = 0.0; best = -99.0; per = {'early': [0, 0], 'late': [0, 0]}; ns = ws = 0
    for h in sorted(P):
        y, m, d, hr = when(h); a, b = P[h]; diff = a - b; warm = diff > 0; n += 1; w += warm; nm[m] += 1; wm[m] += warm; gm[m] -= diff; gsum -= diff
        if diff > best: best = diff
        if m in (12, 1, 2):
            nh[hr] += 1; wh[hr] += warm
            if 1951 <= y <= 1980: per['early'][0] += 1; per['early'][1] += warm
            if 1991 <= y <= 2020: per['late'][0] += 1; per['late'][1] += warm
        if m in (6, 7, 8): ns += 1; ws += warm
        if m == 1 and hr == 7: n7 += 1; w7 += warm
    sh_m = [100.0 * wm[m] / nm[m] if nm[m] else 0.0 for m in range(13)]; sh_h = [100.0 * wh[i] / nh[i] if nh[i] else 0.0 for i in range(24)]; gap_m = [gm[m] / nm[m] if nm[m] else 0.0 for m in range(13)]
    return dict(n=n, k=w, share=100.0 * w / n, jan=sh_m[1], jan7=100.0 * w7 / n7, month_most=max(range(1, 13), key=lambda m: sh_m[m]), hour_most=max(range(24), key=lambda i: sh_h[i]), djf=100.0 * sum(wh) / sum(nh), jja=100.0 * ws / ns, best=best,
                gap=gsum / n, per100=100.0 * gsum / n / dh, month_gap_most=max(range(1, 13), key=lambda m: gap_m[m]), month_gap_least=min(range(1, 13), key=lambda m: gap_m[m]),
                early=100.0 * per['early'][1] / per['early'][0], late=100.0 * per['late'][1] / per['late'][0], gap_m=gap_m, sh_m=sh_m)
def verdicts(S):
    Z, F, B = S['Z'], S['F'], S['B']; every = (Z, F, B)
    return [Z['share'] < 1.0, 1.0 <= Z['jan7'] <= 8.0, 8.0 <= F['jan'] <= 25.0, 6.0 <= B['jan'] <= 22.0, all(s['month_most'] in (12, 1) for s in every), all(5 <= s['hour_most'] <= 9 and s['djf'] > 0 for s in every),
            all(s['djf'] > 0 and s['jja'] < s['djf'] / 10 for s in every), 4.0 <= round(Z['best'], 6) <= 12.0, 0.48 <= Z['per100'] <= 0.58, all(s['month_gap_most'] in (4, 5, 6) for s in every), all(s['month_gap_least'] in (12, 1) for s in every),
            bool(0.5 <= Z['late'] / Z['early'] <= 2.0), F['share'] > B['share'] > Z['share']]
def middle(v): v = sorted(v); n = len(v); return v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2.0
W = {}; ST = {'sealed': {}, 'left_out': {}, 'one_clock': {}}
for key, top, a, foot, b, dh in PAIRS:
    W[key] = ways(a, b)
    for v in ST:
        ST[v][key] = stats(W[key][v], dh); assert str(ST[v][key]['n']) == TF['%s_%s_n' % (key, v)] and str(ST[v][key]['k']) == TF['%s_%s_k' % (key, v)], (key, v)
    s = ST['sealed'][key]; print('%s: the foot warmer by %.4f degrees on average, %.4f a hundred metres; by month: %s' % (key, s['gap'], s['per100'], ' '.join('%.4f' % x for x in s['gap_m'][1:])))
    print('FIG %s_gap4 %.4f' % (key, s['gap'])); print('FIG %s_gap100_4 %.4f' % (key, s['per100']))
    for m in range(1, 13): print('FIG %s_gapm4_%d %.4f' % (key, m, s['gap_m'][m]))
    leads = [round(x - y, 1) for x, y in W[key]['sealed'].values() if x > y]; assert len(leads) == s['k']
    print('   BY HOW MUCH, among the %d hours warmer on top: the middle lead %.1f degrees; ahead by less than half a degree in %d, by less than one degree in %d, by less than two in %d, by five or more in %d, by ten or more in %d (leads are differences of two readings to a tenth of a degree, rounded to a tenth before they are compared)' % (len(leads), middle(leads), sum(1 for x in leads if x < 0.5), sum(1 for x in leads if x < 1.0), sum(1 for x in leads if x < 2.0), sum(1 for x in leads if x >= 5.0), sum(1 for x in leads if x >= 10.0)))
    for name, val in (('lead_median', '%.1f' % middle(leads)), ('lead_under_half', sum(1 for x in leads if x < 0.5)), ('lead_under_1', sum(1 for x in leads if x < 1.0)), ('lead_under_2', sum(1 for x in leads if x < 2.0)), ('lead_5_or_more', sum(1 for x in leads if x >= 5.0)), ('lead_10_or_more', sum(1 for x in leads if x >= 10.0))): print('FIG %s_%s %s' % (key, name, val))
# the Zugspitze's January mornings at 7 o'clock
P = W['Z']['sealed']; by = {}; leads = []
for h, (x, y) in P.items():
    yy, m, d, hr = when(h)
    if m == 1 and hr == 7:
        c = by.setdefault(yy, [0, 0]); c[0] += 1; c[1] += x > y
        if x > y: leads.append(round(x - y, 1))
n7 = sum(c[0] for c in by.values()); k7 = sum(c[1] for c in by.values()); assert str(n7) == TF['Z_sealed_jan7_n'] and str(k7) == TF['Z_sealed_jan7_k'] and len(leads) == k7
full = {y: c for y, c in by.items() if c[0] >= 28}; none = sorted(y for y, c in full.items() if c[1] == 0); top = max(full.items(), key=lambda t: (t[1][1], -t[0])); ten = sorted(y for y, c in full.items() if c[1] >= 10)
print('Z, January at 7 o\'clock: %d mornings, %d warmer on top; Januaries with at least 28 such mornings counted: %d of %d; with no morning warmer on top: %d (%s); with ten or more: %d (%s); the most: %d of %d in %d; the middle January has %s' % (
    n7, k7, len(full), len(by), len(none), ' '.join(str(y) for y in none), len(ten), ' '.join(str(y) for y in ten), top[1][1], top[1][0], top[0], middle([c[1] for c in full.values()])))
print('   by January: ' + ' '.join('%d:%d' % (y, c[1]) for y, c in sorted(by.items())))
print('   BY HOW MUCH, on those %d mornings: the middle lead %.1f degrees; ahead by less than half a degree on %d, by less than one degree on %d, by five or more on %d' % (k7, middle(leads), sum(1 for x in leads if x < 0.5), sum(1 for x in leads if x < 1.0), sum(1 for x in leads if x >= 5.0)))
for name, val in (('januaries', len(by)), ('januaries_full', len(full)), ('januaries_none', len(none)), ('januaries_ten', len(ten)), ('january_most', top[1][1]), ('january_most_of', top[1][0]), ('january_most_year', top[0]), ('january_middle', middle([c[1] for c in full.values()])),
                  ('jan7_lead_median', '%.1f' % middle(leads)), ('jan7_under_half', sum(1 for x in leads if x < 0.5)), ('jan7_under_1', sum(1 for x in leads if x < 1.0)), ('jan7_5_or_more', sum(1 for x in leads if x >= 5.0))): print('FIG Z_%s %s' % (name, val))
# the thirteen verdicts, three ways
SC = re.findall(r'(?m)^LINE (\d+) \(odds [\d.]+\): (HELD|FAILED)', open(U + 'score.out', encoding='utf-8').read()); V = {v: verdicts(ST[v]) for v in ST}
assert [x[1] == 'HELD' for x in SC] == V['sealed'], 'the verdicts reckoned here for the sealed way are not the scorer\'s'
for v in ('sealed', 'one_clock', 'left_out'): print('the thirteen verdicts, %s: %s (%d held)' % (v, ' '.join('H' if x else 'F' for x in V[v]), sum(V[v]))); print('FIG verdicts_%s %s' % (v, ''.join('H' if x else 'F' for x in V[v])))
diff = sorted(set(i + 1 for v in ('one_clock', 'left_out') for i in range(13) if V[v][i] != V['sealed'][i])); print('lines whose verdict differs by one of the other two ways: %s' % (' '.join(str(i) for i in diff) or 'none')); print('FIG verdicts_differ %s' % (' '.join(str(i) for i in diff) or 'none'))
for v in ('one_clock', 'left_out'):
    s = ST[v]; print('   %s: B month with most %d (December %.2f, January %.2f); Z 1991-2020 %.2f against 1951-1980 %.2f; Z largest lead %.1f; hours with most in December to February: %s' % (v, s['B']['month_most'], s['B']['sh_m'][12], s['B']['sh_m'][1], s['Z']['late'], s['Z']['early'], s['Z']['best'], ' '.join(str(s[k]['hour_most']) for k in 'ZFB')))
