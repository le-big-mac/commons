#!/usr/bin/env python3
# Could the table alone have shown a step in the declinations?  The search as mended after its readers (the first draft's program is stepsearch.py).
#   stepsearch2.py dry KIND N SEED SIGRA SIGDEC   made-up planets; KIND: gauss | t | wander | halfwander | bend | plant | plantany
#   stepsearch2.py summ NAME                      the summary of a saved run again (THR=a,b gives what follows a T of a or more, of b or more)
#   stepsearch2.py mock SEED                      the path of "real", tried on a made-up table written into the real table's rows (a step planted)
#   stepsearch2.py real                           Piazzi's table. NOT RUN before the sheet is locked.
# A smooth bend in the errors is swallowed by the orbit; a STEP is not smooth, and the jumps at its edges stay in what the fit leaves over.
# Using nothing but the table:
#   1. the plain least-squares orbit (fit.py: weights of 4.4 sec in RA on the sky and 1.5 in Dec), what it leaves over, and its slopes there;
#   2. the NARROW family: every set of nights made of ONE or TWO runs of consecutive nights among the nineteen whose declination enters (each
#      run at least two nights, at least two nights outside; 3,213 sets, the first 168 single runs). For each: by how much the sum of squares
#      would fall if the declinations of the set were all shifted by one free amount (to first order: the part of the set's pattern that the
#      orbit cannot take up, laid against the leftovers). T = the largest fall / ((the sum - that fall) / 31). T1 = the same over single runs.
#      T0 = the same over the eighteen sets "the nights before a date" (one change; the family one would fix before any look).
#   3. TA: the same narrow search made on the nineteen RIGHT ASCENSIONS that enter (a control: no step is claimed there).
#   4. the WIDE family, fixed by a rule that owes nothing to the answer: one, two or three runs, single nights allowed, at least one night
#      outside, in declination AND in right ascension (43,794 sets in each). TW = the largest fall of all / ((the sum - that fall) / 31).
#   5. rival smooth shapes in declination, one free amount each: a slope, a curve and a cubic in time; their falls singly and all three together.
#   6. the orbit fitted again twice: with the best narrow set's amount taken off that set, and with it added to the other nights instead.
# KINDS of made-up planet (all like the printed path, observed at Piazzi's instants; SIGRA and SIGDEC are the sizes of the errors, sec):
#   gauss      independent normal errors, no step
#   t          independent errors with heavy tails (Student's t of 3 times the size), no step
#   wander     RA independent normal; ALL of the declination's error wanders slowly (its link from night to night falls to 1/e in five days); no step
#   halfwander the same with half of the declination's variance wandering and half independent; no step
#   bend       independent normal errors plus a smooth bend in declination, a parabola whose ends stand 3.68 sec above its middle; no step
#   plant      independent normal errors and a step of 4.56 sec on the six nights 1, 2, 3 January and 2, 5, 8 February
#   plantany   independent normal errors and a step of 4.56 sec on a set drawn at random from the narrow family
import os, sys, math, itertools
sys.path.insert(0, os.path.expanduser('~/ceres/src')); mode = sys.argv[1]; ARGS = sys.argv[2:]; sys.argv = sys.argv[:1]
import numpy as np, astro as A, obs, fit as Fm, dry as D
from multiprocessing import Pool
O, CT, T0, T7 = D.O, D.CT, D.T0, D.T7; UA = np.array([o['mark'] != '::' for o in O]); UD = np.array([not o['est'] for o in O])
ND = [i for i in range(len(O)) if UD[i]]; NA = [i for i in range(len(O)) if UA[i]]; NN = 19; assert len(ND) == NN and len(NA) == NN          # the nights that enter, in order of time
SIX = ('01-01', '01-02', '01-03', '02-02', '02-05', '02-08'); HIGH = np.array([O[i]['date'][5:] in SIX for i in ND]); assert HIGH.sum() == 6
TT = np.array([o['t'] for o in O]); UU = (TT - (TT[0] + TT[-1]) / 2) / ((TT[-1] - TT[0]) / 2)          # time, from -1 at the first row to +1 at the last
def narrow():
    out = []; runs = [(a, b) for a in range(NN) for b in range(a + 1, NN)]
    for a, b in runs:
        if NN - (b - a + 1) >= 2: out.append(tuple(range(a, b + 1)))
    one = len(out)
    for a, b in runs:
        for c, d in runs:
            if c >= b + 2 and NN - (b - a + 1) - (d - c + 1) >= 2: out.append(tuple(range(a, b + 1)) + tuple(range(c, d + 1)))
    return out, one
