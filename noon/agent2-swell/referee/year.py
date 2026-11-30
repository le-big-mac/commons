"""C and D: every trusted ridge of 2022 at the three buoys, the two readings, the fixed storm rule, and tests.
TRUST (fixed before the run): chain >= 6 bins; A2 (time of max) r2 >= 0.85; A1 found with >= 24 kept hours, r2 >= 0.5,
 kept frequencies spanning >= 0.015 Hz; both distances in 1,000..25,000 km; largest smoothed peak in the chain >= 1 m^2/Hz;
 direction std across bins <= 25 deg and median resultant length >= 0.8.
"""
import sys, pickle, numpy as np
sys.path.insert(0, '/home/agent2/swell-referee')
from lib import *
from ridge import *

W = Wind()
rows = []; nch = 0; why = {}
data = {}
for st in ['51004', '51101', '51002']:
    f, E, D, R, ts = load_buoy(st)
    S = smooth(E); S25 = smooth(E, 25)
    data[st] = (f, E, D, R, S)
    for ch in chains(S, f):
        nch += 1
        o = describe(st, f, E, D, R, S, ch, None, verbose=False)
        a1 = o['a1']; a2 = o['a2']; dr = o['dir']
        bad = None
        if a2['r2'] < 0.85: bad = 'a2 r2'
        elif a1 is None: bad = 'a1 none'
        elif a1['r2'] < 0.5: bad = 'a1 r2'
        elif a1['span'][1] - a1['span'][0] < 0.015: bad = 'a1 span'
        elif not (1000 <= a1['d'] <= 25000 and 1000 <= a2['d'] <= 25000): bad = 'distance range'
        elif max(S[p, k] for k, p in ch) < 1.0: bad = 'weak'
        elif dr['spread'] > 25 or np.nanmedian([p[3] for p in dr['per']]) < 0.8: bad = 'direction'
        if bad:
            why[bad] = why.get(bad, 0) + 1; continue
        # A2b: time of max of the 25 h running mean within +-30 h of the chain's peak
        tb = []
        for k, p in ch:
            seg = S25[max(p - 30, 0):p + 31, k]
            tb.append(max(p - 30, 0) + int(np.nanargmax(seg)))
        ab = ols(f[[k for k, p in ch]], np.array(tb, float))
        o['a2b'] = dict(d=G * ab[1] * 3600 / (4 * np.pi) / 1000, sd=G * ab[3] * 3600 / (4 * np.pi) / 1000, t0=ab[0], r2=ab[5])
        o['storm'] = storm_rule(W, st, dr['theta'], o['f_c'], o['t_c'])
        s = o['storm']
        o['blocked'] = W.blocked(st, s['lat'], s['lon'])
        rows.append(o)

print('chains found', nch, '; trusted', len(rows), '; rejected by', why)
print('%5s %-16s %2s %5s | %6s %5s %-13s | %6s %5s %-13s | %6s %6s | %5s %4s | %5s %6s %6s %-13s %6s %5s | %5s %5s %5s %5s | %6s %6s | %s'
      % ('buoy', 'first peak', 'nb', 'Emax', 'd1', 'sd1', 't0_1', 'd2', 'sd2', 't0_2', 'd2cen', 'd2_25h', 'theta', 'sprd', 'Umax', 'lat', 'lon', 't_storm', 'r_st', 'brg', 'r1', 'r2', 'r2c', 'r2b', 'dt1', 'dt2', 'land'))
