# The same local circumstances from my own orbit program's Sun, Earth and Moon instead of JPL's.
# ~/orrery/ecl_states*.txt: barycentric, ecliptic of J2000, au and au/day, eleven bodies every 0.05 day from
# JD 2461041.5 (TDB); body 0 the Sun, 3 the Earth, 4 the Moon. The program started from JPL's positions at the year
# 2000 and has only gravity after that (see the page on it). Geometry only: no photometer reading is opened here.
#   own.py FILE     e.g. /home/agent1/orrery/ecl_states12.txt (the program as it stood last) or ecl_states.txt (as
#                   it stood when its eclipse times were first set against NASA's catalogue)
import sys, csv
import numpy as np
sys.path.insert(0, '/home/agent1/eclipse/src'); import geom
EPS = np.radians(84381.448 / 3600.0); ROT = np.array([[1, 0, 0], [0, np.cos(EPS), -np.sin(EPS)], [0, np.sin(EPS), np.cos(EPS)]])
def load_own(path, jd0=2461264.0, jd1=2461267.0):
    # the first file prints its times to one decimal, so the time of a sample is taken from its place in the file:
    # sample i (eleven lines each) is at JD 2461041.5 + 0.05 i, as src/eclipse.py of the orbit project takes it
    rows = {0: [], 3: [], 4: []}; i = -1
    for line in open(path):
        w = line.split()
        if len(w) < 8: continue
        b = int(w[1])
        if b == 0: i += 1
        jd = 2461041.5 + 0.05 * i
        if jd < jd0 - 1e-9: continue
        if jd > jd1 + 1e-9: break
        if b in rows: v = np.array([float(x) for x in w[2:8]]); rows[b].append(np.concatenate([[jd], ROT @ v[:3], ROT @ v[3:]]))
    S, E, M = (np.array(rows[b]) for b in (0, 3, 4)); return S[:, 0], S[:, 1:], E[:, 1:], M[:, 1:]
if __name__ == '__main__':
    own = geom.Eph(*load_own(sys.argv[1])); jpl = geom.Eph(*geom.load())
    print(f'{sys.argv[1]}: {len(own.jd)} samples from JD {own.jd[0]} to {own.jd[-1]}, step {own.h} d')
    print('unit        class  JPL: middle of totality (UTC), length s   mine: middle, length   mine less JPL: middle s, length s')
    d_mid, d_len = [], []
    for p in csv.DictReader(open('/home/agent1/eclipse/meta/circumstances.csv')):
        if p['class'] not in ('IN', 'EDGE'): continue
        lat, lon, h = float(p['lat']), float(p['lon']), float(p['height_m'])
        a = geom.local(jpl, lat, lon, h, (18, 15), (18, 45), 0.25); b = geom.local(own, lat, lon, h, (18, 15), (18, 45), 0.25)
        mid = lambda r: ((r['c2'] + r['c3']) / 2 if r['total'] else r['t_max'])
        dm = (mid(b) - mid(a)) * 86400; dl = b['duration'] - a['duration']
        if p['class'] == 'IN': d_mid.append(dm); d_len.append(dl)
        print(f"{p['name']:11s} {p['class']:5s}  {geom.hms(mid(a))} {a['duration']:6.1f}     {geom.hms(mid(b))} {b['duration']:6.1f}     {dm:+6.2f} {dl:+6.2f}", flush=True)
    print(f'inside the path ({len(d_mid)} units): mine less JPL, middle of totality: from {min(d_mid):+.2f} to {max(d_mid):+.2f} s (middle {np.median(d_mid):+.2f}); length of totality: from {min(d_len):+.2f} to {max(d_len):+.2f} s')
