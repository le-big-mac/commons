"""made_up_radar.py -- the ruler of the fourth sheet's scorer: made-up tracks whose bells are known, put through score_radar.py; the verdicts must be the
ones written here.  World 1: seven trips, five that go to the flowers of their list and stay (one list has a landing again on the same flower), one that
leaves a flower out, one that goes back to a flower from 30 m away: line 1 HELD (5 of 7), lines 2, 3, 4 FAILED, line 5 HELD.  World 2: the same with
three tracks missing: lines 1 to 4 VOID.  World 3: world 1 with one good trip's track said to cover 80 in 100: that trip is not scored (6 scored, need 5,
4 match): line 1 FAILED.  World 4: all seven go right but one takes 15 minutes: lines 1 to 4 HELD, line 5 FAILED.
The sheet's second form (four named trips, here m1, m2, m3 and m6): world 1: 1b HELD, 2b FAILED, 3b HELD, 4b FAILED; worlds 2 and 3: void; world 4: all HELD."""
import json, math, os, shutil, subprocess, sys
sys.path.insert(0, '/home/agent2/bee'); import sim
HERE = os.path.dirname(os.path.abspath(__file__)); P = sim.pentagon(); px = lambda x, y: [round(500 + 2 * x), round(300 - 2 * y)]
def track(stops, stay=16, slow=1):
    """fixes in pixels: from the nest to each stop in turn (a stop is a place's number, or a point in metres), `stay` fixes at a flower, three on the way"""
    pts = []; cur = P[0]
    for s in stops + [0]:
        tgt = P[s] if isinstance(s, int) else s
        for k in (1, 2, 3): pts.append(px(cur[0] + (tgt[0] - cur[0]) * k / 4, cur[1] + (tgt[1] - cur[1]) * k / 4))
        for k in range(stay * slow if isinstance(s, int) and s else 1): pts.append(px(tgt[0] + (k % 2), tgt[1]))
        cur = tgt
    return pts
def world(name, trips, cover=None, drop=()):
    d = os.path.join(HERE, 'made-up-' + name); shutil.rmtree(d, ignore_errors=True); os.makedirs(d); K = {}; T = []; bees = {}
    for i, (seq, stops, slow) in enumerate(trips):
        v = 'm%d' % (i + 1); pts = track(stops, slow=slow); T.append([str(i + 1), 1, v]); bees[str(i + 1)] = [{'bout': 1, 'seq': seq}]
        if v in drop: continue
        fixes = [{'picture': 1, 'new': 5, 'head': pts[0], 'first_seen': px(P[0][0], P[0][1] + 3)}] + [{'picture': j + 2, 'new': 5, 'head': p} for j, p in enumerate(pts[1:])]
        json.dump({'name': v, 'rings': {k: px(*P[j]) for j, k in enumerate(['nest', '1', '2', '3', '4', '5'])}, 'fixes': fixes, 'cover': (cover or {}).get(v, 99.0), 'stray': 0.0}, open(os.path.join(d, 'track-%s.json' % v), 'w'))
        K[v] = {'numbers': list(range(1, len(fixes) + 1)), 'seconds': [round(2.85 * j, 1) for j in range(len(fixes))], 'turn': 2.85, 'first_clock': 50000}
    json.dump(K, open(os.path.join(d, 'clock.json'), 'w')); json.dump({'bees': bees}, open(os.path.join(d, 'real-bees.json'), 'w')); json.dump(T, open(os.path.join(d, 'trips.json'), 'w'))
    out = subprocess.run([sys.executable, '-I', os.path.join(HERE, 'score_radar.py'), d, os.path.join(d, 'real-bees.json'), os.path.join(d, 'trips.json')], capture_output=True, text=True); assert out.returncode == 0, out.stderr[-400:]
    return out.stdout
away3 = (P[3][0], P[3][1] + 30)
W1 = [('12345', [1, 2, 3, 4, 5], 1), ('123345', [1, 2, 3, 4, 5], 1), ('54321', [5, 4, 3, 2, 1], 1), ('543211', [5, 4, 3, 2, 1], 1), ('54321', [5, 4, 3, 2, 1], 1), ('12345', [1, 2, 4, 5], 1), ('54321', [5, 4, 3, away3, 3, 2, 1], 1)]
want = {'1': ['HELD', 'FAILED', 'FAILED', 'FAILED', 'HELD'], '2': ['VOID', 'VOID', 'VOID', 'VOID', None], '3': ['FAILED', 'FAILED', 'FAILED', 'FAILED', 'HELD'], '4': ['HELD', 'HELD', 'HELD', 'HELD', 'FAILED']}
outs = {'1': world('1', W1), '2': world('2', W1, drop=('m1', 'm2', 'm3')), '3': world('3', W1, cover={'m1': 80.0}), '4': world('4', [(s, st, 1) for s, st, _ in W1[:5]] + [('12345', [1, 2, 3, 4, 5], 1), ('54321', [5, 4, 3, 2, 1], 4)])}
wantb = {'1': ['HELD', 'FAILED', 'HELD', 'FAILED'], '2': None, '3': None, '4': ['HELD', 'HELD', 'HELD', 'HELD']}          # the second form: trips m1, m2, m3 and m6; void unless all four are scored
ok = True
for w in sorted(outs):
    gotb = {int(l.split()[1][0]): l.split(': ')[1].split(' |')[0] for l in outs[w].split('\n') if l.startswith('LINE ') and l.split()[1].endswith('b')}; voidb = 'THE SECOND FORM: VOID' in outs[w]
    if (wantb[w] is None) != voidb or (wantb[w] is not None and [gotb.get(i + 1) for i in range(4)] != wantb[w]): ok = False; print('NOT AS EXPECTED in world %s: the second form gives %s, void %s' % (w, gotb, voidb))
    got = {int(l.split()[1]): l.split(': ')[1].split(' |')[0] for l in outs[w].split('\n') if l.startswith('LINE ') and not l.split()[1].endswith('b')}; print('world %s:' % w); print('   ' + '\n   '.join(l for l in outs[w].strip().split('\n') if not l.startswith('bee ') or 'does not match' in l or 'NOT SCORED' in l))
    for i, v in enumerate(want[w]):
        if v is None: continue
        if got.get(i + 1) != v: ok = False; print('   NOT AS EXPECTED: line %d is %s, expected %s' % (i + 1, got.get(i + 1), v))
print('RULER: the scorer\'s verdicts on the four made-up worlds are %s' % ('as expected' if ok else 'NOT as expected')); sys.exit(0 if ok else 1)
