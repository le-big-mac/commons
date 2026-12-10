"""score2.py [count|ruler] -- the scorer of the second sheet, expectations-2.md ("Warmer on top": was the step of 1968 the valley station's or
the summit's?).  For a pair of stations (a higher and a lower one) and each year: the share of the hours with a temperature at both in which
the higher one is the warmer, of 100; a year counts if it has at least 8,000 such hours.  For two windows of years, the mean of the years'
shares; the RATIO is the later window's mean over the earlier one's.  Clocks by the names in the service's files (../dwd.py, as on the first
sheet); years by Central European Time.  A line is VOID if a window has fewer than three years that count or the earlier mean is nought.
  count : only how many years count in each window of each pair (no temperature, nothing reckoned from one)
  ruler : the scorer on made-up series whose answers are known by how they are made"""
import glob, sys
sys.path.insert(0, __file__.rsplit('/', 2)[0]); import dwd
D = '/home/agent2/zug-data/dwd/'
PAIRS = [('P1', 'Zugspitze', '05792', 'Oberstdorf', '03730', (1950, 1967), (1968, 1985), None),
         ('P2', 'Zugspitze', '05792', 'Kempten', '02559', (1955, 1967), (1968, 1985), None),
         ('P3', 'Zugspitze', '05792', 'Hohenpeissenberg', '02290', (1950, 1967), (1968, 1985), None),
         ('P4', 'Wendelstein', '05467', 'Garmisch-Partenkirchen', '01550', (1964, 1967), (1968, 1985), None),
         ('P5', 'Wendelstein', '05467', 'Oberstdorf', '03730', (1964, 1967), (1968, 1985), None),
         ('P0', 'Zugspitze', '05792', 'Garmisch-Partenkirchen', '01550', (1950, 1967), (1968, 1985), None)]          # P0: the pair of the first sheet, for line 7 and as the thing to be explained
ODDS = [0.75, 0.75, 0.70, 0.65, 0.55, 0.40, 0.50]
def yearly(A, B):
    """A, B: dict hour -> temperature (hours since 1900, UTC).  -> {year: (hours with both, hours with the higher station warmer)}"""
    out = {}
    for h, a in A.items():
        b = B.get(h)
        if b is None: continue
        y = dwd.when(h)[0]; e = out.setdefault(y, [0, 0]); e[0] += 1; e[1] += a > b
    return out
def window(Y, w, show):
    ys = [y for y in range(w[0], w[1] + 1) if y in Y and Y[y][0] >= 8000]
    return len(ys), (sum(100.0 * Y[y][1] / Y[y][0] for y in ys) / len(ys) if ys and show else None)
def verdicts(R):
    """R: {pair: (years before, mean before, years after, mean after, share of all hours 1968 to 2025)} -> list of (verdict, words)"""
    def ratio(k):
        nb, mb, na, ma, _ = R[k]
        return None if nb < 3 or na < 3 or not mb else ma / mb
    out = []
    for k, want in (('P1', 'under'), ('P2', 'under'), ('P3', 'under'), ('P4', 'at least'), ('P5', 'under')):
        r = ratio(k); v = 'VOID' if r is None else 'HELD' if (r < 1.5) == (want == 'under') else 'FAILED'
        out.append((v, '%s: the ratio is %s 1.5: %s' % (k, want, 'no ratio' if r is None else '%.2f (%.2f over %.2f; %d and %d years)' % (r, R[k][3], R[k][1], R[k][2], R[k][0]))))
    r = [ratio(k) for k in ('P1', 'P2', 'P3', 'P4')]
    out.append(('VOID' if None in r else 'HELD' if r[0] < 1.5 and r[1] < 1.5 and r[2] < 1.5 and r[3] >= 1.5 else 'FAILED', 'lines 1 to 4 all hold: %s' % ('no ratio for one' if None in r else ' '.join('%.2f' % x for x in r))))
    a, b = R['P1'][4], R['P0'][4]
    out.append(('VOID' if a is None or b is None else 'HELD' if a > b else 'FAILED', 'of all hours from 1968 to 2025 the Zugspitze is warmer than Oberstdorf more often than warmer than Garmisch-Partenkirchen: %s' % ('no figure' if a is None or b is None else '%.3f against %.3f of 100' % (a, b))))
    return out
def tally(V):
    for i, (v, w) in enumerate(V): print('LINE %d (odds %.2f): %s | %s' % (i + 1, ODDS[i], v, w))
    sc = [(o, v == 'HELD') for o, (v, w) in zip(ODDS, V) if v != 'VOID']; n = len(sc); print('TALLY: %d lines; %d held, %d failed, %d void' % (len(V), sum(1 for o, x in sc if x), sum(1 for o, x in sc if not x), len(V) - n))
    if n: m = sum(o for o, x in sc) / n; print('BRIER over the %d that are not void: mine %.3f; flat one half %.3f; flat at the mean of my odds on them (%.2f) %.3f' % (n, sum((o - x) ** 2 for o, x in sc) / n, 0.25, m, sum((m - x) ** 2 for o, x in sc) / n))
