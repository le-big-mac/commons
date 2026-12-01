# The scoring of the sheet on the storm of 10 to 11 October 2024 (and, with other arguments, a dry run on any night).
#   score_oct.py STORM AFTER spring=2024-04,2024-05,2024-06 autumn=2024-09,2024-10,2024-11 [plant=A[,G]] [profile]
# STORM and AFTER are evenings' dates (2024-10-10 2024-10-11). The measures are net2.py's, by its rule D:
#   reference nights = the QUIET nights (largest Kp from 18 to 06 UTC 3.33 or less) within TEN days either side, at the
#   same UTC bin, at least three; the Moon 5 degrees or more below the horizon; AFTER is never a reference night.
# Groups as on May's sheet: European meters 36 to 52 N, 12 W to 25 E; DARK = level 20.5 or darker, MIDDLING 19 to 20.5;
# NORTH and SOUTH = level 19 or darker at 42 N and beyond, and at 36 to 42 N; CONTROL = level 19 or darker, geomagnetic
# latitude under 30 degrees. The two seasons are loaded apart (a meter's level and place are its season's).
# ORDINARY nights: largest Kp under 7, and not STORM, AFTER or the two nights of May's storm (10 and 11 May 2024).
# LEFT OVER: DARK less a straight line on the dark group's infrared difference (IRD), the line fitted by least squares
# over the ordinary nights of both seasons.
# RANK IN LIGHT (for H4c): among the dark meters, the rank agreement with latitude of the ADDED LIGHT (the night's light less the
# reference nights' middle, as light, in units of a sky of 21.5 magnitudes) averaged over the bins from 00 to 03 UTC only (12 bins
# or more; 8 meters or more). A light that is the same at every meter at the same UTC leaves it exactly where it was.
# THE SAME FUNCTION (for H1c): every autumn night, the storm night too, reckoned again as the storm night must be: only the bins
# from 23 h UTC on, and reference nights BEFORE it only (the ten days before); the groups by the first reckoning's levels.
# plant=A[,G]: a made-up light is added on STORM to every meter before anything is reckoned: A times the light of a sky
# of 21.5 magnitudes at 40 N, G times as much more for each degree of latitude north of that (less to the south, never
# below nought). For dry runs only.
# Prints by group only (no meter, no place).
import sys, datetime as dt
import numpy as np
sys.path.insert(0, '/home/agent1/aurora/src'); import net2 as N2, common
arg = lambda k, d=None: next((a[len(k) + 1:] for a in sys.argv[1:] if a.startswith(k + '=')), d)
day = lambda s: (dt.date.fromisoformat(s) - N2.E20).days; iso = lambda n: (N2.E20 + dt.timedelta(days=int(n))).isoformat()
STORM, AFTER = [day(a) for a in sys.argv[1:] if a[:2] == '20' and '=' not in a][:2]; MAY = (1591, 1592)
RULE = dict(before=10, after=10, least=3, sidereal=False, noref=(AFTER, 1745)); MOON = -5.0; K = N2.kp_by_night()
plant = [float(x) for x in arg('plant', '').split(',') if x]
def load(months, planted):
    D, P = N2.load(months, moon=MOON)
    if planted and plant:
        A = plant[0]; G = plant[1] if len(plant) > 1 else 0.0
        for u, (un, MAG, IR) in D.items():
            i = np.nonzero(un == STORM)[0]
            if len(i): a = max(0.0, A * (1.0 + G * (P[u][0] - 40.0))); MAG[i[0]] = -2.5 * np.log10(10 ** (-0.4 * MAG[i[0]]) + a * 10 ** (-0.4 * 21.5))
    return D, P
