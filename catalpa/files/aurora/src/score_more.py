# The scoring of the follow-up sheet: three more great storm nights (and two evenings after storms) in the sky meters.
#   score_more.py            the sealed run: needs out/night2_2023-03, 2023-04, 2025-11, 2026-01 beside the six months of 2024
#   score_more.py dry        a dry run on the two storm nights of 2024 that have been seen and on two ordinary evenings
# The measures are step.py's: a meter's STEP is its brightness on the later evening less the earlier one at the bins
# both have (no reference nights); the group's figure is the middle over its meters.
#   DARK STEP   European meters of level 20.5 or darker (8 or more)
#   NORTH STEP  European meters of level 19 or darker at 46 N and beyond (8 or more)
#   IRSTEP      the dark group's change in the infrared reading (6 or more), degrees, + warmer on the later evening
#   RANKL       among the dark meters, the rank agreement with latitude of the step as light
#   PEAK STEP   European meters of level 19 or darker (8 or more), only the bins of ONE HOUR (6 bins or more a meter):
#               the hour that begins at the half hour of the largest Hp30 among the hours for which there is a figure
#               (if two are equal, the earlier)
# ORDINARY pairs: every evening from the earlier to the later has its largest Kp (18 to 06 UTC) under 5, none of them
# is one of the sheet's evenings, and no evening from two before the earlier one on had a largest Kp of 7 or more (so
# that the nights after a storm are in no ordinary pair). They are pooled over all the months loaded; for PEAK STEP they are the ordinary pairs' figures for the same clock hour.
# "No more than 1 in 20 above" means: the ordinary pairs above the figure number no more than a twentieth of them, BOTH among all the
# ordinary pairs pooled AND among the ordinary pairs of the night's own months (the months loaded with it): a month wilder than the
# rest must not be judged by the rest.
# PEAK STEP is ranked against hours of its own kind: if its hour is the FIRST (or the LAST) of the hours for which the night has a
# figure, against the ordinary pairs' own first (or last) hours; otherwise against the ordinary pairs in the same clock hour where
# that hour is neither their first nor their last. (The edges of a night are wilder than its middle.)
# Prints by group only (no meter, no place).
import sys, datetime as dt
import numpy as np
sys.path.insert(0, '/home/agent1/aurora/src'); import net2 as N2, step as ST
K = ST.kp_by_night(); HP = ST.hp30(); day = lambda s: (dt.date.fromisoformat(s) - ST.E20).days; iso = lambda n: (ST.E20 + dt.timedelta(days=int(n))).isoformat()
LOADS = {'spring 2023': ['2023-03', '2023-04'], 'November 2025': ['2025-11'], 'January 2026': ['2026-01'], 'spring 2024': ['2024-04', '2024-05', '2024-06'], 'autumn 2024': ['2024-09', '2024-10', '2024-11']}
EVENTS = [('A', '2023-03-23', 1, 'spring 2023', 'the storm night of 23 March 2023'), ('B', '2023-04-23', 1, 'spring 2023', 'the storm night of 23 April 2023'), ('C', '2026-01-19', 1, 'January 2026', 'the storm night of 19 January 2026'),
          ('N', '2026-01-20', 2, 'January 2026', 'the night after January\'s storm, against the evening before the storm'), ('D', '2025-11-12', 1, 'November 2025', 'the evening after the storm of 12 November 2025, against the evening before it')]
if 'dry' in sys.argv:
    LOADS = {k: v for k, v in LOADS.items() if '2024' in k}
    EVENTS = [('A', '2024-05-10', 1, 'spring 2024', 'DRY RUN: the storm night of 10 May 2024'), ('B', '2024-10-10', 1, 'autumn 2024', 'DRY RUN: the storm night of 10 October 2024'), ('C', '2024-06-03', 1, 'spring 2024', 'DRY RUN: an ordinary evening, 3 June 2024'),
              ('N', '2024-05-11', 2, 'spring 2024', 'DRY RUN: the night after May\'s storm, against the evening before the storm'), ('D', '2024-11-05', 1, 'autumn 2024', 'DRY RUN: an ordinary evening, 5 November 2024')]