def wide():
    out = []
    for k in (1, 2, 3):
        for cut in itertools.combinations(range(NN + 1), 2 * k):
            S = tuple(j for q in range(k) for j in range(cut[2 * q], cut[2 * q + 1]))
            if len(S) < NN: out.append(S)
    return out
def indic(sets):
    I = np.zeros((NN, len(sets)))
    for n, S in enumerate(sets): I[list(S), n] = 1.0
    return I
SN, ONE = narrow(); SW = wide(); S0 = [tuple(range(k)) for k in range(1, NN)]; IN = indic(SN); IW = indic(SW); I0 = indic(S0); assert (len(SN), ONE, len(SW), len(S0)) == (3213, 168, 43794, 18)
def best(g, G, I):
    """the largest first-order fall over the sets whose indicators are the columns of I: (fall, index, amount)"""
    num = g @ I; den = np.einsum('ij,ij->j', I, G @ I); ok = den > 1e-9; fall = np.where(ok, num * num / np.where(ok, den, 1.0), -1.0); n = int(np.argmax(fall)); return float(fall[n]), n, float(num[n] / den[n])
def differ(S, mask):
    """how many of the nineteen nights stand on the wrong side when the set S is laid against the nights of mask (or against the others)"""
    w = sum(1 for j in range(NN) if (j in S) != bool(mask[j])); return min(w, NN - w)
def truth_split(e):
    """the narrow set that best splits the true errors e of the nineteen declinations into a high heap and a low one (largest sum of squares between)"""
    s = (e - e.mean()) @ IN; n = IN.sum(0); return SN[int(np.argmax(s * s * NN / (n * (NN - n))))]
def search(M, refit=True):
    F = Fm.fit(M); P = F['P']; x = F['x']; r = P.res(x); J = np.empty((len(r), 6))
    for k in range(6):
        d = np.zeros(6); d[k] = Fm.STEPS6[k]; J[:, k] = (P.res(x + d) - P.res(x - d)) / (2 * Fm.STEPS6[k])
    Q, _ = np.linalg.qr(J); rp = r - Q @ (Q.T @ r); rowA = {}; rowD = {}; k = 0
    for i, (wa, wd) in enumerate(P.w):
        if wa > 0: rowA[i] = (k, wa); k += 1
        if wd > 0: rowD[i] = (k, wd); k += 1
    assert k == len(r) == 2 * NN; chi = float(r @ r); dof = len(r) - 6; out = dict(F=F, chi=chi, dof=dof)
    raw = P.raw(x); out['left_ra'] = math.sqrt(sum(raw[i][0] ** 2 for i in NA) / NN); out['left_dec'] = math.sqrt(sum(raw[i][1] ** 2 for i in ND) / NN)
    def columns(rows, nights):
        C = np.zeros((len(r), NN))
        for j, i in enumerate(nights): C[rows[i][0], j] = rows[i][1]
        Cp = C - Q @ (Q.T @ C); return C, Cp.T @ Cp, Cp.T @ rp
    CD, GD, gD = columns(rowD, ND); CA, GA, gA = columns(rowA, NA); tee = lambda fall: fall / ((chi - fall) / (dof - 1))
    f, n, a = best(gD, GD, IN); out.update(T=tee(f), S=SN[n], amount=a, fall=f); f1, n1, a1 = best(gD, GD, IN[:, :ONE]); out.update(T1=tee(f1), S1=SN[n1], amount1=a1)
    f0, n0, a0 = best(gD, GD, I0); out.update(T0=tee(f0), S0=S0[n0], amount0=a0)
    fa, na, aa = best(gA, GA, IN); out.update(TA=tee(fa), SA=SN[na], amountA=aa)
    fw, nw, aw = best(gD, GD, IW); fx, nx, ax = best(gA, GA, IW)
    if fw >= fx: out.update(TW=tee(fw), SW=SW[nw], amountW=aw, coordW='Dec', fallW=fw)
    else: out.update(TW=tee(fx), SW=SW[nx], amountW=ax, coordW='RA', fallW=fx)
    out.update(TWD=tee(fw), TWA=tee(fx)); cd = sum(float(r[rowD[i][0]]) ** 2 for i in ND); out['Tdec'] = f / ((cd - f) / (NN - 4)) if cd > f else float('inf')          # only the declinations' leftovers beneath
    # the six nights themselves: their first-order fall and amount (a check on what was seen before)
    h = HIGH.astype(float); num = float(gD @ h); den = float(h @ GD @ h); out.update(fall6=num * num / den, amount6=num / den, num6=num, den6=den)
    # rival smooth shapes in declination, and how much of a shift of every declination alike the orbit cannot take up
    u = UU[ND]; Pm = CD @ np.stack([u, u * u, u ** 3, np.ones(NN)], axis=1); Pp = Pm - Q @ (Q.T @ Pm); Gs = Pp.T @ Pp; gs = Pp.T @ rp
    out['smooth1'] = [float(gs[i] ** 2 / Gs[i, i]) if Gs[i, i] > 1e-9 else 0.0 for i in range(3)]; out['smooth3'] = float(gs[:3] @ (np.linalg.pinv(Gs[:3, :3], rcond=1e-8) @ gs[:3]))
    out['shift_left'] = float(Gs[3, 3] / (Pm[:, 3] @ Pm[:, 3]))
    if refit:
        M2 = [dict(m) for m in M]; M3 = [dict(m) for m in M]
        for j in range(NN):
            if j in out['S']: M2[ND[j]]['dec'] -= out['amount'] / 3600.0
            else: M3[ND[j]]['dec'] += out['amount'] / 3600.0
        out['F2'] = Fm.fit(M2, x0=x); out['F3'] = Fm.fit(M3, x0=x)
    return out