def season(months, planted):
    D, P = load(months, planted)
    R, S = N2.meter_nights(D, K, RULE, series=True); F = N2.by_night(R, P); lev = {u: l for u, x, me, nb, l, ird in R}
    eu = lambda u: 36 <= P[u][0] < 52 and -12 <= P[u][1] <= 25 and lev[u] >= 19
    for n in F:
        pr = common.profile({k: v for k, v in S.items() if k[1] == n and eu(k[0])}, n); F[n]['SWING'] = float(pr[1].max() - pr[1].min()) if pr else float('nan'); F[n]['prof'] = pr
    row = {u: {int(x): i for i, x in enumerate(D[u][0])} for u in D}; L = {}
    for (u, x), (kb, ex) in S.items():
        q = (kb >= 288) & (kb < 324)          # the bins from 00 to 03 UTC
        if q.sum() >= 12 and lev[u] >= 20.5 and 36 <= P[u][0] < 52 and -12 <= P[u][1] <= 25:
            m = D[u][1][row[u][x], kb[q] + N2.KOFF]; L.setdefault(x, []).append((float(np.mean(10 ** (-0.4 * m) - 10 ** (-0.4 * (m + ex[q]))) / 10 ** (-0.4 * 21.5)), P[u][0]))
    for n in F:
        v = np.array(L.get(n, [])); F[n]['nl'] = len(v); F[n]['RANKL'] = float(np.corrcoef(N2.rank(v[:, 0]), N2.rank(v[:, 1]))[0, 1]) if len(v) >= 8 else float('nan')
    return F, R, P, lev
def handicap(months, planted, lev):
    D, P = load(months, planted)
    for u, (un, MAG, IR) in D.items(): MAG[:, :N2.KOFF + 276] = np.nan; IR[:, :N2.KOFF + 276] = np.nan          # only the bins from 23 h UTC on
    R = N2.meter_nights(D, K, dict(RULE, after=0)); return N2.by_night([(u, x, me, nb, lev[u], ird) for u, x, me, nb, l, ird in R if u in lev], P)
FS, RS, PS, LS = season(arg('spring').split(','), False); FA, RA, PA, LA = season(arg('autumn').split(','), True); FH = handicap(arg('autumn').split(','), True, LA)
ordinary = lambda n: K.get(n, 9) < 7 and n not in (STORM, AFTER, 1744, 1745) + MAY
OA = [n for n in FA if ordinary(n)]; OS = [n for n in FS if ordinary(n)]
fit = np.array([(F[n]['IRD'], F[n]['DARK']) for F, O in ((FS, OS), (FA, OA)) for n in O if np.isfinite(F[n]['IRD']) and np.isfinite(F[n]['DARK'])]); c = np.polyfit(fit[:, 0], fit[:, 1], 1)
for F in (FS, FA):
    for n in F: F[n]['LEFT'] = F[n]['DARK'] - float(np.polyval(c, F[n]['IRD']))
def null(key, pools):
    return np.array([F[n][key] for F, O in pools for n in O if np.isfinite(F[n][key])])
def place(v, nl):
    """how many ordinary nights are above the value"""
    return int((nl > v).sum()) if np.isfinite(v) else -1
AUT = ((FA, OA),); BOTH = ((FS, OS), (FA, OA))
print(f'storm night {iso(STORM)} (largest Kp {K.get(STORM, float("nan")):.2f}), night after {iso(AFTER)} (largest Kp {K.get(AFTER, float("nan")):.2f}); spring {arg("spring")}; autumn {arg("autumn")}' + (f'; A MADE-UP LIGHT IS PLANTED on the storm night: {plant}' if plant else ''))
print(f'ordinary nights: autumn {len(OA)}, spring {len(OS)}; the infrared line, fitted over {len(fit)} ordinary nights of both seasons: DARK = {c[1]:+.3f} {c[0]:+.4f} x IRD (agreement {np.corrcoef(fit[:, 0], fit[:, 1])[0, 1]:+.2f})')
print('THE ORDINARY NIGHTS (how many have the figure; middle; sd; smallest; third largest; second largest; largest):')
NL = {}
for key, pools, name in (('DARK', AUT, 'DARK, autumn'), ('LEFT', BOTH, 'LEFT OVER, both seasons'), ('LEFT', AUT, 'LEFT OVER, autumn alone'), ('DLM', AUT, 'DARK LESS MIDDLING, autumn'), ('NLS', AUT, 'NORTH LESS SOUTH, autumn'), ('RANK', AUT, 'RANK with latitude, autumn'), ('RANKL', AUT, 'RANK IN LIGHT on common hours, autumn'), ('SWING', AUT, 'SWING, autumn'), ('CONTROL', AUT, 'CONTROL, autumn'), ('IRD', AUT, 'IRD of the dark group, autumn')):
    v = np.sort(null(key, pools)); NL[name] = v
    print(f'   {name}: {len(v)}; {np.median(v):+.3f}; {v.std():.3f}; {v[0]:+.3f}; {v[-3]:+.3f}; {v[-2]:+.3f}; {v[-1]:+.3f}')
