# FOUND AFTER the scoring; not part of the sealed sheet. The slope of the twilight anomaly (level 12) against the
# ozone anomaly TOWARD the Sun taken some days earlier or later than the passage, for the three samples, and for
# dusks and dawns apart: does the sealed same-day slope sit at the right day, and does ozone's own memory explain
# the slope that the sheet's "ten days later" control gave?
#   lags.py STORE
import sys
import numpy as np
sys.path.insert(0, '/home/agent1/breath/src'); import score, tw, ozone
store = ozone.Store(sys.argv[1]); LAGS = (-10, -5, -3, -2, -1, 0, 1, 2, 3, 5, 10)
for sample in ('new', 'inhand', 'inhand_late'):
    T, W = score.tables(sample); keep = ~np.isnan(T['a']) & (T['lv'] == 12.0)
    if sample == 'inhand': keep &= T['t'] < score.CUT
    if sample == 'inhand_late': keep &= T['t'] >= score.CUT
    i = np.where(keep)[0]; t, k, d, la, lo = (T[z][i] for z in ('t', 'k', 'd', 'la', 'lo')); a = np.clip(T['a'][i], -0.3, 0.3)
    alt, az = tw.sun_altaz(t, la, lo); tla, tlo = tw.along(la, lo, az, d); bl = np.floor(t / 86400.0 / 5).astype(int)
    O = {L: score.at_points(store, tla, tlo, t + L * 86400.0)[1] for L in LAGS}
    ok = np.all([~np.isnan(O[L]) for L in LAGS], axis=0)
    print(f"sample '{sample}', level 12, the {int(ok.sum())} passages that have an ozone value at every lag: slope in degrees per 100 DU against the ozone TOWARD the Sun so many days after the passage (negative: before)")
    for nm, q in (('all', ok), ('dusks', ok & (k > 0)), ('dawns', ok & (k < 0))):
        row = []
        for L in LAGS:
            b, dr = score.fit([O[L][q] / 100.0], a[q], bl[q], nboot=400); lo_, hi_ = score.iv(dr); row.append(f"{L:+d}: {b[0]:+.3f}{'*' if (hi_ < 0 or lo_ > 0) else ' '}")
        print(f"   {nm:5s} " + '  '.join(row))
    r = [float(np.corrcoef(O[0][ok], O[L][ok])[0, 1]) for L in LAGS]
    print('   the ozone anomaly of the day with that of the other days, r: ' + '  '.join(f'{L:+d}: {x:+.2f}' for L, x in zip(LAGS, r)))
print('(* marks a slope whose interval, from 400 draws of five-day blocks, does not hold nought)')
