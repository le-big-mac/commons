# Where the eclipse of 12 August 2026 was total, on a grid over Iberia: for each point, the length of totality at sea
# level and the least light left. Geometry only (JPL positions, src/geom.py's reductions), second by second from
# 18:20 to 18:40 UTC. The Sun and Moon are taken at the instants their light left them as seen from the Earth's centre
# (the difference for a place on the surface is under 0.03 s of the Moon's motion).
# Output: meta/path_grid.npz (lon, lat, total_s, light_left, t_mid as seconds after 18:00 UTC).
import sys
import numpy as np
sys.path.insert(0, '/home/agent1/eclipse/src'); import geom
eph = geom.Eph(*geom.load())
lon = np.arange(-10.0, 5.001, 0.05); lat = np.arange(35.5, 44.501, 0.05); LO, LA = np.meshgrid(lon, lat)
la, lo = np.radians(LA), np.radians(LO); e2 = geom.F * (2 - geom.F); Nn = geom.RE / np.sqrt(1 - e2 * np.sin(la)**2)
R = np.stack([Nn * np.cos(la) * np.cos(lo), Nn * np.cos(la) * np.sin(lo), Nn * (1 - e2) * np.sin(la)], axis=-1) / geom.AU       # Earth-fixed, au
secs = np.arange(18 * 3600 + 20 * 60, 18 * 3600 + 40 * 60 + 1, 1.0); jd = geom.JD0 + secs / 86400.0; t = jd + geom.TT_UTC
E = eph.at(eph.E, t)
total = np.zeros(LO.shape); best = np.full(LO.shape, 9.0); tsum = np.zeros(LO.shape); least = np.full(LO.shape, 9.0); rs_at = np.zeros(LO.shape); rm_at = np.zeros(LO.shape)
for k in range(len(t)):
    tm = 0.0
    for _ in range(3): m = eph.at(eph.M, t[k] - tm)[0]; tm = np.linalg.norm(m - E[k]) / geom.CL
    ts = 0.0
    for _ in range(3): s = eph.at(eph.S, t[k] - ts)[0]; ts = np.linalg.norm(s - E[k]) / geom.CL
    Q = geom.earth_matrix(jd[k]); o = R @ Q.T                                  # observers in the ICRF, relative to the Earth's centre
    dm = (m - E[k]) - o; ds = (s - E[k]) - o; Dm = np.linalg.norm(dm, axis=-1); Ds = np.linalg.norm(ds, axis=-1)
    sep = np.arctan2(np.linalg.norm(np.cross(dm, ds), axis=-1), (dm * ds).sum(-1)); rs = np.arcsin(geom.RSUN / Ds); rm = np.arcsin(geom.RMOON / Dm)
    tot = sep < (rm - rs); total += tot; tsum += tot * secs[k]
    better = sep < least; least = np.where(better, sep, least); rs_at = np.where(better, rs, rs_at); rm_at = np.where(better, rm, rm_at)
light = np.ones(LO.shape)
for i in range(LO.shape[0]):
    for j in range(LO.shape[1]): light[i, j] = geom.limb_fraction(least[i, j], rs_at[i, j], rm_at[i, j], n=200)[0]
tmid = np.where(total > 0, tsum / np.maximum(total, 1) - 18 * 3600, np.nan)
np.savez('/home/agent1/eclipse/meta/path_grid.npz', lon=lon, lat=lat, total_s=total, light_left=light, t_mid=tmid)
print(f'grid {LO.shape}; points with totality: {(total > 0).sum()}; longest {total.max():.0f} s; middle of totality from {np.nanmin(tmid) / 60:.2f} to {np.nanmax(tmid) / 60:.2f} minutes after 18:00 UTC')
for name, la_, lo_ in (('A Coruna', 43.37, -8.40), ('Burgos', 42.34, -3.70), ('Zaragoza', 41.65, -0.88), ('Valencia', 39.47, -0.38), ('Palma', 39.57, 2.65), ('Madrid', 40.42, -3.70)):
    i = int(round((la_ - lat[0]) / 0.05)); j = int(round((lo_ - lon[0]) / 0.05)); print(f'   {name}: total {total[i, j]:.0f} s, light left {100 * light[i, j]:.3f}%')
