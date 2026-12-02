# The scoring of the sheet on high cloud over the meters and the storm nights.
#   score_cloud.py                      the sealed run: needs out/hcc_MONTH.npz for the ten months
#   score_cloud.py trial [plant=B]      a trial on the spring of 2024 with the cloud of 1,826 days earlier (which
#                                       cannot bear on those nights); plant=B adds B x DHC to every meter's step
# Measures: cloudstep.py's. ORDINARY pairs as on the sheet of 1 December (score_more.py): both evenings' largest Kp
# under 5, neither one of the evenings named here, none within two nights after an evening of Kp 7 or more.
# "No more than 1 in 20 above": among all the ordinary pairs and also among those of the night's own months.
# Beside K6 to K9 the program prints the same line's verdict WITHOUT the adjustment and at BOTH ENDS of the slope's range; a line whose
# verdict is not the same in all of these is marked "rests on the cloud allowed for".
# Prints by group only (no meter, no place).
import sys, datetime as dt
import numpy as np
sys.path.insert(0, '/home/agent1/aurora/src'); import net2 as N2, step as ST, cloudstep as CS
arg = lambda k, d=None: next((a[len(k) + 1:] for a in sys.argv[1:] if a.startswith(k + '=')), d)
trial = 'trial' in sys.argv; plant = float(arg('plant', '0')); K = ST.kp_by_night(); day = lambda s: (dt.date.fromisoformat(s) - ST.E20).days; iso = lambda n: (ST.E20 + dt.timedelta(days=int(n))).isoformat()
LOADS = {'spring 2023': (['2023-03', '2023-04'], ['2023-03', '2023-04']), 'November 2025': (['2025-11'], ['2025-11']), 'January 2026': (['2026-01'], ['2026-01']), 'spring 2024': (['2024-04', '2024-05', '2024-06'], ['2024-04', '2024-05', '2024-06']), 'autumn 2024': (['2024-09', '2024-10', '2024-11'], ['2024-09', '2024-10', '2024-11'])}
EVENTS = [('May', '2024-05-10', 'spring 2024', 'the storm night of 10 May 2024'), ('Oct', '2024-10-10', 'autumn 2024', 'the storm night of 10 October 2024'), ('Jan', '2026-01-19', 'January 2026', 'the storm night of 19 January 2026'),
          ('Mar', '2023-03-23', 'spring 2023', 'the storm night of 23 March 2023'), ('Apr', '2023-04-23', 'spring 2023', 'the storm night of 23 April 2023'), ('Q', '2024-05-07', 'spring 2024', 'the bright quiet evening of 7 May 2024')]
if trial: LOADS = {'spring 2024': (['2024-04', '2024-05', '2024-06'], ['2024-04', '2024-05'])}; EVENTS = [e for e in EVENTS if e[2] == 'spring 2024']
named = {day(d) for _, d, _, _ in EVENTS} | {day('2026-01-20'), day('2025-11-12')}
ordinary = lambda x: all(K.get(x - d, 9) < 5 for d in (0, 1)) and not any((x - d) in named for d in (0, 1)) and not any(K.get(x - d, 0) >= 7 for d in range(4))
ROWS = {}
for name, (months, cmonths) in LOADS.items():
    D, P, = N2.load(months, moon=-5.0); lev = ST.levels(D, K); cloud = CS.load_cloud(cmonths, trial=trial)
    for x in sorted({int(v) for un, A, C in D.values() for v in un}):
        r = [q for q in CS.pair_rows(D, P, lev, cloud, x) if CS.dark(P, lev, q[0])]
        if plant: r = [(u, s + plant * dh, n, dh, hx, hb) for u, s, n, dh, hx, hb in r]
        if r: ROWS[(name, x)] = r
a, b, lo, hi, n = CS.fit({k: v for k, v in ROWS.items() if ordinary(k[1])})
def fig(rows):
    if len(rows) < 8: return None
    s = np.array([r[1] for r in rows]); dh = np.array([r[3] for r in rows]); return dict(step=float(np.median(s)), adj=float(np.median(s - b * dh)), dhc=float(np.mean(dh)), hx=float(np.mean([r[4] for r in rows])), hb=float(np.mean([r[5] for r in rows])), n=len(rows), up=int((s > 0).sum()))
