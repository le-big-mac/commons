"""The July ridge at 51004 and 51101: how much A1 moves with the choice of points; f_c read another way; the wind file's own words."""
import sys, numpy as np, h5py
sys.path.insert(0, '/home/agent2/swell-referee')
from lib import *
from ridge import *
with h5py.File(NC + 'uwnd.10m.gauss.2022.nc', 'r') as fh:
    v = fh['uwnd']
    for k in v.attrs:
        try:
            print('  uwnd attr', k, '=', v.attrs[k] if not isinstance(v.attrs[k], bytes) else v.attrs[k].decode())
        except Exception as e:
            print('  uwnd attr', k, '(unreadable)')
    for k in fh['time'].attrs:
        try:
            print('  time attr', k, '=', fh['time'].attrs[k])
        except Exception:
            pass
    print('  dtype', v.dtype, 'first times', fh['time'][:3])
W = Wind()
ncmp = 0
for st in ['51004', '51101']:
    f, E, D, R, ts = load_buoy(st)
    S = smooth(E)
    ch = [c for c in chains(S, f) if 4680 <= c[0][1] <= 4780][0]
    a1 = read_classical(E, f, ch)
    print('\n', st, 'A1 as ruled: d %.0f, t0 %s, n %d' % (a1['d'], hstr(a1['t0']), a1['n']))
    if st == '51004':
        for T, F, kp in list(zip(a1['T'], a1['F'], a1['keep']))[::4]:
            print('     %s  f_peak %.4f  line %.4f  %s' % (hstr(T), F, a1['c'] + a1['m'] * T, '' if kp else 'rejected'))
    # other choices of points
    k_lo = ch[0][0]; k_hi = ch[-1][0]
    for lab, h_lo, h_hi, khi, emin in [('first 60 h of the ridge only', ch[0][1] - 12, ch[0][1] + 48, k_hi, 0.5),
                                       ('whole ridge to 22 Jul 00:00, bins to 0.0925', ch[0][1] - 12, 4848, 13, 0.5),
                                       ('whole ridge to 22 Jul 00:00, bins to 0.0925, floor 1.0', ch[0][1] - 12, 4848, 13, 1.0),
                                       ('16 Jul 06:00 to 19 Jul 00:00, floor 5', 4710, 4776, k_hi, 5.0),
                                       ('18 Jul 00:00 to 22 Jul 00:00', 4752, 4848, 13, 0.5)]:
        T, F, EE = peak_freqs(E, f, k_lo, khi, h_lo, h_hi, emin)
        ncmp += len(T)
        if len(T) < 12:
            print('   ', lab, ': too few', len(T)); continue
        c, m = theil_sen(T, F); keep = np.abs(F - c - m * T) <= 0.0075
        for _ in range(3):
            c, m, sec, sem, cov, r2, res = ols(T[keep], F[keep]); keep = np.abs(F - c - m * T) <= 0.0075
        c, m, sec, sem, cov, r2, res = ols(T[keep], F[keep])
        print('    A1 with %s: n %d of %d; d = %.0f km (formal +- %.0f); t0 %s; span %.4f..%.4f' % (lab, keep.sum(), len(T), G / (4 * np.pi * m / 3600) / 1000, G / (4 * np.pi * m / 3600) / 1000 * sem / m, hstr(-c / m), F[keep].min(), F[keep].max()))
    # f_c read as the middle of the frequencies A1 kept
    dr = direction(E, D, R, f, ch)
    for lab, fc in [('middle of the chain bins', 0.5 * (f[k_lo] + f[k_hi])), ('middle of the frequencies A1 kept', 0.5 * (a1['span'][0] + a1['span'][1])), ('lowest chain bin', f[k_lo]), ('highest chain bin', f[k_hi])]:
        tc = a1['t0'] + fc / a1['m']
        s = storm_rule(W, st, dr['theta'], fc, tc)
        print('    fixed rule with f_c = %s (%.4f, t_c %s): U_max %.1f at %.1f %.1f %s; centre %.1f %.1f %s r_storm %.0f brg %.1f' % (lab, fc, hstr(tc), s['Umax'], s['lat_max'], s['lon_max'], hstr(s['t_max']), s['lat'], s['lon'], hstr(s['t']), s['r'], s['brg']))
    for lab, kw in [('stamp +6 h', dict(stamp=6.0)), ('sector 15', dict(sector=15.0)), ('sector 45', dict(sector=45.0)), ('theta = 185 (the storm bearing) instead of the buoy', dict())]:
        th = 185.0 if 'theta' in lab else dr['theta']
        s = storm_rule(W, st, th, 0.5 * (f[k_lo] + f[k_hi]), a1['t0'] + 0.5 * (f[k_lo] + f[k_hi]) / a1['m'], **kw)
        print('    fixed rule, %s: U_max %.1f; centre %.1f %.1f %s r_storm %.0f brg %.1f; candidates %d' % (lab, s['Umax'], s['lat'], s['lon'], hstr(s['t']), s['r'], s['brg'], s['ncand']))
    # the storm's own prediction: arrival of each bin from the fixed-rule storm (a point source)
    s = storm_rule(W, st, dr['theta'], 0.5 * (f[k_lo] + f[k_hi]), a1['t0'] + 0.5 * (f[k_lo] + f[k_hi]) / a1['m'])
    a2c = read_bins(S, f, ch, 'cent')
    print('    arrival of each bin if the storm were a point at r_storm, t_storm, against the times read:')
    for (k, p), tcn in zip(ch, a2c['ts']):
        ta = s['t'] + 4 * np.pi * s['r'] * 1000 * f[k] / G / 3600
        print('       f %.4f predicted %s ; time of max %s (%+.0f h) ; centre in time %s (%+.0f h)' % (f[k], hstr(ta), hstr(p), p - ta, hstr(tcn), tcn - ta))
print('hours with a peak compared in the alternative A1 fits:', ncmp, 'COUNT', COUNT)
