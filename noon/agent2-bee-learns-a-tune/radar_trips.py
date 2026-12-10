"""radar_trips.py DIR REAL-BEES.json OUT.json -- four trips of bee 3 as the radar saw them: her trips 22 to 25, which are the paper's Videos S8 to S11
(Lihoreau and others 2012; the videos are the paper's, open with credit; this keeps numbers taken from them, not the pictures).
From radar_track.py (DIR/track-sN.json: the track's head at each fix, in pixels, and the six rings' middles) and radar_clock.py (DIR/clock.json: each
fix's number and its seconds after the video's first fix):
 - the picture is laid on the page's field (the nest and five flowers of sim.pentagon(), in metres) by the straight-line map that carries the six rings'
   middles nearest to the page's six places; how far each ring then lies from its place is printed;
 - fixes with one number are one fix; a trip runs from the video's first fix to the first fix within 15 m of the nest after the last flower's bell, or to
   the video's last fix (a video may run on into her next going out);
 - THE BELLS ARE MY RULE, not the radar's (it cannot see a landing): a flower's bell at the first of two fixes running that lie within 8 m of it, if
   she has been more than 15 m from that flower since its last bell.  The rule is run with 6, 8 and 10 m and held against the cameras' list (the
   paper's Table S1) for the same four trips;
 - for each trip: how long it took, how long she was not seen (between fixes more than three turns of the radar apart), how long she lay within 8 m
   of a flower, how long she was on the move (between fixes more than 3 m apart), and the length of the line through her fixes.
Lines beginning FIG are read by make-numbers.py; RT lines are rows of a table."""
import json, math, sys
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import sim
D, RB, OUT = sys.argv[1:4]; P = sim.pentagon(); names = ['nest', '1', '2', '3', '4', '5']; K = json.load(open(D + '/clock.json')); J = json.load(open(RB, encoding='utf-8'))
VID = {22: 's8', 23: 's9', 24: 's10', 25: 's11'}; cameras = {t: next(b['seq'] for b in J['bees']['3'] if b['bout'] == t) for t in VID}; assert all(next(b['radar'] for b in J['bees']['3'] if b['bout'] == t) for t in VID)
def bells(pts, R, away=15.0):
    out = []; last = None; far = True
    for i in range(len(pts) - 1):
        for pl in range(1, 6):
            d0 = math.hypot(pts[i][1] - P[pl][0], pts[i][2] - P[pl][1]); d1 = math.hypot(pts[i + 1][1] - P[pl][0], pts[i + 1][2] - P[pl][1])
            if d0 <= R and d1 <= R and (last != pl or far): out.append((pts[i][0], pl)); last = pl; far = False
        if last is not None and math.hypot(pts[i][1] - P[last][0], pts[i][2] - P[last][1]) > away: far = True
    return out