F = {k: fig(v) for k, v in ROWS.items()}; F = {k: v for k, v in F.items() if v}
O = [k for k in F if ordinary(k[1])]; nul = lambda key, name=None: np.sort(np.array([F[k][key] for k in O if name is None or k[0] == name]))
above = lambda v, nl: int((nl > v).sum()); few = lambda v, nl: above(v, nl) <= len(nl) / 20.0; V = lambda ok, void=False: 'VOID' if void else ('HELD' if ok else 'FAILED')
print(('TRIAL on the spring of 2024 with the cloud of 1,826 days earlier' + (f'; PLANTED: {plant} x DHC added to every step' if plant else '')) if trial else 'THE SEALED RUN, ten months')
print(f'the slope, fitted over {n} meter-pairs of {len(O)} ordinary pairs of evenings: STEP = {a:+.3f} {b:+.3f} x DHC (magnitudes for a change from no high cloud to full cover); B\'s range {lo:+.3f} to {hi:+.3f}')
su, sa = nul('step'), nul('adj'); print(f'the ordinary pairs\' DARK STEP: {len(su)}; sd {su.std():.3f} as it is, {sa.std():.3f} adjusted; 95th percentile {np.percentile(su, 95):+.3f} and {np.percentile(sa, 95):+.3f}; largest {su[-1]:+.3f} and {sa[-1]:+.3f}; the change in high cloud over the dark meters between ordinary evenings: sd {np.std([F[k]["dhc"] for k in O]):.2f}')
R = {}
for tag, d, name, words in EVENTS:
    f = F.get((name, day(d)))
    if not f: print(f'{tag}. {words}: fewer than 8 dark meters with both evenings and cloud for both'); R[tag] = None; continue
    R[tag] = (f, above(f['step'], su), above(f['step'], nul('step', name)), above(f['adj'], sa), above(f['adj'], nul('adj', name)), len(su), len(nul('step', name)))
    print(f'{tag}. {words}, against the evening before: DARK STEP {f["step"]:+.3f} ({f["n"]} meters, {f["up"]} brighter; ordinary pairs above it {R[tag][1]} of {len(su)}, of its own months {R[tag][2]} of {R[tag][6]}); high cloud over the meters {f["hb"]:.2f} on the evening before and {f["hx"]:.2f} on the night (change {f["dhc"]:+.2f}); ADJUSTED {f["adj"]:+.3f} (above it {R[tag][3]} of {len(sa)}, of its own months {R[tag][4]} of {R[tag][6]})')
print('THE LINES')
print(f'   K1 the slope is above nought and so is its whole range ({b:+.3f}; {lo:+.3f} to {hi:+.3f}): {V(b > 0 and lo > 0)}')
print(f'   K2 the slope lies between +0.05 and +0.50 ({b:+.3f}): {V(0.05 <= b <= 0.50)}')
print(f'   K3 allowing for cloud tightens the yardstick by a twentieth or more (sd {su.std():.3f} to {sa.std():.3f}): {V(sa.std() <= 0.95 * su.std())}')
q = R.get('Q'); ok = lambda r, i, j: r[i] <= r[5] / 20.0 and r[j] <= r[6] / 20.0
print('   K4 7 May 2024: allowing for cloud takes away half its step or more: ' + (V(q[0]['adj'] <= 0.5 * q[0]['step'], q[0]['step'] <= 0) + f' ({q[0]["step"]:+.3f} as it is, {q[0]["adj"]:+.3f} adjusted)' if q else 'VOID'))
m = R.get('May'); print('   K5 May 2024\'s storm night, adjusted, above every ordinary pair: ' + (V(m[3] == 0) + f' ({m[0]["adj"]:+.3f}; {m[3]} above)' if m else 'VOID'))
res = {}
def at(tag, name, d, bb):
    """the line's verdict with the slope set to bb: (adjusted step, held?)"""
    adj = lambda rows: float(np.median(np.array([q[1] for q in rows]) - bb * np.array([q[3] for q in rows]))); v = adj(ROWS[(name, day(d))]); allp = np.array([adj(ROWS[k]) for k in O]); own = np.array([adj(ROWS[k]) for k in O if k[0] == name])
    return v, bool((allp > v).sum() <= len(allp) / 20.0 and (own > v).sum() <= len(own) / 20.0)
EV = {e[0]: e for e in EVENTS}
for tag, lab in (('Oct', 'K6 October 2024'), ('Jan', 'K7 January 2026'), ('Mar', 'K8 March 2023'), ('Apr', 'K9 April 2023')):
    if trial: continue
    r = R.get(tag); res[tag] = None if not r else ok(r, 3, 4)
    if not r: print(f'   {lab}, adjusted: no more than 1 in 20 ordinary pairs above: VOID'); continue
    un = ok(r, 1, 2); e0 = at(tag, EV[tag][2], EV[tag][1], lo); e1 = at(tag, EV[tag][2], EV[tag][1], hi); same = (un == res[tag] == e0[1] == e1[1])
    print(f'   {lab}, adjusted: no more than 1 in 20 ordinary pairs above: ' + V(res[tag]) + f' ({r[0]["adj"]:+.3f}; {r[3]} of {r[5]}; of its own months {r[4]} of {r[6]}); without the adjustment {V(un)} ({r[0]["step"]:+.3f}); at the ends of the slope\'s range {V(e0[1])} ({e0[0]:+.3f}) and {V(e1[1])} ({e1[0]:+.3f})' + ('' if same else '; RESTS ON THE CLOUD ALLOWED FOR'))
if not trial:
    v = [res[t] for t in ('Oct', 'Jan', 'Mar')]; print(f'   K10 at least one of K6, K7, K8 holds: {V(any(x for x in v if x is not None), all(x is None for x in v))}')
    st = [(t, R[t][0]) for t in ('May', 'Oct', 'Jan', 'Mar', 'Apr') if R.get(t)]; print(f'   K11 for every storm night the adjustment is 0.05 magnitude or less ({"; ".join(f"{t} {f['adj'] - f['step']:+.3f}" for t, f in st)}): {V(all(abs(f["adj"] - f["step"]) <= 0.05 for t, f in st), not st)}')
