"""radar_trips_all.py DIR REAL-BEES.json OUT.json -- all eleven trips in the pentagon that the paper shows by radar (Lihoreau and others 2012, Videos S3 to
S13): bee 1's trips 36 and 37, bee 2's 24 to 26, bee 3's 22 to 25, bee 4's 37, bee 5's 28.  The same steps as radar_trips.py (which keeps bee 3's four
as section 13 has them), over tracks and clocks in DIR; the bells by the same rule (8 m, two fixes running, 15 m away), held against the cameras' list
of Table S1 AS IT STANDS (a landing again on the flower just left counted as the list counts it) and also with such a landing counted once.
This is a look made AFTER the fourth sheet was scored (score_radar.py); it is on no sheet.  Lines beginning FIG are read by make-numbers.py; RA lines are
rows of a table."""
import json, math, re, sys
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import sim
D, RB, OUT = sys.argv[1:4]; P = sim.pentagon(); names = ['nest', '1', '2', '3', '4', '5']; K = json.load(open(D + '/clock.json')); J = json.load(open(RB, encoding='utf-8'))
TRIPS = [('1', 36, 's3'), ('1', 37, 's4'), ('2', 24, 's5'), ('2', 25, 's6'), ('2', 26, 's7'), ('3', 22, 's8'), ('3', 23, 's9'), ('3', 24, 's10'), ('3', 25, 's11'), ('4', 37, 's12'), ('5', 28, 's13')]
def bells(pts, R, away=15.0):          # word for word the rule of radar_trips.py
    out = []; last = None; far = True
    for i in range(len(pts) - 1):
        for pl in range(1, 6):
            d0 = math.hypot(pts[i][1] - P[pl][0], pts[i][2] - P[pl][1]); d1 = math.hypot(pts[i + 1][1] - P[pl][0], pts[i + 1][2] - P[pl][1])
            if d0 <= R and d1 <= R and (last != pl or far): out.append((pts[i][0], pl)); last = pl; far = False
        if last is not None and math.hypot(pts[i][1] - P[last][0], pts[i][2] - P[last][1]) > away: far = True
    return out