ev_nights = {day(d) for _, d, _, _, _ in EVENTS}
L = {}
for name, months in LOADS.items():
    D, P = N2.load(months, moon=-5.0); lev = ST.levels(D, K); nights = sorted({int(x) for un, A, C in D.values() for x in un}); L[name] = (D, P, lev, nights)
eu19 = lambda P, lev, u: 36 <= P[u][0] < 52 and -12 <= P[u][1] <= 25 and lev[u] >= 19
def ordinary(x, lag): return all(K.get(x - d, 9) < 5 for d in range(lag + 1)) and not any((x - d) in ev_nights for d in range(lag + 1)) and not any(K.get(x - d, 0) >= 7 for d in range(lag + 3))
def hourfig(name, x, lag, h0):
    D, P, lev, nights = L[name]; r = [q for q in ST.meter_steps(D, lev, x, lag, hour=h0) if eu19(P, lev, q[0])]
    return (float(np.median([q[1] for q in r])), len(r), sum(q[1] > 0 for q in r)) if len(r) >= 8 else (float('nan'), len(r), 0)
HW = {}
def hours_with(name, y, lag):
    """the hours (beginning on the half hours from 18.0 to 29.0) for which the pair has a figure, in order of the clock: [(hour, figure)]"""
    if (name, y, lag) not in HW: HW[(name, y, lag)] = [(h / 2.0, q) for h in range(36, 59) for q in [hourfig(name, y, lag, h / 2.0)] if np.isfinite(q[0])]
    return HW[(name, y, lag)]
G = {}; NULL = {}
for lag in (1, 2):
    for name, (D, P, lev, nights) in L.items():
        for x in nights:
            f = ST.group(ST.meter_steps(D, lev, x, lag), lev, P)
            if f['nn'] < 8: f['NORTH'] = float('nan')
            G[(name, x, lag)] = f
    for key in ('STEP', 'NORTH', 'IRSTEP', 'RANKL'):
        NULL[(key, lag)] = np.sort(np.array([f[key] for (name, x, l), f in G.items() if l == lag and ordinary(x, lag) and np.isfinite(f[key])]))
        for nm in L: NULL[(key, lag, nm)] = np.sort(np.array([f[key] for (name, x, l), f in G.items() if l == lag and name == nm and ordinary(x, lag) and np.isfinite(f[key])]))
above = lambda v, nl: int((nl > v).sum()); V = lambda ok, void=False: 'VOID' if void else ('HELD' if ok else 'FAILED'); fin = np.isfinite
print('THE ORDINARY PAIRS, pooled over ' + ', '.join(L) + ' (how many; middle; sd; 5th percentile; 95th; largest):')
for lag in (1, 2):
    for key in ('STEP', 'NORTH', 'IRSTEP', 'RANKL'):
        v = NULL[(key, lag)]; print(f'   {lag} night(s) apart, {key}: {len(v)}; {np.median(v):+.3f}; {v.std():.3f}; {np.percentile(v, 5):+.3f}; {np.percentile(v, 95):+.3f}; {v[-1]:+.3f}')