COLS = 'T amount fall nights_in_set wrong_planted plain_dec7 again_dec7 again_other_dec7 chi2 chi2_again T1 wrong_planted_one TA TW wide_in_RA wide_nights wrong_planted_wide smooth3 smooth1_best shift_left wrong_truth_split Tdec T0 left_ra left_dec'.split()
def wander(rng, n, share):
    z = rng.standard_normal(n); w = rng.standard_normal(n)
    for i in range(1, n): rho = math.exp(-(TT[i] - TT[i - 1]) / 5.0); w[i] = rho * w[i - 1] + math.sqrt(1 - rho * rho) * w[i]
    return math.sqrt(share) * w + math.sqrt(1 - share) * z
def one(args):
    k, seed, kind, sra, sdec = args; rng = np.random.default_rng([seed, k])
    while True:
        x1 = D.draw(rng)
        if x1 is not None and D.like(x1): break
    r, v = A.kepler(tuple(x1[:3]), tuple(x1[3:]), T0 - CT[0].t); xt = np.array(r + v); n = len(O)
    if kind == 't': za = rng.standard_t(3, n); zd = rng.standard_t(3, n)
    else: za = rng.standard_normal(n); zd = rng.standard_normal(n)
    if kind == 'wander': zd = wander(rng, n, 1.0)
    if kind == 'halfwander': zd = wander(rng, n, 0.5)
    ea = za * sra; ed = zd * sdec; planted = HIGH
    if kind == 'bend': ed = ed + 3.68 * UU * UU
    if kind == 'plantany': Sp = SN[int(rng.integers(len(SN)))]; planted = np.array([j in Sp for j in range(NN)])
    if kind in ('plant', 'plantany'): ed[np.array(ND)[planted]] += 4.56
    tr = [Fm.apparent(xt, T0, c) for c in CT]; at, dt = Fm.astrometric(xt, T0, T7)
    M = [dict(t=o['t'], ra=a + x / 3600 / math.cos(math.radians(d)), dec=d + y / 3600, use_ra=bool(p), use_dec=bool(q)) for o, (a, d), x, y, p, q in zip(O, tr, ea, ed, UA, UD)]
    R = search(M); F = R['F']; a1, d1 = Fm.astrometric(F['x'], F['t0'], T7)
    p2 = A.sep(at, dt, *Fm.astrometric(R['F2']['x'], R['F2']['t0'], T7)); p3 = A.sep(at, dt, *Fm.astrometric(R['F3']['x'], R['F3']['t0'], T7))
    return [R['T'], R['amount'], R['fall'], len(R['S']), differ(R['S'], planted), A.sep(at, dt, a1, d1), p2, p3, R['chi'], R['F2']['chi2'], R['T1'], differ(R['S1'], planted), R['TA'], R['TW'], float(R['coordW'] == 'RA'), len(R['SW']),
            differ(R['SW'], planted) if R['coordW'] == 'Dec' else 99, R['smooth3'], max(R['smooth1']), R['shift_left'], differ(R['S'], [j in truth_split(ed[ND]) for j in range(NN)]), R['Tdec'], R['T0'], R['left_ra'], R['left_dec']]