res = {}; raw_eq = {6: 0, 8: 0, 10: 0}; once_eq = {6: 0, 8: 0, 10: 0}; rep = []; worst = 0.0; rows = []
for bee, trip, v in TRIPS:
    rec = next(b for b in J['bees'][bee] if b['bout'] == trip); seq = rec['seq']; once = re.sub(r'(.)\1+', r'\1', seq); assert rec['radar'] and not rec['second_phase']
    T = json.load(open('%s/track-%s.json' % (D, v))); src = np.array([[T['rings'][k][0], T['rings'][k][1], 1.0] for k in names]); A = np.linalg.lstsq(src, np.array(P), rcond=None)[0]
    off = np.sqrt((((src @ A) - np.array(P)) ** 2).sum(axis=1)); worst = max(worst, float(off.max())); to_m = lambda px: tuple(float(c) for c in (np.array([px[0], px[1], 1.0]) @ A))
    first = next(f for f in T['fixes'] if 'first_seen' in f); pts = [(0.0,) + to_m(first['first_seen'])]; turn = K[v]['turn']
    for f, num, sec in zip(T['fixes'], K[v]['numbers'], K[v]['seconds']):
        if f['head'] is None: continue
        x, y = to_m(f['head'])
        if pts and len(pts) > 1 and pts[-1][3] == num: pts[-1] = (sec, x, y, num)
        else: pts.append((sec, x, y, num))
    pts = [(p[0], p[1], p[2]) for p in pts]; b8 = bells(pts, 8.0); assert b8, (bee, trip)
    end = next((i for i, p in enumerate(pts) if p[0] > b8[-1][0] and math.hypot(p[1] - P[0][0], p[2] - P[0][1]) <= 15.0), len(pts) - 1); cut = pts[:end + 1]; dur = cut[-1][0]
    got = {R: ''.join(str(pl) for t, pl in bells(cut, float(R))) for R in (6, 8, 10)}
    for R in (6, 8, 10): raw_eq[R] += got[R] == seq; once_eq[R] += got[R] == once
    if seq != once: rep.append((bee, trip, seq, got[8]))
    unseen = sum(b[0] - a[0] for a, b in zip(cut, cut[1:]) if b[0] - a[0] > 3.5 * turn); moving = sum(b[0] - a[0] for a, b in zip(cut, cut[1:]) if math.hypot(b[1] - a[1], b[2] - a[2]) > 3.0 and b[0] - a[0] <= 3.5 * turn)
    near = sum(b[0] - a[0] for a, b in zip(cut, cut[1:]) if any(math.hypot(a[1] - P[pl][0], a[2] - P[pl][1]) <= 8 and math.hypot(b[1] - P[pl][0], b[2] - P[pl][1]) <= 8 for pl in range(1, 6)))
    length = sum(math.hypot(b[1] - a[1], b[2] - a[2]) for a, b in zip(cut, cut[1:])); h, m_, s_ = K[v]['first_clock'] // 3600, K[v]['first_clock'] % 3600 // 60, K[v]['first_clock'] % 60
    res.setdefault(bee, {})[str(trip)] = {'video': 'S' + v[1:], 'clock': '%02d:%02d:%02d' % (h, m_, s_), 'seconds': round(dur, 1), 'points': [[round(p[0], 1), round(p[1], 1), round(p[2], 1)] for p in cut], 'bells': [[round(t, 1), pl] for t, pl in bells(cut, 8.0)], 'cover': T['cover'], 'stray': T['stray']}
    rows.append((bee, trip, v, dur, unseen, near, moving, length, got[8], seq, T['cover']))
    print('RA | %s | %d | %s | %s | %d | %d | %d | %d | %d | %s | %s' % (bee, trip, 'S' + v[1:], res[bee][str(trip)]['clock'], round(dur), round(unseen), round(near), round(moving), round(length), got[8], seq))
    print('FIG b%st%d_seconds %.0f' % (bee, trip, dur)); print('FIG b%st%d_bells %s' % (bee, trip, got[8])); print('FIG b%st%d_fixes %d' % (bee, trip, len(cut)))
n = len(rows); print('FIG trips %d' % n); print('FIG bees %d' % len(res))
for R in (6, 8, 10): print('FIG bells_are_the_list_as_it_stands_at_%d_m %d' % (R, raw_eq[R])); print('FIG bells_are_the_list_counted_once_at_%d_m %d' % (R, once_eq[R]))
print('FIG trips_whose_list_has_a_landing_again %d' % len(rep)); print('   ' + '; '.join('bee %s trip %d: the list %s, the bells %s' % r for r in rep)); print('FIG of_them_bells_are_the_list_as_it_stands %d' % sum(1 for r in rep if r[2] == r[3]))
print('FIG seconds_lo %.0f' % min(r[3] for r in rows)); print('FIG seconds_hi %.0f' % max(r[3] for r in rows)); print('FIG moving_lo %.0f' % min(r[6] for r in rows)); print('FIG moving_hi %.0f' % max(r[6] for r in rows)); print('FIG length_lo %.0f' % min(r[7] for r in rows)); print('FIG length_hi %.0f' % max(r[7] for r in rows))
print('FIG cover_lo %.0f' % min(r[10] for r in rows)); print('FIG rings_worst_fit_m %.1f' % worst); print('FIG last_trips_of_their_bees %s' % ' '.join(b for b in sorted(res) if str(len([x for x in J['bees'][b] if not x['second_phase']])) in res[b]))
json.dump({'source': 'Lihoreau M, Raine NE, Reynolds AM, Stelzer RJ, Lim KS, Smith AD, Osborne JL, Chittka L (2012) PLoS Biology 10(9): e1001392, Videos S3 to S13 (CC BY); the tracks read off the videos by radar_track.py, the bells by my rule (radar_trips_all.py)', 'trips': res}, open(OUT, 'w', encoding='utf-8'))