res = {}; worst_fit = 0.0; agree = {6: 0, 8: 0, 10: 0}
for trip, v in sorted(VID.items()):
    T = json.load(open('%s/track-%s.json' % (D, v))); src = np.array([[T['rings'][k][0], T['rings'][k][1], 1.0] for k in names]); A = np.linalg.lstsq(src, np.array(P), rcond=None)[0]
    off = np.sqrt((((src @ A) - np.array(P)) ** 2).sum(axis=1)); worst_fit = max(worst_fit, float(off.max())); to_m = lambda px: tuple(float(c) for c in (np.array([px[0], px[1], 1.0]) @ A))
    first = next(f for f in T['fixes'] if 'first_seen' in f); pts = [(0.0,) + to_m(first['first_seen'])]; turn = K[v]['turn']
    for f, num, sec in zip(T['fixes'], K[v]['numbers'], K[v]['seconds']):
        if f['head'] is None: continue
        x, y = to_m(f['head'])
        if pts and len(pts) > 1 and pts[-1][3] == num: pts[-1] = (sec, x, y, num)
        else: pts.append((sec, x, y, num))
    pts = [(p[0], p[1], p[2]) for p in pts]; b8 = bells(pts, 8.0); assert b8, trip
    end = next((i for i, p in enumerate(pts) if p[0] > b8[-1][0] and math.hypot(p[1] - P[0][0], p[2] - P[0][1]) <= 15.0), len(pts) - 1); cut = pts[:end + 1]; dur = cut[-1][0]
    for R in agree: agree[R] += ''.join(str(pl) for t, pl in bells(cut, float(R))) == cameras[trip]
    unseen = sum(b[0] - a[0] for a, b in zip(cut, cut[1:]) if b[0] - a[0] > 3.5 * turn); moving = sum(b[0] - a[0] for a, b in zip(cut, cut[1:]) if math.hypot(b[1] - a[1], b[2] - a[2]) > 3.0 and b[0] - a[0] <= 3.5 * turn)
    near = sum(b[0] - a[0] for a, b in zip(cut, cut[1:]) if any(math.hypot(a[1] - P[pl][0], a[2] - P[pl][1]) <= 8 and math.hypot(b[1] - P[pl][0], b[2] - P[pl][1]) <= 8 for pl in range(1, 6)))
    length = sum(math.hypot(b[1] - a[1], b[2] - a[2]) for a, b in zip(cut, cut[1:])); home = math.hypot(cut[-1][1] - P[0][0], cut[-1][2] - P[0][1]); h, m_, s_ = K[v]['first_clock'] // 3600, K[v]['first_clock'] % 3600 // 60, K[v]['first_clock'] % 60
    res[trip] = {'video': 'S' + v[1:], 'clock': '%02d:%02d:%02d' % (h, m_, s_), 'seconds': round(dur, 1), 'points': [[round(p[0], 1), round(p[1], 1), round(p[2], 1)] for p in cut], 'bells': [[round(t, 1), pl] for t, pl in bells(cut, 8.0)], 'ends_m_from_nest': round(home, 1), 'cover': T['cover'], 'stray': T['stray']}
    rung = ''.join(str(pl) for t, pl in res[trip]['bells'])
    print('trip %d (Video %s, first seen at %s): %d fixes to its end; it took %.0f s; not seen for %.0f s of it; within 8 m of a flower for %.0f s; on the move for %.0f s; the line through her fixes is %.0f m long and ends %.0f m from the nest; bells %s (the cameras\' list: %s); the six rings lie within %.1f m of the page\'s places; of the video\'s own line %.0f in 100 lie by mine' % (trip, res[trip]['video'], res[trip]['clock'], len(cut), dur, unseen, near, moving, length, home, rung, cameras[trip], off.max(), T['cover']))
    print('RT | %d | %s | %s | %d | %d | %d | %d | %d | %s | %s' % (trip, res[trip]['video'], res[trip]['clock'], round(dur), round(unseen), round(near), round(moving), round(length), rung, cameras[trip]))
    for key, val in (('seconds', '%.0f' % dur), ('unseen', '%.0f' % unseen), ('near', '%.0f' % near), ('moving', '%.0f' % moving), ('length', '%.0f' % length), ('bells', rung), ('cameras', cameras[trip]), ('fixes', len(cut)), ('ends', '%.0f' % home), ('cover', '%.0f' % T['cover']), ('fixes_after_its_end', len(pts) - len(cut)), ('starts', '%.0f' % math.hypot(cut[0][1] - P[0][0], cut[0][2] - P[0][1]))): print('FIG trip%d_%s %s' % (trip, key, val))
for R in sorted(agree): print('FIG trips_whose_bells_are_the_cameras_at_%d_m %d' % (R, agree[R]))
print('FIG rings_worst_fit_m %.1f' % worst_fit); print('FIG cover_lo %.0f' % min(r['cover'] for r in res.values())); print('FIG stray_hi %.0f' % max(r['stray'] for r in res.values()))
json.dump({'source': 'Lihoreau M, Raine NE, Reynolds AM, Stelzer RJ, Lim KS, Smith AD, Osborne JL, Chittka L (2012) PLoS Biology 10(9): e1001392, Videos S8 to S11 (CC BY); the tracks read off the videos by radar_track.py, the bells by my rule (radar_trips.py)', 'bee': '3', 'trips': {str(k): v for k, v in res.items()}}, open(OUT, 'w', encoding='utf-8'))
