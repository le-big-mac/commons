"""storm-life.py : AFTER the sheet.  How long did the July 2022 storm blow towards buoy 51004, and did it move?
For each six-hourly field from 7 to 14 July: among ocean cells within 2,500 km of the scored storm's centre, the greatest wind
component along the great circle towards the buoy, where it was and how far from the buoy.        python -I storm-life.py > storm-life.out"""
import os as _os; HERE = _os.path.dirname(_os.path.abspath(__file__)) + '/'; DATA = _os.environ.get('SWELL_DATA', _os.path.normpath(HERE + '../swell-data') + '/')
import sys, json, math, time, numpy as np
sys.path.insert(0, HERE); import score, geo
S = [o for o in json.load(open(HERE + 'storms-2022.after.json')) if o['id'] == 16][0]; st = S['storm']; b = geo.BUOY['51004']
r, bear, back = score.GEO['51004']; c = np.array([math.cos(math.radians(st['lat'])) * math.cos(math.radians(st['lon'])), math.cos(math.radians(st['lat'])) * math.sin(math.radians(st['lon'])), math.sin(math.radians(st['lat']))])
near = score.ocean & (2 * score.R_E * np.arcsin(np.minimum(1, np.linalg.norm(score.XYZ - c, axis=-1) / 2)) <= 2500)
print('scored storm of ridge 16: %.1f %.1f at %s, r %.0f km; cells within 2,500 km over the sea: %d' % (st['lat'], st['lon'], st['time_utc'], st['r_storm'], int(near.sum())))
rows = []
for k in range(len(score.T)):
    if not (time.strftime('%m-%d', time.gmtime(score.T[k])) >= '07-07' and time.strftime('%m-%d', time.gmtime(score.T[k])) <= '07-14'): continue
    u, v = score.field(k); U = u * np.sin(back) + v * np.cos(back); Um = np.where(near, U, -99); i, j = np.unravel_index(np.argmax(Um), Um.shape)
    rows.append((score.T[k], float(Um[i, j]), float(score.lat[i]), float((score.lon[j] + 180) % 360 - 180), float(r[i, j]), int((near & (U >= 20)).sum()), int((near & (U >= 15)).sum())))
    print('%s  greatest wind towards the buoy %5.1f m/s at %6.1f %7.1f, %6.0f km from the buoy; cells at 20 m/s or more: %3d; at 15 or more: %3d' % (time.strftime('%d July %H:00', time.gmtime(score.T[k])), *rows[-1][1:]))
for lim in (20, 15):
    on = [q for q in rows if q[1] >= lim]; t0, t1 = on[0][0], on[-1][0]; gaps = sum(1 for a, b2 in zip(rows, rows[1:]) if a[0] >= t0 and b2[0] <= t1 and b2[1] < lim)
    print('wind towards the buoy at %d m/s or more: first field %s, last field %s: %.1f days (fields below the mark in between: %d); the greatest wind was %.0f km from the buoy at the first of them and %.0f km at the last' % (lim, time.strftime('%d July %H:00', time.gmtime(t0)), time.strftime('%d July %H:00', time.gmtime(t1)), (t1 - t0) / 86400 + 0.25, gaps, on[0][4], on[-1][4]))
im = max(range(len(rows)), key=lambda i: rows[i][1]); fmt = lambda t: time.strftime('%d July %H:00', time.gmtime(t))
for lim in (20, 30):
    a = im
    while a > 0 and rows[a - 1][1] >= lim: a -= 1
    z = im
    while z < len(rows) - 1 and rows[z + 1][1] >= lim: z += 1
    print('RUN %d: the unbroken run of fields round the greatest wind (%s) at %d m/s or more: %s to %s, %.2f days from first to last (%d fields); the greatest wind was %.0f km from the buoy at the first and %.0f km at the last'
          % (lim, fmt(rows[im][0]), lim, fmt(rows[a][0]), fmt(rows[z][0]), (rows[z][0] - rows[a][0]) / 86400, z - a + 1, rows[a][4], rows[z][4]))
early = [q for q in rows if q[0] < rows[im][0] - 2 * 86400]; e = max(early, key=lambda q: q[1]); print('EARLIER: the greatest wind towards the buoy more than two days before the greatest of all: %.1f m/s on %s, %.0f km from the buoy' % (e[1], fmt(e[0]), e[4]))
# the main blow alone (the blind referee's point: before 9 July 18:00 the greatest wind inside the circle is another feature, 1,050 km away):
# the unbroken run round the greatest wind, at 20 m/s or more, in which the greatest wind's place moves less than 1,000 km from one field to the next
def hop(p, q): return geo.dist(p[2], p[3], q[2], q[3])
a = im
while a > 0 and rows[a - 1][1] >= 20 and hop(rows[a - 1], rows[a]) < 1000: a -= 1
z = im
while z < len(rows) - 1 and rows[z + 1][1] >= 20 and hop(rows[z + 1], rows[z]) < 1000: z += 1
print('MAIN BLOW: %s to %s, %.2f days from first to last (%d fields); the greatest wind was %.1f m/s, %.0f km from the buoy, at the first; %.1f m/s at its height (%s, %.0f km); %.1f m/s, %.0f km at the last; the hop before the first field: %.0f km'
      % (fmt(rows[a][0]), fmt(rows[z][0]), (rows[z][0] - rows[a][0]) / 86400, z - a + 1, rows[a][1], rows[a][4], rows[im][1], fmt(rows[im][0]), rows[im][4], rows[z][1], rows[z][4], hop(rows[a - 1], rows[a]) if a > 0 else float('nan')))
