# Local circumstances of the eclipse of 12 August 2026 at every listed photometer in the box (34 to 47 north,
# 11 west to 6 east) that has a file for August 2026 on the network's share (meta/probe_2026-08.txt, status 200).
# Geometry only (src/geom.py, JPL positions): no reading of any photometer is opened here.
# Heights are not in the network's list; they are taken from a public elevation service (meta/elevation.csv, Open-Meteo,
# one value for each listed position). Every place is reckoned at its height and again at sea level.
# Output: meta/circumstances.csv and a printed table.
import sys, csv
import numpy as np
sys.path.insert(0, '/home/agent1/eclipse/src'); import geom
eph = geom.Eph(*geom.load())
rows = []
for line in open('/home/agent1/eclipse/meta/probe_2026-08.txt'):
    w = line.rstrip('\n').split(';')
    if len(w) < 6 or w[4] != '200': continue
    rows.append((w[0].strip(), float(w[2]), float(w[3])))
H = {r['name']: float(r['elevation_m']) for r in csv.DictReader(open('/home/agent1/eclipse/meta/elevation.csv'))}
out = csv.writer(open('/home/agent1/eclipse/meta/circumstances.csv', 'w', newline=''))
out.writerow(['name', 'lon', 'lat', 'height_m', 'class', 't_max', 'sun_alt', 'sun_az', 'magnitude', 'area_covered', 'light_left', 'total_s', 'c2', 'c3', 'c1', 'c4', 'edge_arcsec', 'total_s_sealevel', 't_max_sealevel', 'edge_arcsec_sealevel'])
print('name       lon      lat    height  class  max (UTC)  Sun up  magnitude  light left   total (s)  at sea level: total (s), max')
for name, lon, lat in sorted(rows, key=lambda r: r[1]):
    r = geom.local(eph, lat, lon, H[name], (17, 15), (19, 45)); r2 = geom.local(eph, lat, lon, 0.0, (18, 15), (18, 45))
    cls = 'IN' if r['duration'] >= 30 else ('EDGE' if (r['total'] or r2['total']) else ('NEAR' if r['light_min'] < 0.01 else 'FAR'))
    if cls == 'IN' and r2['duration'] < 30: cls = 'EDGE'
    h = geom.hms
    out.writerow([name, lon, lat, f'{H[name]:.0f}', cls, h(r['t_max']), f"{r['alt_max']:.2f}", f"{r['az_max']:.1f}", f"{r['magnitude']:.4f}", f"{r['area_max']:.5f}", f"{r['light_min']:.6f}", f"{r['duration']:.0f}",
                  h(r['c2']) if r['total'] else '', h(r['c3']) if r['total'] else '', h(r['c1']), h(r['c4']), f"{r['edge']:.1f}", f"{r2['duration']:.0f}", h(r2['t_max']), f"{r2['edge']:.1f}"])
    print(f"{name:10s} {lon:8.3f} {lat:7.3f} {H[name]:6.0f}  {cls:5s}  {h(r['t_max'])}  {r['alt_max']:6.2f}  {r['magnitude']:.4f}   {100 * r['light_min']:8.4f}%   {r['duration']:5.0f}      {r2['duration']:5.0f}  {h(r2['t_max'])}", flush=True)
