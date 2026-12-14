# after.py: looks made AFTER the sealed sheet was scored (13 December 2026, from 22:05 UTC), each because the checker's reading (check-self-55) named it.
# Every figure here is made again by this program from the raw reports and is told on the page as looked at afterwards.
# Run: nice -n 10 ~/ipd/.venv/bin/python -I -B after.py     -> ../out/after.out, after.json
import os, sys, json
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'          # one thread: the machine is shared (the first run of this file took four, for two minutes)
import numpy as np
H = os.path.expanduser; B = H('~/veer/'); sys.path.insert(0, B + 'src')
import veer as V
E = V.E; lines = []
def out(s=''): print(s, flush=True); lines.append(s)
J = {}
data = V.read_real(lambda s='': None); L, used, kept = V.select(data); P = V.flat(L, used, kept); Wm = V.weights_months(); Wy = V.weights_years(); N = len(P['cls'])
# things a look has that the scoring did not need: the speed now in knots, the direction three hours later, the first run of wet hours
X = {k: [] for k in ('spd', 'd10l', 'run', 'year')}
for i, st in enumerate(kept):
    l = L[st]; t = l['t']; ins = (t >= 0) & (t < V.NDAYS * 1440); y = V.YEAR_OF[np.clip(t // 1440, 0, V.NDAYS - 1)]; sel = ins & used[st][y]; d = data[st]; ok = d['wet'] >= 0; tt = d['t'][ok]; dg = d['deg'][ok]; sp = d['spd'][ok]
    later, found = V.nearest(tt, t + 180); good = found & (dg[later] >= 1) & (dg[later] <= 360) & (sp[later] >= 4); w = l['wet'][:, :12]
    X['spd'].append(l['spd'][sel]); X['d10l'].append(np.where(good, (dg[later] + 9) // 10, 0)[sel]); X['run'].append(np.where(w.all(axis=1), 12, np.argmin(w, axis=1))[sel].astype(float)); X['year'].append(y[sel])
X = {k: np.concatenate(v) for k, v in X.items()}; assert len(X['spd']) == N
cls, look = P['cls'], P['look']; Bk, Vr, St = cls == V.BACK, cls == V.VEER, cls == V.STEADY; dry, jd, wl = look == V.DRY, look == V.JUSTDRY, look == V.WET; r12, w12 = P['rain12'], P['w12']
smh = (P['s'] * 12 + P['month']) * 24 + P['hour']; smhs = smh * 4 + P['spdc']; shs = (P['s'] * 2 + P['half']) * 8 + P['stretch']; ssd = shs * 37 + P['d10']
def show(lab, F, d=3): out(f"    {lab}: {F['v']:+.{d}f} (range {F['range'][0]:+.{d}f} to {F['range'][1]:+.{d}f}); means {F['e']:.{d}f} and {F['r']:.{d}f}; looks {F['n1']} and {F['n2']}; strata with weight {F['strata']}"); return F
def dd(strata, m1, m2, val): return V.diff(P, strata, m1, m2, val, Wm, Wy)
out(f'looks {N}; the sealed figure made again: '); J['F_BV'] = show('F_BV', dd(smh, dry & Bk, dry & Vr, r12)); assert abs(J['F_BV']['v'] - 0.096) < 0.0006 and N == 2064578
# (1) the two halves, stretch by stretch
out(); out('(1) Each half against the steady wind of the same strength, stretch by stretch (dry looks; the strata of F_BS and F_VS)'); J['BS_stretch'] = []; J['VS_stretch'] = []
for k in range(8):
    m = P['stretch'] == k; J['BS_stretch'].append(show(f'{3 * k:02d} to {3 * k + 2:02d} h, backed less steady', dd(smhs, dry & Bk & m, dry & St & m, r12))); J['VS_stretch'].append(show(f'{3 * k:02d} to {3 * k + 2:02d} h, veered less steady', dd(smhs, dry & Vr & m, dry & St & m, r12)))
# (2) is the daily round the mark of a dry day?
out(); out('(2) Dry looks complete through 24 hours with a turn defined: the share veered and the share backed, by whether a wet hour comes in the next 24'); has = cls != V.NOTURN; c24 = P['c24']; J['round'] = {}
for lab, mw in (('no wet hour in the next 24', P['rain24'] == 0), ('a wet hour in the next 24', P['rain24'] == 1)):
    b = dry & c24 & has & mw; f = lambda mask, hrs: float(mask[b & np.isin(P['stretch'], hrs)].mean()); J['round'][lab] = dict(n=int(b.sum()), veer_night=f(Vr, [1]), veer_forenoon=f(Vr, [3]), back_night=f(Bk, [1]), back_evening=f(Bk, [6]))
    out(f"    {lab} ({int(b.sum())} looks): veered at 03 to 05 h {f(Vr, [1]):.3f}, at 09 to 11 h {f(Vr, [3]):.3f}; backed at 03 to 05 h {f(Bk, [1]):.3f}, at 18 to 20 h {f(Bk, [6]):.3f}")
# (3) F_BV by stretch in each half-year
out(); out('(3) F_BV by stretch of the day in each half-year'); J['half_stretch'] = {}
for lab, hv in (('April to September', 1), ('October to March', 0)):
    Fs = [dd(smh, dry & Bk & (P['stretch'] == k) & (P['half'] == hv), dry & Vr & (P['stretch'] == k) & (P['half'] == hv), r12) for k in range(8)]; J['half_stretch'][lab] = Fs
    out(f"    {lab}: " + '; '.join(f"{F['v']:+.3f} ({F['range'][0]:+.3f} to {F['range'][1]:+.3f})" for F in Fs))
# (4) the turn, the place, and where the wind goes next
out(); out('(4) Backed less veered on dry looks, with more held fixed (airfield, half-year, stretch of the day, and:)'); hl = X['d10l'] > 0
J['dir_now'] = show('the direction now in tens (all dry looks)', dd(ssd, dry & Bk, dry & Vr, r12)); J['dir_now_l'] = show('the same on looks with a direction three hours later', dd(ssd, dry & Bk & hl, dry & Vr & hl, r12))
J['dir_now_later'] = show('the direction now AND the direction three hours later, both in tens', dd(ssd * 37 + X['d10l'], dry & Bk & hl, dry & Vr & hl, r12))
tl = np.where(hl & (P['d10'] > 0), ((X['d10l'] - P['d10']) * 10 + 180) % 360 - 180, 0); nb = int((dry & Bk & hl).sum()); nv = int((dry & Vr & hl).sum())
out(f"    the turn of the NEXT three hours, on average: after a backing {tl[dry & Bk & hl].mean():+.1f} degrees ({nb} looks), after a veer {tl[dry & Vr & hl].mean():+.1f} ({nv})"); J['next_turn'] = (float(tl[dry & Bk & hl].mean()), float(tl[dry & Vr & hl].mean()))
# (5) the speed, knot by knot
out(); out('(5) The steady contrasts with the speed now knot by knot (4, 5, ... 24, 25 or more) in place of four classes'); kn = np.clip(X['spd'], 0, 25)
J['BS_knot'] = show('backed less steady', dd(smh * 26 + kn, dry & Bk, dry & St, r12)); J['VS_knot'] = show('veered less steady', dd(smh * 26 + kn, dry & Vr, dry & St, r12))
# (6) just after rain: the place, and each half against the steady wind
out(); out('(6) Just-dry looks'); J['C_dir'] = show('veered less backed within airfield, half-year, stretch and the direction now in tens', dd(ssd, jd & Vr, jd & Bk, r12))
J['C_VS'] = show('veered less steady, with the speed in the strata', dd(smhs, jd & Vr, jd & St, r12)); J['C_BS'] = show('backed less steady, with the speed', dd(smhs, jd & Bk, jd & St, r12))
out(f"    the plain share with rain12 of all dry looks {r12[dry].mean():.3f}; of all just-dry looks {r12[jd].mean():.3f}; the mean of w12 of all wet looks {w12[wl].mean():.2f}"); J['base'] = dict(dry=float(r12[dry].mean()), justdry=float(r12[jd].mean()), wet=float(w12[wl].mean()))
# (7) in rain: the backed wind against the steady one; the first run of wet hours
out(); out('(7) Wet looks'); J['G_BS'] = show('w12, backed less steady, with the speed in the strata', dd(smhs, wl & Bk, wl & St, w12), 2)
J['run_VB'] = show('the first run of wet hours (of the next 12), veered less backed, within airfield, month and hour', dd(smh, wl & Vr, wl & Bk, X['run']), 2); J['run_dir'] = show('the same within airfield, half-year, stretch and the direction now in tens', dd(ssd, wl & Vr, wl & Bk, X['run']), 2)
# (8) the years
out(); out('(8) The years: each left out in turn, and each alone'); W2m = Wm[:2]; W2y = Wy[:2]; J['years'] = {}
for key, strata, m1, m2, val in (('F_BV', smh, dry & Bk, dry & Vr, r12), ('F_dir', (((P['s'] * 2 + P['half']) * 24 + P['hour']) * 37 + P['d10']), dry & Bk, dry & Vr, r12), ('C_VB', smh, jd & Vr, jd & Bk, r12), ('G_VB', smh, wl & Vr, wl & Bk, w12)):
    full = V.diff(P, strata, m1, m2, val, W2m, W2y)['v']; lo_ = []; al = []
    for y in range(V.NY):
        keep = X['year'] != y; lo_.append(V.diff(P, strata, m1 & keep, m2 & keep, val, W2m, W2y)['v']); only = X['year'] == y
        if (m1 & only).sum() >= 100 and (m2 & only).sum() >= 100: al.append((V.Y0 + y, V.diff(P, strata, m1 & only, m2 & only, val, W2m, W2y)['v']))
    lo_ = np.array(lo_); se = float(np.sqrt((V.NY - 1) / V.NY * ((lo_ - lo_.mean()) ** 2).sum())); sgn = sum((v > 0) == (full > 0) for _, v in al); mn = min(al, key=lambda x: abs(x[1])); mx = max(al, key=lambda x: abs(x[1]))
    J['years'][key] = dict(v=full, jk=(full - 2.06 * se, full + 2.06 * se), same_sign=sgn, n=len(al), least=mn, most=mx); out(f"    {key}: {full:+.3f}; each year left out in turn (t with 25): {full - 2.06 * se:+.3f} to {full + 2.06 * se:+.3f}; alone, of one sign in {sgn} of {len(al)} years; nearest nought {mn[1]:+.3f} ({mn[0]}), farthest {mx[1]:+.3f} ({mx[0]})")
json.dump(J, open(B + 'out/after.json', 'w'), indent=1, default=float); open(B + 'out/after.out', 'w').write('\n'.join(lines) + '\n')