R = {}
for tag, d, lag, name, words in EVENTS:
    x = day(d); f = G.get((name, x, lag)); D, P, lev, nights = L[name]
    print(f'\n{tag}. {words} (evening of {d}, largest Kp {K.get(x, float("nan")):.2f}; against the evening of {iso(x - lag)}, largest Kp {K.get(x - lag, float("nan")):.2f})')
    if f is None: print('   no meter has both evenings'); R[tag] = None; continue
    s1 = NULL[('STEP', lag)]; n1 = NULL[('NORTH', lag)]; i1 = NULL[('IRSTEP', lag)]; r1 = NULL[('RANKL', lag)]; so = NULL[('STEP', lag, name)]; no = NULL[('NORTH', lag, name)]; ro = NULL[('RANKL', lag, name)]
    print(f'   DARK STEP {f["STEP"]:+.3f} ({f["nd"]} meters, {f["up"]} brighter); ordinary pairs above it: {above(f["STEP"], s1) if fin(f["STEP"]) else "-"} of {len(s1)}; of its own months: {above(f["STEP"], so) if fin(f["STEP"]) else "-"} of {len(so)}')
    print(f'   NORTH STEP {f["NORTH"]:+.3f} ({f["nn"]} meters, {f["nup"]} brighter); above it: {above(f["NORTH"], n1) if fin(f["NORTH"]) else "-"} of {len(n1)}; of its own months: {above(f["NORTH"], no) if fin(f["NORTH"]) else "-"} of {len(no)}')
    print(f'   IRSTEP {f["IRSTEP"]:+.2f} degrees ({f["ni"]} meters); the ordinary pairs\' 5th and 95th percentiles: {np.percentile(i1, 5):+.2f} and {np.percentile(i1, 95):+.2f}')
    print(f'   RANKL {f["RANKL"]:+.2f}; above it: {above(f["RANKL"], r1) if fin(f["RANKL"]) else "-"} of {len(r1)}; of its own months: {above(f["RANKL"], ro) if fin(f["RANKL"]) else "-"} of {len(ro)}')
    e = G.get((name, x - lag, 1)); q1 = NULL[('STEP', 1)]
    print('   (not scored) the earlier evening\'s own DARK STEP, against the evening before it: ' + (f'{e["STEP"]:+.3f} ({e["nd"]} meters); ordinary pairs above it {above(e["STEP"], q1)}, below it {int((q1 < e["STEP"]).sum())}, of {len(q1)}' if e and fin(e['STEP']) else 'no figure'))
    cand = []
    for h0, s in hours_with(name, x, lag): dd = dt.date.fromisoformat(d) + dt.timedelta(days=int(h0 // 24)); cand.append((HP.get((dd, h0 % 24), float('nan')), -h0, h0, s))
    pk = None
    if cand:
        hp, _, h0, s = max(cand, key=lambda c: (c[0], c[1])); pos = 'first' if h0 == min(c[2] for c in cand) else ('last' if h0 == max(c[2] for c in cand) else 'between')
        def like(names):
            v = []
            for nm in names:
                for y in L[nm][3]:
                    w = hours_with(nm, y, lag) if ordinary(y, lag) else []
                    if len(w) >= 3: v += [w[0][1][0]] if pos == 'first' else ([w[-1][1][0]] if pos == 'last' else [t[0] for q, t in w[1:-1] if q == h0])
            return np.sort(np.array(v))
        nl = like(L); nlo = like([name]); pk = (s[0], above(s[0], nl), len(nl), h0, above(s[0], nlo), len(nlo))
        kind = {'first': 'it is the first of them: ranked against the ordinary pairs\' own first hours', 'last': 'it is the last of them: ranked against the ordinary pairs\' own last hours', 'between': 'neither the first nor the last of them: ranked against the ordinary pairs in the same clock hour, where it is neither their first nor their last'}[pos]
        print(f'   PEAK STEP {s[0]:+.3f} ({s[1]} meters of level 19 or darker, {s[2]} brighter) in the hour from {h0 % 24:04.1f} h UTC (Hp30 {hp:.2f}, the largest among the {len(cand)} hours with a figure; {kind}); above it: {pk[1]} of {pk[2]}' + (f' (their 95th percentile {np.percentile(nl, 95):+.3f}, largest {nl[-1]:+.3f})' if len(nl) else '') + f'; of its own months: {pk[4]} of {pk[5]}')
        print('   hour by hour (start UTC: Hp30, meters, step): ' + ' '.join(f'{c[2] % 24:04.1f}:{c[0]:.1f},{c[3][1]},{c[3][0]:+.2f}' for c in sorted(cand, key=lambda c: c[2])))
    else: print('   PEAK STEP: no hour has 8 meters')
    R[tag] = (f, pk, s1, n1, i1, r1, so, no, ro)
print('\nTHE LINES')
few = lambda v, nl: above(v, nl) <= len(nl) / 20.0; both = lambda v, nl, own: few(v, nl) and few(v, own); res = {}
for tag in ('A', 'B', 'C'):
    if R[tag] is None:
        for k in '1234': print(f'   {tag}{k}: VOID (no meter has both evenings)'); res[tag + k] = None
        continue
    f, pk, s1, n1, i1, r1, so, no, ro = R[tag]
    res[tag + '1'] = None if not fin(f['STEP']) else both(f['STEP'], s1, so); print(f'   {tag}1 DARK STEP, no more than 1 in 20 ordinary pairs above ({f["STEP"]:+.3f}; {above(f["STEP"], s1) if fin(f["STEP"]) else "-"} of {len(s1)}; of its own months {above(f["STEP"], so) if fin(f["STEP"]) else "-"} of {len(so)}): {V(res[tag + "1"], res[tag + "1"] is None)}')
    res[tag + '2'] = None if pk is None else (pk[1] <= pk[2] / 20.0 and pk[4] <= pk[5] / 20.0); print(f'   {tag}2 PEAK STEP, no more than 1 in 20 ordinary pairs above in hours of its kind (' + (f'{pk[0]:+.3f}; {pk[1]} of {pk[2]}; of its own months {pk[4]} of {pk[5]}' if pk else 'no hour') + f'): {V(res[tag + "2"], res[tag + "2"] is None)}')
    res[tag + '3'] = None if not fin(f['NORTH']) else both(f['NORTH'], n1, no); print(f'   {tag}3 NORTH STEP, no more than 1 in 20 above ({f["NORTH"]:+.3f}; {above(f["NORTH"], n1) if fin(f["NORTH"]) else "-"} of {len(n1)}; of its own months {above(f["NORTH"], no) if fin(f["NORTH"]) else "-"} of {len(no)}): {V(res[tag + "3"], res[tag + "3"] is None)}')
    res[tag + '4'] = None if not fin(f['IRSTEP']) else bool(np.percentile(i1, 5) <= f['IRSTEP'] <= np.percentile(i1, 95)); print(f'   {tag}4 IRSTEP between the ordinary pairs\' 5th and 95th percentiles ({f["IRSTEP"]:+.2f} in {np.percentile(i1, 5):+.2f} to {np.percentile(i1, 95):+.2f}): {V(res[tag + "4"], res[tag + "4"] is None)}')
for tag, key, nm in (('N', 'STEP', 'N1 DARK STEP two nights apart'), ('D', 'STEP', 'D1 DARK STEP'), ('D', 'NORTH', 'D3 NORTH STEP')):
    if R[tag] is None: print(f'   {nm}: VOID (no meter has both evenings)'); continue
    f = R[tag][0]; nl = R[tag][2] if key == 'STEP' else R[tag][3]; own = R[tag][6] if key == 'STEP' else R[tag][7]; ok = None if not fin(f[key]) else both(f[key], nl, own); print(f'   {nm}, no more than 1 in 20 above ({f[key]:+.3f}; {above(f[key], nl) if fin(f[key]) else "-"} of {len(nl)}; of its own months {above(f[key], own) if fin(f[key]) else "-"} of {len(own)}): {V(ok, ok is None)}')
x1 = [res[t + k] for t in 'ABC' for k in '12']; x2 = [res[t + '3'] for t in 'ABC']
print(f'   X1 at least one of A1, B1, C1, A2, B2, C2 holds: {V(any(v for v in x1 if v is not None), all(v is None for v in x1))}')
print(f'   X2 at least one of A3, B3, C3 holds: {V(any(v for v in x2 if v is not None), all(v is None for v in x2))}')
rk = [(R[t][0]['RANKL'], R[t][5], R[t][8]) for t in 'ABC' if R[t] is not None and fin(R[t][0]['RANKL'])]; print(f'   X3 RANKL of at least one of A, B, C has no more than 1 in 20 above: {V(any(both(v, nl, own) for v, nl, own in rk), not rk)}')
st = [R[t][0]['STEP'] for t in 'ABC' if R[t] is not None and fin(R[t][0]['STEP'])]; OCT = 0.101; print(f'   X4 every DARK STEP of A, B and C is smaller than October 2024\'s (+{OCT:.3f}): {V(all(v < OCT for v in st), not st)}')