q = lambda v, p: float(np.percentile(v, p))
# the yardsticks: made-up planets with NO step whose plain fit leaves, in the middle, what the real fit leaves (4.09 sec in RA, 1.80 in Dec)
YARD = [('gauss', 'dry-gauss-10000-s71-4.55-2.0.tsv', 'independent normal errors'), ('t', 'dry-t-4000-s72-3.1-1.4.tsv', 'independent errors with heavy tails'), ('halfwander', 'dry-halfwander-4000-s73-4.55-2.3.tsv', 'half of the declination\'s error wandering slowly'),
        ('wander', 'dry-wander-4000-s74-4.55-2.8.tsv', 'all of the declination\'s error wandering slowly'), ('bend', 'dry-bend-4000-s75-4.55-2.0.tsv', 'independent normal errors and a smooth bend of 3.68 sec')]
OUT = os.path.expanduser('~/ceres/edge/out/'); STATS = ('T', 'T1', 'T0', 'TA', 'TW', 'Tdec')
def nights(S, idx): return ', '.join(O[idx[j]]['date'][5:] for j in S)
def report(M, at, dt, real):
    R = search(M); F = R['F']; ok = True; pl = A.sep(at, dt, *Fm.astrometric(F['x'], F['t0'], T7))
    print(f'the plain fit: sum of squares {R["chi"]:.1f} on {R["dof"]}; it leaves {R["left_ra"]:.2f} sec in RA on the sky and {R["left_dec"]:.2f} in Dec (rms); 7 December {pl:.3f} deg from the true place')
    # the six nights lowered by 4.56 sec, fitted in full, against the first-order reckoning of the same
    M6 = [dict(m) for m in M]
    for j in range(NN):
        if HIGH[j]: M6[ND[j]]['dec'] -= 4.56 / 3600.0
    F6 = Fm.fit(M6, x0=F['x']); full6 = R['chi'] - F6['chi2']; first6 = 2 * 4.56 * R['num6'] - 4.56 ** 2 * R['den6']; fullS = R['chi'] - R['F2']['chi2']
    print(f'the six nights lowered by 4.56 sec: fitted in full, the sum falls by {full6:.1f} (to {F6["chi2"]:.1f}); to first order, by {first6:.1f}; at their own best amount ({R["amount6"]:+.2f} sec) to first order by {R["fall6"]:.1f}')
    print(f'the best narrow set, fitted in full: the sum falls by {fullS:.1f}; to first order by {R["fall"]:.1f}')
    if real:
        c = [abs(R['chi'] - 43.9) < 0.06 and R['dof'] == 32 and abs(pl - 0.534) < 0.0006, abs(R['left_ra'] - 4.09) < 0.006 and abs(R['left_dec'] - 1.80) < 0.006, abs(F6['chi2'] - 22.5) < 0.06, abs(first6 - full6) <= 0.5, abs(fullS - R['fall']) <= 0.5, R['fall'] >= R['fall6'] - 1e-9]
        ok = all(c); print('CHECKS (four figures seen before, and the first-order reckoning against the full fit, twice): ' + ('all six pass' if ok else 'FAILED ' + str(c) + ': THE RUN IS VOID, nothing below is a score'))
    else: print(f'   (a made-up table: no figures seen before to check against; first order against full: {abs(first6 - full6):.2f} and {abs(fullS - R["fall"]):.2f})')
    p2 = A.sep(at, dt, *Fm.astrometric(R['F2']['x'], R['F2']['t0'], T7)); p3 = A.sep(at, dt, *Fm.astrometric(R['F3']['x'], R['F3']['t0'], T7)); hi = R['amount'] > 0; sixhigh = (sum(1 for j in R['S'] if HIGH[j]) > 3) == hi
    print(f'T = {R["T"]:.2f}; the best narrow set: {nights(R["S"], ND)} ({len(R["S"])} nights), which stand {"HIGHER" if hi else "LOWER"} than the rest by {abs(R["amount"]):.2f} sec; the sum of squares would fall by {R["fall"]:.1f}')
    print(f'   against the six nights of the step sheet: {differ(R["S"], HIGH)} of 19 on the wrong side; most of the six are in the {"higher" if sixhigh else "LOWER"} heap')
    print(f'   7 December, fitted again: with the amount taken off the set {p2:.3f} deg from the true place; with it added to the other nights instead {p3:.3f} deg (the plain fit {pl:.3f})')
    print(f'T1 = {R["T1"]:.2f} (single runs only); the best run: {nights(R["S1"], ND)} ({len(R["S1"])} nights), {"higher" if R["amount1"] > 0 else "lower"} than the rest by {abs(R["amount1"]):.2f} sec; {differ(R["S1"], HIGH)} of 19 on the wrong side')
    print(f'T0 = {R["T0"]:.2f} (one change only); the nights to {O[ND[R["S0"][-1]]]["date"][5:]} {"higher" if R["amount0"] > 0 else "lower"} than those after by {abs(R["amount0"]):.2f} sec')
    print(f'TA = {R["TA"]:.2f} (the same narrow search on the right ascensions); its best set: {nights(R["SA"], NA)}, {"higher" if R["amountA"] > 0 else "lower"} than the rest by {abs(R["amountA"]):.2f} sec')
    print(f'TW = {R["TW"]:.2f} (the wide family, both coordinates); its best set is in {R["coordW"]}: {nights(R["SW"], ND if R["coordW"] == "Dec" else NA)} ({len(R["SW"])} nights), {"higher" if R["amountW"] > 0 else "lower"} than the rest by {abs(R["amountW"]):.2f} sec'
          + (f'; against the six: {differ(R["SW"], HIGH)} of 19 on the wrong side' if R['coordW'] == 'Dec' else '') + f'; the wide family in Dec alone {R["TWD"]:.2f}, in RA alone {R["TWA"]:.2f}')
    print(f'Tdec = {R["Tdec"]:.2f} (T with only the declinations\' leftovers beneath; no line)')
    print(f'rival smooth shapes in declination, the fall each would give: a slope {R["smooth1"][0]:.1f}, a curve {R["smooth1"][1]:.1f}, a cubic {R["smooth1"][2]:.1f}; all three together (three free amounts) {R["smooth3"]:.1f}; the best narrow step (one amount) {R["fall"]:.1f}')
    print(f'of a shift of every declination alike, the orbit cannot take up {R["shift_left"]:.6f} of its square')
    print('against the made-up planets with NO step, sized to leave what the real fit leaves (k of n as large; the share to quote is (k + 1) / (n + 1); "mark" = their 95th in 100):')
    sh = {}
    for kind, fn, what in YARD:
        Z = np.loadtxt(OUT + fn, skiprows=1); n = len(Z); k = {c: int((Z[:, COLS.index(c)] >= R[c]).sum()) for c in STATS}; m = {c: q(Z[:, COLS.index(c)], 95) for c in STATS}; sh[kind] = ((k['T'] + 1) / (n + 1), (k['Tdec'] + 1) / (n + 1))
        print(f'   {what} ({n}): ' + '; '.join(f'{c} in {k[c]} (share {(k[c] + 1) / (n + 1):.4f}, mark {m[c]:.2f})' for c in STATS))
        if kind == 'gauss': mg = m; kg = k; ng = n
    if not ok: return
    v = lambda b: 'HELD  ' if b else 'FAILED'; six = differ(R['S'], HIGH) <= 2 and sixhigh
    print(f'L1  {v(R["T"] >= mg["T"])}  T at or above the mark of the independent normal planets ({mg["T"]:.2f}): T = {R["T"]:.2f}, as large in {kg["T"]} of {ng}')
    print(f'L2  {v(R["TW"] >= mg["TW"])}  TW at or above its own mark ({mg["TW"]:.2f}): TW = {R["TW"]:.2f}, as large in {kg["TW"]} of {ng}')
    print(f'L3  {v(six)}  the best narrow set is the six nights to within two of the nineteen, and the six stand in the higher heap')
    print(f'L4  {v(max(p2, p3) <= 0.10)}  fitted again both ways within 0.10 deg: {p2:.3f} and {p3:.3f}')
    print(f'L4a {v(max(p2, p3) <= 0.25)}  both ways within 0.25 deg')
    print(f'L5  {v(R["T1"] >= mg["T1"])}  T1 at or above its own mark ({mg["T1"]:.2f}): T1 = {R["T1"]:.2f}, as large in {kg["T1"]} of {ng}')
    print(f'L6  {v(R["TA"] < mg["TA"])}  the control: TA below its own mark ({mg["TA"]:.2f}): TA = {R["TA"]:.2f}, as large in {kg["TA"]} of {ng}')
    print(f'L7  {v(R["fall"] > R["smooth3"])}  the best step takes off more than the three smooth shapes together: {R["fall"]:.1f} against {R["smooth3"]:.1f}')
    band = lambda s: 'fewer than 1 in 100' if s < 0.01 else ('between 1 in 100 and 1 in 20' if s < 0.05 else '1 in 20 or more often')
    print('the reading\'s bands, T against each kind: ' + '; '.join(f'{what}: {band(sh[kind][0])} (share {sh[kind][0]:.4f}, 1 in {1 / sh[kind][0]:.0f})' for kind, fn, what in YARD))
    print('the same for Tdec (no line; reckoned by hand before the lock at about 60): ' + '; '.join(f'{what}: {band(sh[kind][1])} (share {sh[kind][1]:.4f}, 1 in {1 / sh[kind][1]:.0f})' for kind, fn, what in YARD))
