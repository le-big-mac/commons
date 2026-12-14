# after3.py: looks made AFTER the draft page's readers (13 December 2026, about 22:35 UTC). A fresh reader of the draft pointed at the table of sixteen
# quarter-pairs: from the east a veer to the south is followed by rain oftener than a backing to the north. So: the sealed contrasts split by the quarter
# the wind LEFT and by the quarter it STANDS in, and the turn set against "towards the south or away from it". Chosen after the result; told so.
# Run: nice -n 10 ~/ipd/.venv/bin/python -I -B after3.py     -> ../out/after3.out, after3.json
import os, sys, json
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
import numpy as np
H = os.path.expanduser; B = H('~/veer/'); sys.path.insert(0, B + 'src')
import veer as V
E = V.E; lines = []
def out(s=''): print(s, flush=True); lines.append(s)
J = {}; data = V.read_real(lambda s='': None); L, used, kept = V.select(data); P = V.flat(L, used, kept); Wm = V.weights_months(); Wy = V.weights_years(); N = len(P['cls']); assert N == 2064578
cls, look = P['cls'], P['look']; Bk, Vr, St = cls == V.BACK, cls == V.VEER, cls == V.STEADY; dry, jd, wl = look == V.DRY, look == V.JUSTDRY, look == V.WET; r12, w12 = P['rain12'], P['w12']
smh = (P['s'] * 12 + P['month']) * 24 + P['hour']; qn = E.quarters(P['deg']); qt = E.quarters(P['deg_then'])
def show(lab, F, d=3): out(f"    {lab}: {F['v']:+.{d}f} (range {F['range'][0]:+.{d}f} to {F['range'][1]:+.{d}f}); means {F['e']:.{d}f} and {F['r']:.{d}f}; looks {F['n1']} and {F['n2']}; strata with weight {F['strata']}"); return F
def dd(m1, m2, val, strata=smh): return V.diff(P, strata, m1, m2, val, Wm, Wy)
out('(1) Dry looks, backed less veered (within airfield, month and hour), by the quarter the wind LEFT'); J['F_from'] = {}; J['F_now'] = {}; J['G_from'] = {}; J['G_now'] = {}
for q in (1, 2, 3, 4): J['F_from'][E.QN[q]] = show(f'from the {E.QN[q]}', dd(dry & Bk & (qt == q), dry & Vr & (qt == q), r12))
out('    and by the quarter it now STANDS in')
for q in (1, 2, 3, 4): J['F_now'][E.QN[q]] = show(f'now in the {E.QN[q]}', dd(dry & Bk & (qn == q), dry & Vr & (qn == q), r12))
out(); out('(2) Wet looks, w12, veered less backed, by the quarter the wind LEFT')
for q in (1, 2, 3, 4): J['G_from'][E.QN[q]] = show(f'from the {E.QN[q]}', dd(wl & Vr & (qt == q), wl & Bk & (qt == q), w12), 2)
out('    and by the quarter it now STANDS in')
for q in (1, 2, 3, 4): J['G_now'][E.QN[q]] = show(f'now in the {E.QN[q]}', dd(wl & Vr & (qn == q), wl & Bk & (qn == q), w12), 2)
# (3) towards the south, or away from it: the direction now nearer to 180 than the direction then, or farther
dn = np.abs(P['deg'] - 180); dt = np.abs(P['deg_then'] - 180); tw = dn < dt; aw = dn > dt; has = (Bk | Vr)
out(); out('(3) Dry looks that had backed or veered: towards the south (the direction now nearer to 180 than the direction then) or away from it'); J['south'] = {}
for lab, m in (('backed, towards the south', dry & Bk & tw), ('backed, away from it', dry & Bk & aw), ('veered, towards the south', dry & Vr & tw), ('veered, away from it', dry & Vr & aw)):
    J['south'][lab] = (int(m.sum()), float(r12[m].mean())); out(f"    {lab}: {int(m.sum())} looks, rain within 12 hours after {r12[m].mean():.3f} (all looks of the group together)")
J['S_tw_aw'] = show('towards less away, backed and veered together (within airfield, month and hour)', dd(dry & has & tw, dry & has & aw, r12))
J['S_tw_aw_B'] = show('towards less away, among the backed', dd(dry & Bk & tw, dry & Bk & aw, r12)); J['S_tw_aw_V'] = show('towards less away, among the veered', dd(dry & Vr & tw, dry & Vr & aw, r12))
J['S_BV_tw'] = show('backed less veered, among those towards the south', dd(dry & Bk & tw, dry & Vr & tw, r12)); J['S_BV_aw'] = show('backed less veered, among those away from it', dd(dry & Bk & aw, dry & Vr & aw, r12))
out(f"    of the backed dry looks {tw[dry & Bk].mean():.3f} are towards the south; of the veered {tw[dry & Vr].mean():.3f}"); J['share_tw'] = (float(tw[dry & Bk].mean()), float(tw[dry & Vr].mean()))
out(); out('(4) The same for wet looks (w12)'); J['SW_tw_aw'] = show('towards less away, backed and veered together', dd(wl & has & tw, wl & has & aw, w12), 2); J['SW_VB_tw'] = show('veered less backed, among those towards the south', dd(wl & Vr & tw, wl & Bk & tw, w12), 2); J['SW_VB_aw'] = show('veered less backed, among those away from it', dd(wl & Vr & aw, wl & Bk & aw, w12), 2)
out(); out('(5) How many dry looks stand in each quarter THEN (all with a direction then): ' + ', '.join(f"{E.QN[q]} {int((dry & (qt == q)).sum())}" for q in (1, 2, 3, 4))); J['then_counts'] = {E.QN[q]: int((dry & (qt == q)).sum()) for q in (1, 2, 3, 4)}
json.dump(J, open(B + 'out/after3.json', 'w'), indent=1, default=float); open(B + 'out/after3.out', 'w').write('\n'.join(lines) + '\n')
