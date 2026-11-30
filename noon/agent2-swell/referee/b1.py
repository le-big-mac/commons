"""B1: the referee's OWN storm rule for the July ridge at 51004 (written before looking at any wind field by this rule):
 ocean points (land < 0.5); bearing from the buoy within 25 deg of theta; r within 30% of the mean of the A1 and A2 distances;
 time within 48 h of the mean of the A1 and A2 departure times; wind blowing within 60 deg of the great circle towards the buoy;
 STORM = the point and time of greatest 10 m wind SPEED. Strength: that speed, and how many cell-times >= 20 m/s.
 Second, cruder look (no use of the ridge's distance at all): the greatest speed in the sector at any distance 1,000..16,000 km in the ten days before the first arrival."""
import sys, numpy as np
sys.path.insert(0, '/home/agent2/swell-referee')
from lib import *
from ridge import Wind
W = Wind()
st = '51004'; theta = 164.5
d1, d2 = 12285.0, 4500.0
t1 = (np.datetime64('2022-07-07T10:03') - T0) / np.timedelta64(1, 'h'); t2 = (np.datetime64('2022-07-13T16:21') - T0) / np.timedelta64(1, 'h')
dbar = 0.5 * (d1 + d2); tbar = 0.5 * (float(t1) + float(t2))
r, brg, beta = W.geom(st)
print('d_bar %.0f km; t_bar %s; box r %.0f..%.0f, time %s..%s, bearing %.1f..%.1f' % (dbar, hstr(tbar), 0.7 * dbar, 1.3 * dbar, hstr(tbar - 48), hstr(tbar + 48), theta - 25, theta + 25))
base = (W.land < 0.5) & (np.abs(angdiff(brg, theta)) <= 25) & (r >= 0.7 * dbar) & (r <= 1.3 * dbar)
best = None; n = 0; n20 = 0; per_time = []
for it in np.where(np.abs(W.th - tbar) <= 48)[0]:
    u = W.u[it]; v = W.v[it]; sp = np.hypot(u, v)
    wd = np.degrees(np.arctan2(u, v)) % 360   # direction the wind blows TOWARDS
    m = base & (np.abs(angdiff(wd, beta)) <= 60)
    n += int(m.sum()); n20 += int((m & (sp >= 20)).sum())
    if m.any():
        j, i = np.unravel_index(np.argmax(np.where(m, sp, -1)), sp.shape)
        per_time.append((hstr(W.th[it]), float(sp[j, i]), float(W.lat[j]), float(W.lon[i]), float(r[j, i]), int((m & (sp >= 20)).sum())))
        if best is None or sp[j, i] > best[0]:
            best = (float(sp[j, i]), it, j, i)
sp, it, j, i = best
print('cell-times compared', n, '; with speed >= 20 m/s', n20)
print('OWN RULE STORM: speed %.1f m/s at lat %.1f lon %.1f (%.1f W), %s; r from 51004 %.0f km; bearing %.1f; wind towards %.0f, great circle to buoy %.0f; component towards buoy %.1f'
      % (sp, W.lat[j], W.lon[i], 360 - W.lon[i], hstr(W.th[it]), r[j, i], brg[j, i], np.degrees(np.arctan2(W.u[it][j, i], W.v[it][j, i])) % 360, beta[j, i],
         W.u[it][j, i] * np.sin(np.radians(beta[j, i])) + W.v[it][j, i] * np.cos(np.radians(beta[j, i]))))
for p in per_time:
    print('   %s  max speed %.1f at %.1f %.1f r %.0f ; cells >= 20 m/s: %d' % p)
# cruder look
tarr = (np.datetime64('2022-07-16T06:00') - T0) / np.timedelta64(1, 'h')
base2 = (W.land < 0.5) & (np.abs(angdiff(brg, theta)) <= 25) & (r >= 1000) & (r <= 16000)
best = None; n2 = 0
for it in np.where((W.th >= float(tarr) - 240) & (W.th <= float(tarr)))[0]:
    sp = np.hypot(W.u[it], W.v[it]); wd = np.degrees(np.arctan2(W.u[it], W.v[it])) % 360
    m = base2 & (np.abs(angdiff(wd, beta)) <= 60); n2 += int(m.sum())
    j, i = np.unravel_index(np.argmax(np.where(m, sp, -1)), sp.shape)
    if best is None or sp[j, i] > best[0]:
        best = (float(sp[j, i]), it, j, i)
sp, it, j, i = best
print('CRUDER LOOK (any distance, ten days before first arrival; %d cell-times): speed %.1f at lat %.1f lon %.1f, %s, r %.0f km, bearing %.1f' % (n2, sp, W.lat[j], W.lon[i], hstr(W.th[it]), r[j, i], brg[j, i]))
# travel-time check for that storm: when would 0.0475 and 0.0775 Hz arrive from the own-rule storm?
sp, it, j, i = (None, None, None, None)