def summary(R, kind, N, seed, sra, sdec):
    c = lambda s: R[:, COLS.index(s)]
    print(f'{N} made-up planets like the path, seed {seed}, kind {kind}, errors of {sra} sec in RA and {sdec} in Dec; narrow family {len(SN)} sets ({ONE} single runs), wide family {len(SW)} sets in each coordinate')
    print(f'   the plain fit leaves (rms, sec), middle: RA {q(c("left_ra"), 50):.2f}, Dec {q(c("left_dec"), 50):.2f}; its sum of squares, middle {q(c("chi2"), 50):.1f}')
    for s, lab in (('T', 'T  (narrow, Dec)'), ('T1', 'T1 (single runs)'), ('T0', 'T0 (one change) '), ('TA', 'TA (narrow, RA) '), ('TW', 'TW (wide, both) '), ('Tdec', 'Tdec (only the declinations\' leftovers beneath)')):
        print(f'   {lab}: middle {q(c(s), 50):.2f}; 90th in 100 {q(c(s), 90):.2f}; 95th {q(c(s), 95):.2f}; 99th {q(c(s), 99):.2f}; largest {c(s).max():.1f}')
    print(f'   T of 29.5 or more in {int((c("T") >= 29.5).sum())} of {N}')
    print(f'   the wide family\'s best set is in RA in {int(c("wide_in_RA").sum())} of {N}; a single night in {int((c("wide_nights") == 1).sum())}')
    print(f'   the best narrow set: amount, middle of its size {q(np.abs(c("amount")), 50):.2f} sec (5th {q(np.abs(c("amount")), 5):.2f}, 95th {q(np.abs(c("amount")), 95):.2f}); nights in it, middle {q(c("nights_in_set"), 50):.0f}')
    print(f'   against the {"planted nights" if kind.startswith("plant") else "six nights (nothing is planted there)"}: at most two of 19 on the wrong side: narrow {int((c("wrong_planted") <= 2).sum())}, single runs {int((c("wrong_planted_one") <= 2).sum())}, wide {int((c("wrong_planted_wide") <= 2).sum())} of {N}; none on the wrong side: narrow {int((c("wrong_planted") == 0).sum())}')
    print(f'   against the best split of each planet\'s own TRUE declination errors: the search\'s set has at most two on the wrong side in {int((c("wrong_truth_split") <= 2).sum())} of {N}')
    print(f'   rival smooth shapes: the three together take off, middle {q(c("smooth3"), 50):.1f} (95th {q(c("smooth3"), 95):.1f}); the best step takes off more than they in {int((c("fall") > c("smooth3")).sum())} of {N}; of a shift of every declination alike the orbit cannot take up {q(c("shift_left"), 50):.6f} of its square (middle; largest {c("shift_left").max():.6f})')
    a, b, p = c('again_dec7'), c('again_other_dec7'), c('plain_dec7'); w = np.maximum(a, b)
    print(f'   7 December, distance from the true place: the plain fit middle {q(p, 50):.3f} (10th {q(p, 10):.3f}, 90th {q(p, 90):.3f}); fitted again, set shifted: middle {q(a, 50):.3f} (90th {q(a, 90):.3f}); the others shifted instead: middle {q(b, 50):.3f}; the two ways differ by, middle {q(np.abs(a - b), 50):.3f} (95th {q(np.abs(a - b), 95):.3f})')
    print(f'      the worse of the two ways: middle {q(w, 50):.3f} (10th {q(w, 10):.3f}, 90th {q(w, 90):.3f}); within 0.10 deg in {int((w <= 0.10).sum())}, within 0.25 in {int((w <= 0.25).sum())}; nearer than the plain fit in {int((w < p).sum())}; the plain fit within 0.10 in {int((p <= 0.10).sum())}, within 0.25 in {int((p <= 0.25).sum())}')
    for thr in [float(z) for z in os.environ.get('THR', '').split(',') if z]:
        t = c('T') >= thr; print(f'   T of {thr:.2f} or more: {int(t.sum())} of {N}' + (f'; among those: the worse of the two ways, middle {q(w[t], 50):.3f}, within 0.10 in {int((w[t] <= 0.10).sum())}, within 0.25 in {int((w[t] <= 0.25).sum())}, nearer than the plain fit in {int((w[t] < p[t]).sum())}; the plain fit, middle {q(p[t], 50):.3f}; narrow set at most two wrong {int((c("wrong_planted")[t] <= 2).sum())}; truth\'s split at most two wrong {int((c("wrong_truth_split")[t] <= 2).sum())}' if t.sum() else ''))