v = np.sort(np.array([FH[n]['DARK'] for n in OA if n in FH and np.isfinite(FH[n]['DARK'])])); NL['DARK by the same function, autumn'] = v
print(f'   DARK by the same function (bins from 23 h UTC on, reference nights before only), autumn: {len(v)}; {np.median(v):+.3f}; {v.std():.3f}; {v[0]:+.3f}; {v[-3]:+.3f}; {v[-2]:+.3f}; {v[-1]:+.3f}')
w = [n for n in OA if np.isfinite(FA[n]['IRD']) and FA[n]['IRD'] <= 1.0 and np.isfinite(FA[n]['DARK'])]
print(f'   (not scored) autumn ordinary nights whose IRD is +1.0 degree or less: {len(w)}; their largest DARK {max(FA[n]["DARK"] for n in w):+.3f}')
for n, nm in ((STORM, 'THE STORM NIGHT'), (AFTER, 'THE NIGHT AFTER')):
    f = FA.get(n)
    if f is None: print(f'{nm}: no meter scored'); continue
    print(f'{nm}, the evening of {iso(n)}:')
    print(f'   DARK {f["DARK"]:+.3f} ({f["nd"]} meters; quartiles {f["q1"]:+.3f} to {f["q3"]:+.3f}; {100 * f["up"]:.0f} in 100 at +0.10 or more); ordinary autumn nights above it: {place(f["DARK"], NL["DARK, autumn"])} of {len(NL["DARK, autumn"])}')
    print(f'   IRD {f["IRD"]:+.2f} degrees ({f["ni"]} meters); LEFT OVER {f["LEFT"]:+.3f}; ordinary nights above it: {place(f["LEFT"], NL["LEFT OVER, both seasons"])} of {len(NL["LEFT OVER, both seasons"])} (both seasons), {place(f["LEFT"], NL["LEFT OVER, autumn alone"])} of {len(NL["LEFT OVER, autumn alone"])} (autumn alone)')
    print(f'   MIDDLING {f["MIDDLING"]:+.3f} ({f["nm"]}); DARK LESS MIDDLING {f["DLM"]:+.3f}; above it: {place(f["DLM"], NL["DARK LESS MIDDLING, autumn"])} of {len(NL["DARK LESS MIDDLING, autumn"])}')
    print(f'   NORTH {f["NORTH"]:+.3f} ({f["nn"]}), SOUTH {f["SOUTH"]:+.3f} ({f["ns"]}); NORTH LESS SOUTH {f["NLS"]:+.3f}; above it: {place(f["NLS"], NL["NORTH LESS SOUTH, autumn"])} of {len(NL["NORTH LESS SOUTH, autumn"])}')
    print(f'   RANK of MEAN with latitude among the dark meters {f["RANK"]:+.2f}; above it: {place(f["RANK"], NL["RANK with latitude, autumn"])} of {len(NL["RANK with latitude, autumn"])}')
    print(f'   RANK IN LIGHT on common hours {f["RANKL"]:+.2f} ({f["nl"]} meters); above it: {place(f["RANKL"], NL["RANK IN LIGHT on common hours, autumn"])} of {len(NL["RANK IN LIGHT on common hours, autumn"])}')
    h = FH.get(n); print('   DARK by the same function: ' + (f'{h["DARK"]:+.3f} ({h["nd"]} meters); above it: {place(h["DARK"], NL["DARK by the same function, autumn"])} of {len(NL["DARK by the same function, autumn"])}' if h else 'no meter scored'))
    print(f'   SWING {f["SWING"]:.3f}; above it: {place(f["SWING"], NL["SWING, autumn"])} of {len(NL["SWING, autumn"])}' + (f' (the profile is highest at {(f["prof"][0][int(np.argmax(f["prof"][1]))] * 5 / 60.0) % 24:.2f} h UTC, lowest at {(f["prof"][0][int(np.argmin(f["prof"][1]))] * 5 / 60.0) % 24:.2f} h; {f["prof"][3]} meters)' if f['prof'] else ''))
    print(f'   CONTROL {f["CONTROL"]:+.3f} ({f["nc"]}); its ordinary autumn nights run from {NL["CONTROL, autumn"][0]:+.3f} to {NL["CONTROL, autumn"][-1]:+.3f}; above it: {place(f["CONTROL"], NL["CONTROL, autumn"])} of {len(NL["CONTROL, autumn"])}')
    rows = [r for r in RA if r[1] == n]; eu = lambda u: 36 <= PA[u][0] < 52 and -12 <= PA[u][1] <= 25
    print('   dark meters by latitude: ' + '; '.join(f'{a} to {a + 4} N: ' + (f'{np.median(v):+.3f} ({len(v)})' if len(v) >= 3 else f'({len(v)} meters: no figure)') for a in range(36, 52, 4) for v in [[me for u, x, me, nb, lev, ird in rows if eu(u) and lev >= 20.5 and a <= PA[u][0] < a + 4]]))
    if 'profile' in sys.argv and f['prof']: pr = f['prof']; print('   the profile (UTC hour: change from the night\'s own mean, + brighter; meters): ' + ' '.join(f'{(x * 5 / 60.0) % 24:05.2f}:{y:+.3f}({int(k)})' for x, y, k in list(zip(pr[0], pr[1], pr[2]))[::3]))
