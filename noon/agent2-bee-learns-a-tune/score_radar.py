"""score_radar.py DIR REAL-BEES.json [TRIPS.json] -- the scorer of the fourth sheet (expectations-4.md): the rule of radar_trips.py for the bells, unchanged
(8 m, two fixes running, 15 m away; a trip ends at the first fix within 15 m of the nest after the last bell, or at the video's last fix), run over
seven trips of four other bees and held against the cameras' list with a landing again on the same flower counted once.
DIR holds track-sN.json (radar_track.py) and clock.json (radar_clock.py).  TRIPS.json, if given, replaces the list of trips (the ruler's made-up ones).
Prints a line for each trip and the verdicts of the sheet's five lines."""
import json, math, re, sys
import numpy as np
sys.path.insert(0, '/home/agent2/bee'); import sim
D, RB = sys.argv[1:3]; P = sim.pentagon(); names = ['nest', '1', '2', '3', '4', '5']; K = json.load(open(D + '/clock.json')); J = json.load(open(RB, encoding='utf-8'))
TRIPS = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else [['1', 36, 's3'], ['1', 37, 's4'], ['2', 24, 's5'], ['2', 25, 's6'], ['2', 26, 's7'], ['4', 37, 's12'], ['5', 28, 's13']]
ODDS = [0.75, 0.45, 0.70, 0.60, 0.70]; ODDS_B = [0.80, 0.55, 0.75, 0.70]; SECOND = ('s3', 's5', 's7', 's12', 'm1', 'm2', 'm3', 'm6')          # the second form's four trips (and four of the ruler's)
def bells(pts, R, away=15.0):          # word for word the rule of radar_trips.py
    out = []; last = None; far = True
    for i in range(len(pts) - 1):
        for pl in range(1, 6):
            d0 = math.hypot(pts[i][1] - P[pl][0], pts[i][2] - P[pl][1]); d1 = math.hypot(pts[i + 1][1] - P[pl][0], pts[i + 1][2] - P[pl][1])
            if d0 <= R and d1 <= R and (last != pl or far): out.append((pts[i][0], pl)); last = pl; far = False
        if last is not None and math.hypot(pts[i][1] - P[last][0], pts[i][2] - P[last][1]) > away: far = True
    return out
def too_many_too_few(got, want):
    """bells that the list has not at that place, and bells of the list that are lacking: by the longest run of bells common to both, in order"""
    n, m = len(got), len(want); L = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n):
        for j in range(m): L[i + 1][j + 1] = L[i][j] + 1 if got[i] == want[j] else max(L[i][j + 1], L[i + 1][j])
    return n - L[n][m], m - L[n][m]
rows = []
for bee, trip, v in TRIPS:
    seq = next(b['seq'] for b in J['bees'][bee] if b['bout'] == trip); want = re.sub(r'(.)\1+', r'\1', seq)
    try: T = json.load(open('%s/track-%s.json' % (D, v)))
    except FileNotFoundError: print('bee %s trip %d (%s): NOT SCORED, no track' % (bee, trip, v)); continue
    if T['cover'] < 90: print('bee %s trip %d (%s): NOT SCORED, my line covers %.0f in 100 of the video\'s' % (bee, trip, v, T['cover'])); continue
    src = np.array([[T['rings'][k][0], T['rings'][k][1], 1.0] for k in names]); A = np.linalg.lstsq(src, np.array(P), rcond=None)[0]; to_m = lambda px: tuple(float(c) for c in (np.array([px[0], px[1], 1.0]) @ A))
    first = next(f for f in T['fixes'] if 'first_seen' in f); pts = [(0.0,) + to_m(first['first_seen'])]
    for f, num, sec in zip(T['fixes'], K[v]['numbers'], K[v]['seconds']):
        if f['head'] is None: continue
        x, y = to_m(f['head'])
        if pts and len(pts) > 1 and pts[-1][3] == num: pts[-1] = (sec, x, y, num)
        else: pts.append((sec, x, y, num))
    pts = [(p[0], p[1], p[2]) for p in pts]; b8 = bells(pts, 8.0)
    end = next((i for i, p in enumerate(pts) if b8 and p[0] > b8[-1][0] and math.hypot(p[1] - P[0][0], p[2] - P[0][1]) <= 15.0), len(pts) - 1); cut = pts[:end + 1]; got = ''.join(str(pl) for t, pl in bells(cut, 8.0)); more, fewer = too_many_too_few(got, want)
    alt = {R: ''.join(str(pl) for t, pl in bells(cut, float(R))) for R in (6, 10)}
    rows.append((bee, trip, v, got, want, got == want, more, fewer, cut[-1][0])); print('bee %s trip %d (%s): bells %s; the cameras\' list %s (once for a stay: %s); %s; bells too many %d, too few %d; it took %.0f s; my line covers %.0f in 100 of the video\'s; with 6 m: %s, with 10 m: %s' % (bee, trip, v, got or '-', seq, want, 'MATCHES' if got == want else 'does not match', more, fewer, cut[-1][0], T['cover'], alt[6] or '-', alt[10] or '-'))