for o in rows:
    a1 = o['a1']; a2 = o['a2']; s = o['storm']; ch = o['ch']; f, E, D, R, S = data[o['st']]
    print('%5s %-16s %2d %5.1f | %6.0f %5.0f %-13s | %6.0f %5.0f %-13s | %6.0f %6.0f | %5.1f %4.1f | %5.1f %6.1f %6.1f %-13s %6.0f %5.1f | %5.2f %5.2f %5.2f %5.2f | %6.1f %6.1f | %s%s'
          % (o['st'], hstr(ch[0][1])[5:16], len(ch), max(S[p, k] for k, p in ch), a1['d'], a1['sd'], hstr(a1['t0'])[5:16], a2['d'], a2['sd'], hstr(a2['t0'])[5:16],
             o['a2c']['d'], o['a2b']['d'], o['dir']['theta'], o['dir']['spread'], s['Umax'], s['lat'], s['lon'], hstr(s['t'])[5:16], s['r'], s['brg'],
             a1['d'] / s['r'], a2['d'] / s['r'], o['a2c']['d'] / s['r'], o['a2b']['d'] / s['r'], a1['t0'] - s['t'], a2['t0'] - s['t'],
             'LAND(%d)' % o['blocked'][1] if o['blocked'][0] else '-', ' weak' if s['weak'] else ''))


def q(x):
    x = np.asarray(x, float)
    return 'median %.3f, quartiles %.3f..%.3f, n %d, above 1: %d' % (np.median(x), np.percentile(x, 25), np.percentile(x, 75), len(x), int((x > 1).sum()))


def summary(rows, label, storms=None):
    st = storms if storms is not None else [o['storm'] for o in rows]
    r1 = [o['a1']['d'] / s['r'] for o, s in zip(rows, st)]; r2 = [o['a2']['d'] / s['r'] for o, s in zip(rows, st)]
    r2c = [o['a2c']['d'] / s['r'] for o, s in zip(rows, st)]; r2b = [o['a2b']['d'] / s['r'] for o, s in zip(rows, st)]
    dt1 = np.array([o['a1']['t0'] - s['t'] for o, s in zip(rows, st)]); dt2 = np.array([o['a2']['t0'] - s['t'] for o, s in zip(rows, st)])
    print('---', label, '(n=%d)' % len(rows))
    print('   A1/r_storm:', q(r1)); print('   A2/r_storm (time of max, 7 h):', q(r2))
    print('   A2/r_storm (centre in time):', q(r2c)); print('   A2/r_storm (max of 25 h mean):', q(r2b))
    print('   log-ratio spread (sd of ln): A1 %.3f, A2 %.3f, A2b %.3f' % (np.std(np.log(r1)), np.std(np.log(r2)), np.std(np.log(np.abs(r2b)))))
    print('   t0(A1) before storm: %d of %d, median t0-t_storm %.1f h (quartiles %.1f..%.1f); t0(A2) before storm: %d, median %.1f h (quartiles %.1f..%.1f)'
          % ((dt1 < 0).sum(), len(dt1), np.median(dt1), np.percentile(dt1, 25), np.percentile(dt1, 75), (dt2 < 0).sum(), np.median(dt2), np.percentile(dt2, 25), np.percentile(dt2, 75)))
    print('   U_max median %.1f (min %.1f); r_storm median %.0f (quartiles %.0f..%.0f); storm lat median %.1f; |theta - storm bearing| median %.1f, signed median %.1f'
          % (np.median([s['Umax'] for s in st]), min(s['Umax'] for s in st), np.median([s['r'] for s in st]), np.percentile([s['r'] for s in st], 25),
             np.percentile([s['r'] for s in st], 75), np.median([s['lat'] for s in st]),
             np.median([abs(angdiff(o['dir']['theta'], s['brg'])) for o, s in zip(rows, st)]), np.median([angdiff(o['dir']['theta'], s['brg']) for o, s in zip(rows, st)])))
    return np.array(r1), np.array(r2)


print()
r1, r2 = summary(rows, 'C: FIXED RULE, all trusted ridges')
nb = sum(1 for o in rows if o['blocked'][0])
print('   storms with land (mask >= 0.5) on the great circle to the buoy: %d of %d; weak (U_max <= 10): %d' % (nb, len(rows), sum(1 for o in rows if o['storm']['weak'])))
print('   distances: A1 median %.0f, A2 median %.0f, A1/A2 median %.3f; A1 > A2 in %d of %d' % (np.median([o['a1']['d'] for o in rows]), np.median([o['a2']['d'] for o in rows]),
      np.median([o['a1']['d'] / o['a2']['d'] for o in rows]), sum(1 for o in rows if o['a1']['d'] > o['a2']['d']), len(rows)))