fm = FS.get(MAY[0])
if fm: print(f'MAY\'S STORM NIGHT BY THIS RULE (seen and scored before; for the comparison only): DARK {fm["DARK"]:+.3f} ({fm["nd"]}), IRD {fm["IRD"]:+.2f}, LEFT OVER {fm["LEFT"]:+.3f}, NORTH LESS SOUTH {fm["NLS"]:+.3f}, RANK {fm["RANK"]:+.2f}, SWING {fm["SWING"]:.3f}, CONTROL {fm["CONTROL"]:+.3f}')
# the lines
s, a = FA.get(STORM), FA.get(AFTER); V = lambda ok, void=False: 'VOID' if void else ('HELD' if ok else 'FAILED'); nan = float('nan')
if s:
    vd = not np.isfinite(s['DARK']); d = NL['DARK, autumn']
    print('THE LINES')
    print(f'   H1  DARK above every ordinary autumn night ({s["DARK"]:+.3f} against {d[-1]:+.3f}): {V(s["DARK"] > d[-1], vd)}')
    print(f'   H1b no more than two ordinary autumn nights above DARK ({place(s["DARK"], d)} above): {V(place(s["DARK"], d) <= 2, vd)}')
    h = FH.get(STORM); hd = NL['DARK by the same function, autumn']; vh = h is None or not np.isfinite(h['DARK'])
    print(f'   H1c by the same function, DARK above every ordinary autumn night ({nan if vh else h["DARK"]:+.3f} against {hd[-1]:+.3f}; {len(hd)} nights): {V((not vh) and h["DARK"] > hd[-1], vh)}')
    l = NL['LEFT OVER, both seasons']; vl = not np.isfinite(s['LEFT'])
    print(f'   H2  LEFT OVER above every ordinary night of both seasons ({s["LEFT"]:+.3f} against {l[-1]:+.3f}): {V(s["LEFT"] > l[-1], vl)}')
    ir = NL['IRD of the dark group, autumn']; print(f'   H2b the sky was not warm: three or more ordinary autumn nights have a larger IRD ({s["IRD"]:+.2f}; {place(s["IRD"], ir)} of {len(ir)} above): {V(place(s["IRD"], ir) >= 3, not np.isfinite(s["IRD"]))}')
    print(f'   H3  NORTH LESS SOUTH positive ({s["NLS"]:+.3f}): {V(s["NLS"] > 0, not np.isfinite(s["NLS"]))}')
    print(f'   H3b no more than two ordinary autumn nights above it ({place(s["NLS"], NL["NORTH LESS SOUTH, autumn"])} above): {V(place(s["NLS"], NL["NORTH LESS SOUTH, autumn"]) <= 2, not np.isfinite(s["NLS"]))}')
    print(f'   H4  RANK positive ({s["RANK"]:+.2f}): {V(s["RANK"] > 0, not np.isfinite(s["RANK"]))}')
    print(f'   H4b no more than two ordinary autumn nights above it ({place(s["RANK"], NL["RANK with latitude, autumn"])} above): {V(place(s["RANK"], NL["RANK with latitude, autumn"]) <= 2, not np.isfinite(s["RANK"]))}')
    rl = NL['RANK IN LIGHT on common hours, autumn']; print(f'   H4c RANK IN LIGHT on common hours: no more than two ordinary autumn nights above it ({s["RANKL"]:+.2f}; {place(s["RANKL"], rl)} of {len(rl)} above): {V(place(s["RANKL"], rl) <= 2, not np.isfinite(s["RANKL"]))}')
    print(f'   H5  DARK LESS MIDDLING above every ordinary autumn night ({s["DLM"]:+.3f} against {NL["DARK LESS MIDDLING, autumn"][-1]:+.3f}): {V(s["DLM"] > NL["DARK LESS MIDDLING, autumn"][-1], not np.isfinite(s["DLM"]))}')
    print(f'   H6  SWING above every ordinary autumn night ({s["SWING"]:.3f} against {NL["SWING, autumn"][-1]:.3f}): {V(s["SWING"] > NL["SWING, autumn"][-1], not np.isfinite(s["SWING"]))}')
    print(f'   H7  DARK between +0.10 and +0.60: {V(0.10 <= s["DARK"] <= 0.60, vd)}')
    print(f'   H8  DARK smaller than May\'s by this rule ({s["DARK"]:+.3f} against {fm["DARK"] if fm else nan:+.3f}): {V(fm is not None and s["DARK"] < fm["DARK"], vd or fm is None)}')
    cn = NL['CONTROL, autumn']; print(f'   H9  CONTROL within the range of its ordinary autumn nights ({s["CONTROL"]:+.3f} in {cn[0]:+.3f} to {cn[-1]:+.3f}): {V(cn[0] <= s["CONTROL"] <= cn[-1], not np.isfinite(s["CONTROL"]))}')
    if a: print(f'   H10 the night after is ordinary: three or more ordinary autumn nights above its DARK ({place(a["DARK"], d)} above): {V(place(a["DARK"], d) >= 3, not np.isfinite(a["DARK"]))}')
    else: print('   H10 the night after: VOID (no meter scored)')
else:
    print('THE LINES\n   no meter was scored on the storm night: H1 to H9 are VOID (H1b, H1c, H2b, H3b, H4b and H4c with them)'); d = NL['DARK, autumn']
    if a: print(f'   H10 the night after is ordinary: three or more ordinary autumn nights above its DARK ({place(a["DARK"], d)} above): {V(place(a["DARK"], d) >= 3, not np.isfinite(a["DARK"]))}')
    else: print('   H10 the night after: VOID (no meter scored)')