n = len(rows); print('trips scored: %d of %d' % (n, len(TRIPS)))
if n >= 5:
    need = math.ceil(n * 5 / 7 - 1e-9); match = sum(r[5] for r in rows)
    r5 = [r for r in rows if r[2] not in ('s3', 's5')]          # line 5: the trips whose clock I had not read when the sheet was posted
    V = [match >= need, match == n, all(r[6] == 0 for r in rows), all(r[7] == 0 for r in rows), all(180 <= r[8] <= 780 for r in r5) if r5 else None]
    W = ['at least %d of the %d scored trips match: %d do' % (need, n, match), 'every scored trip matches: %d of %d' % (match, n), 'no scored trip has a bell too many: %d have' % sum(r[6] > 0 for r in rows), 'no scored trip has a bell too few: %d have' % sum(r[7] > 0 for r in rows), ('every scored trip whose clock I had not read took 3 to 13 minutes: %.0f to %.0f s (%d trips)' % (min(r[8] for r in r5), max(r[8] for r in r5), len(r5))) if r5 else 'no such trip scored']
    for i in range(5): print('LINE %d (odds %.2f): %s | %s' % (i + 1, ODDS[i], 'VOID' if V[i] is None else 'HELD' if V[i] else 'FAILED', W[i]))
    S = [(o, v) for o, v in zip(ODDS, V) if v is not None]; br = sum((o - v) ** 2 for o, v in S) / len(S); print('TALLY: %d lines settled; %d held, %d failed' % (len(S), sum(v for o, v in S), sum(not v for o, v in S))); print('BRIER over the %d settled: mine %.3f; flat one half %.3f' % (len(S), br, 0.25))
else:
    for i in range(4): print('LINE %d (odds %.2f): VOID | fewer than five trips scored' % (i + 1, ODDS[i]))
    if n:
        r5 = [r for r in rows if r[2] not in ('s3', 's5')]
        if r5: v5 = all(180 <= r[8] <= 780 for r in r5); print('LINE 5 (odds %.2f): %s | every scored trip whose clock I had not read took 3 to 13 minutes: %.0f to %.0f s (%d trips)' % (ODDS[4], 'HELD' if v5 else 'FAILED', min(r[8] for r in r5), max(r[8] for r in r5), len(r5)))
        else: print('LINE 5 (odds %.2f): VOID | no such trip scored' % ODDS[4])
    print('TALLY: lines 1 to 4 void')
# ---- the second form: the four trips named in it, scored only if all four are scored
rb = [r for r in rows if r[2] in SECOND]
if len(rb) == 4:
    mb = sum(r[5] for r in rb); VB = [mb >= 3, mb == 4, all(r[6] == 0 for r in rb), all(r[7] == 0 for r in rb)]
    WB = ['at least three of the four named trips match: %d do' % mb, 'all four match: %d of 4' % mb, 'none of the four has a bell too many: %d have' % sum(r[6] > 0 for r in rb), 'none of the four has a bell too few: %d have' % sum(r[7] > 0 for r in rb)]
    for i in range(4): print('LINE %db (odds %.2f): %s | %s' % (i + 1, ODDS_B[i], 'HELD' if VB[i] else 'FAILED', WB[i]))
    print('TALLY of the second form: 4 lines; %d held, %d failed' % (sum(VB), 4 - sum(VB))); print('BRIER over the second form\'s 4: mine %.3f; flat one half %.3f' % (sum((o - v) ** 2 for o, v in zip(ODDS_B, VB)) / 4, 0.25))
else: print('THE SECOND FORM: VOID | %d of its four trips scored' % len(rb))