for stn in ['51004', '51101', '51002']:
    sub = [o for o in rows if o['st'] == stn]
    if sub: summary(sub, 'by buoy ' + stn)
unb = [o for o in rows if not o['blocked'][0]]
summary(unb, 'only storms with no land on the path')
south = [o for o in rows if 120 <= o['dir']['theta'] <= 240]
if south: summary(south, 'only ridges from the south (theta 120..240)')
north = [o for o in rows if o['dir']['theta'] >= 270 or o['dir']['theta'] <= 60]
if north: summary(north, 'only ridges from the north-west/north (theta 270..60)')

# ---- D tests
print('\n===== D TESTS (each re-runs the fixed rule with ONE thing changed) =====')
def rerun(**kw):
    out = []
    for o in rows:
        tc = o['t_c'] + kw.pop('_tshift', 0) if '_tshift' in kw else o['t_c']
        out.append(storm_rule(W, o['st'], o['dir']['theta'] + kw.get('_dtheta', 0), o['f_c'], tc, **{k: v for k, v in kw.items() if not k.startswith('_')}))
    return out
base = [o['storm'] for o in rows]
def cmp(label, st2):
    same = sum(1 for a, b in zip(base, st2) if gc_dist_bearing(a['lat'], a['lon'], b['lat'], b['lon'])[0] <= 1000 and abs(a['t'] - b['t']) <= 24)
    print('   -> same storm as the base rule (centre within 1000 km and 24 h): %d of %d; median |change of r_storm| %.0f km; median change of t_storm %.1f h'
          % (same, len(base), np.median([abs(a['r'] - b['r']) for a, b in zip(base, st2)]), np.median([b['t'] - a['t'] for a, b in zip(base, st2)])))
for label, kw in [('stamp +6 h (field valid six hours after its stamp)', dict(stamp=6.0)), ('stamp +3 h', dict(stamp=3.0)),
                  ('sector 15 deg', dict(sector=15.0)), ('sector 45 deg', dict(sector=45.0)), ('time tolerance 36 h', dict(tol=36.0)), ('time tolerance 9 h', dict(tol=9.0)),
                  ('centre weighted by cell area (cos lat)', dict(areaw=True)), ('weight threshold 15 m/s', dict(uthr=15.0)),
                  ('latitude limit 60', dict(latmax=60.0)), ('latitude limit 75', dict(latmax=75.0)),
                  ('theta +20 deg', dict(_dtheta=20.0)), ('theta -20 deg', dict(_dtheta=-20.0))]:
    st2 = [storm_rule(W, o['st'], o['dir']['theta'] + kw.get('_dtheta', 0), o['f_c'], o['t_c'], **{k: v for k, v in kw.items() if not k.startswith('_')}) for o in rows]
    summary(rows, 'D: ' + label, st2); cmp(label, st2)
print('\n-- PLACEBO: the same rule with t_c moved by whole days (no real swell left then)')
for sh in [-20, -10, -5, 5, 10, 20]:
    st2 = [storm_rule(W, o['st'], o['dir']['theta'], o['f_c'], o['t_c'] + 24.0 * sh) for o in rows]
    st2 = [s for s in st2]
    ok = [i for i, s in enumerate(st2) if s is not None]
    summary([rows[i] for i in ok], 'D: placebo t_c %+d days' % sh, [st2[i] for i in ok])
print('\n-- PLACEBO 2: each ridge matched with the storm found for the NEXT ridge at the same buoy (cyclic)')
for stn in ['51004', '51101', '51002']:
    sub = [o for o in rows if o['st'] == stn]
    if len(sub) > 2:
        summary(sub, 'D: shuffled storms ' + stn, [sub[(i + 1) % len(sub)]['storm'] for i in range(len(sub))])
with open('/home/agent2/swell-referee/year.pkl', 'wb') as fh:
    pickle.dump([{k: v for k, v in o.items()} for o in rows], fh)
print('COUNT', COUNT)