if __name__ == '__main__':
    if mode == 'dry':
        kind, N, seed, sra, sdec = ARGS[0], int(ARGS[1]), int(ARGS[2]), float(ARGS[3]), float(ARGS[4])
        with Pool(int(os.environ.get('PROCS', 12))) as pool: R = np.array(pool.map(one, [(k, seed, kind, sra, sdec) for k in range(N)], chunksize=2))
        name = f'dry-{kind}-{N}-s{seed}-{ARGS[3]}-{ARGS[4]}'; np.savetxt(OUT + name + '.tsv', R, fmt='%.6g', delimiter='\t', header='\t'.join(COLS), comments=''); summary(R, kind, N, seed, ARGS[3], ARGS[4])
    elif mode == 'summ':
        name = ARGS[0]; w = name.split('-'); R = np.loadtxt(OUT + name + '.tsv', skiprows=1); assert len(R) == int(w[2]); summary(R, w[1], int(w[2]), int(w[3][1:]), w[4], w[5])
    elif mode == 'mock':
        seed = int(ARGS[0]); rng = np.random.default_rng([seed, 0])
        while True:
            x1 = D.draw(rng)
            if x1 is not None and D.like(x1): break
        r, v = A.kepler(tuple(x1[:3]), tuple(x1[3:]), T0 - CT[0].t); xt = np.array(r + v); M = [dict(o) for o in O]
        for m, c in zip(M, CT):
            a, d = Fm.apparent(xt, T0, c); m['ra'] = a + rng.standard_normal() * Fm.SRA / 3600 / math.cos(math.radians(d)); m['dec'] = d + rng.standard_normal() * 1.0 / 3600; m['use_ra'] = (m['mark'] != '::'); m['use_dec'] = (not m['est'])
        for j in range(NN):
            if HIGH[j]: M[ND[j]]['dec'] += 4.56 / 3600
        print(f'A MADE-UP TABLE in the real table\'s rows (seed {seed}): a step of 4.56 sec planted on the six nights, errors of 4.4 sec in RA and 1.0 in Dec'); report(M, *Fm.astrometric(xt, T0, T7), real=False)
    elif mode == 'real':
        B = os.path.expanduser('~/ceres/'); TD = B + 'lit/jpl-ceres/'
        def body(fn): t = open(TD + fn, encoding='utf-8', errors='replace').read(); return [[x.strip() for x in l.split(',')] for l in t[t.index('$$SOE') + 5:t.index('$$EOE')].strip().split('\n')]
        M = [dict(o) for o in O]
        for m in M: m['use_ra'] = (m['mark'] != '::'); m['use_dec'] = (not m['est'])
        G = {w[0]: (float(w[3]), float(w[4])) for w in body('geocentre.txt')}; print('PIAZZI\'S TABLE (data/piazzi-nov1801.tsv), the truth for 7 December from JPL (lit/jpl-ceres/geocentre.txt)'); report(M, *G['1801-Dec-07 18:00'], real=True)