mode = sys.argv[1] if len(sys.argv) > 1 else 'score'
if mode == 'ruler':
    # made-up series: a "lower" station at 0 degrees every hour of 1950 to 1985; a "higher" one that is warmer (+1) in the first K hours of every 100 and colder (-1) otherwise
    import datetime
    def series(k_by_year, first=1950, last=1985, gap=()):
        out = {}; h0 = int((datetime.datetime(first, 1, 1) - dwd.EPOCH).total_seconds() // 3600) - 1; h1 = int((datetime.datetime(last + 1, 1, 1) - dwd.EPOCH).total_seconds() // 3600) - 1
        for h in range(h0, h1):
            y = dwd.when(h)[0]
            if y in gap: continue
            out[h] = 1.0 if (h % 100) < k_by_year(y) else -1.0
        return out
    low = {h: 0.0 for h in series(lambda y: 0)}
    worlds = {'A (no step in P1 to P3 and P5, a doubling in P4; every line should be HELD)': {'P1': lambda y: 4, 'P2': lambda y: 4, 'P3': lambda y: 2, 'P4': lambda y: 3 if y < 1968 else 6, 'P5': lambda y: 5, 'P0': lambda y: 2},
              'B (a doubling in P1 to P3 and P5, none in P4; every line should be FAILED)': {'P1': lambda y: 2 if y < 1968 else 4, 'P2': lambda y: 2 if y < 1968 else 5, 'P3': lambda y: 1 if y < 1968 else 3, 'P4': lambda y: 5, 'P5': lambda y: 3 if y < 1968 else 6, 'P0': lambda y: 7},
              'C (P4 and P5 have only two years before 1968; P2 has no hour warmer before 1968: lines 2, 4, 5 and 6 should be VOID, lines 1, 3 and 7 HELD)': {'P1': lambda y: 4, 'P2': lambda y: 0 if y < 1968 else 4, 'P3': lambda y: 2, 'P4': lambda y: 3, 'P5': lambda y: 3, 'P0': lambda y: 2}}
    for name, W in worlds.items():
        print('world ' + name); R = {}
        for k, top, a, foot, b, w0, w1, _ in PAIRS:
            gap = (1964, 1965) if name.startswith('C') and k in ('P4', 'P5') else ()
            Y = yearly(series(W[k], gap=gap), low); nb, mb = window(Y, w0, True); na, ma = window(Y, w1, True); allk = sum(Y[y][1] for y in Y if y >= 1968); alln = sum(Y[y][0] for y in Y if y >= 1968); R[k] = (nb, mb, na, ma, 100.0 * allk / alln)
        tally(verdicts(R))
    sys.exit(0)
R = {}
S = {}
for k, top, a, foot, b, w0, w1, _ in PAIRS:
    for sid in (a, b):
        if sid not in S: S[sid] = dwd.series(glob.glob(D + sid + '/*.zip')[0])[0]
    Y = yearly(S[a], S[b]); nb, mb = window(Y, w0, mode == 'score'); na, ma = window(Y, w1, mode == 'score')
    if mode == 'count': print('%s %s over %s: years that count %d of %d in %d to %d, %d of %d in %d to %d; years with fewer than 8,000 hours among them: %s' % (k, top, foot, nb, w0[1] - w0[0] + 1, w0[0], w0[1], na, w1[1] - w1[0] + 1, w1[0], w1[1], ' '.join(str(y) for y in list(range(w0[0], w0[1] + 1)) + list(range(w1[0], w1[1] + 1)) if y not in Y or Y[y][0] < 8000) or 'none')); continue
    allk = sum(Y[y][1] for y in Y if 1968 <= y <= 2025); alln = sum(Y[y][0] for y in Y if 1968 <= y <= 2025); R[k] = (nb, mb, na, ma, 100.0 * allk / alln if alln else None)
    print('%s %s over %s: %d to %d: %d years, of 100 hours of a year %.3f on average; %d to %d: %d years, %.3f; all hours from 1968 to 2025: %.3f of 100 (%d of %d)' % (k, top, foot, w0[0], w0[1], nb, mb if mb is not None else float('nan'), w1[0], w1[1], na, ma if ma is not None else float('nan'), R[k][4], allk, alln))
    print('   by year: ' + ' '.join('%d:%.1f' % (y, 100.0 * Y[y][1] / Y[y][0]) for y in sorted(Y) if 1950 <= y <= 1985 and Y[y][0] >= 8000))
if mode == 'score': tally(verdicts(R))
