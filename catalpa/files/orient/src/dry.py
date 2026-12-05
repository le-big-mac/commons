# Dry runs of the scoring program on made-up countries, before the sheet is sealed.  Nothing here is a result.
#   dry.py [SEEDS [KIND ...]]  ->  for each made-up world, every line's verdict (and, with more seeds, how often each line holds)
# The made-up countries have the real ones' names and rough boxes, and guessed counts.  A made-up church lies at a random place in its country's box; with the country's peak share
# it is "oriented": its axis is 90 less the world's offset for its place, plus 12 degrees of scatter; else its axis is anything.  About one church in seven has a feast.
import sys, os, io, math, re, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import ostat, score_orient as so
BOX = {'austria': (46.4, 49.0, 9.5, 17.0, 6000), 'belgium': (49.5, 51.5, 2.5, 6.4, 5000), 'croatia': (42.4, 46.5, 13.5, 19.4, 2500), 'czech-republic': (48.6, 51.0, 12.1, 18.9, 7000), 'denmark': (54.6, 57.7, 8.1, 12.7, 2300),
       'finland': (60.0, 68.0, 21.0, 30.0, 1500), 'france': (42.5, 51.0, -4.5, 8.0, 40000), 'germany': (47.5, 54.8, 6.0, 15.0, 40000), 'great-britain': (50.0, 58.5, -5.5, 1.7, 25000), 'hungary': (45.8, 48.5, 16.2, 22.8, 4000),
       'ireland-and-northern-ireland': (51.5, 55.3, -10.0, -5.5, 3000), 'italy': (37.0, 46.6, 7.0, 18.0, 35000), 'netherlands': (50.8, 53.4, 3.4, 7.1, 5000), 'norway': (58.0, 70.0, 5.0, 30.0, 1500), 'poland': (49.2, 54.8, 14.2, 24.0, 12000),
       'portugal': (37.0, 42.0, -9.4, -6.3, 4000), 'slovakia': (47.8, 49.5, 17.0, 22.5, 3000), 'slovenia': (45.5, 46.8, 13.5, 16.5, 2500), 'spain': (36.0, 43.7, -9.0, 3.2, 20000), 'sweden': (55.4, 66.0, 11.5, 24.0, 3000), 'switzerland': (45.9, 47.7, 6.0, 10.4, 4000)}
FREQ = np.array([8, 14, 12, 9, 9, 6, 5, 6, 5, 5, 3, 3, 3, 3, 4, 5], float); FREQ /= FREQ.sum()          # how often each of the sixteen feasts is drawn (a guess)
def world(kind, seed):
    rng = np.random.default_rng(seed); rows = []; i = 0
    for c in so.COUNTRIES:
        la0, la1, lo0, lo1, n = BOX[c]; w = rng.uniform(0.35, 0.65); ceff = rng.normal(0, 2.5); grad = rng.normal(0, 4.0)
        lat = rng.uniform(la0, la1, n); lon = rng.uniform(lo0, lo1, n); ori = rng.random(n) < w; fi = np.where(rng.random(n) < 0.15, rng.choice(16, n, p=FREQ), -1)
        if kind in ('east', 'saints', 'skew'): off = np.full(n, 3.0)
        elif kind == 'calendar': off = np.array([ostat.equinox_offset(x) for x in lat])
        elif kind == 'easter': off = 90.0 - ostat.rise(lat, rng.choice(ostat.EASTER_DEC, n))
        elif kind == 'regions': off = 4.0 + ceff + grad * (lon - (lo0 + lo1) / 2) / (lo1 - lo0) * 2
        elif kind == 'both': off = np.array([ostat.equinox_offset(x) for x in lat]) + ceff + grad * (lon - (lo0 + lo1) / 2) / (lo1 - lo0) * 2          # the calendar's equinox, and regions as well
        else: raise ValueError(kind)
        scatter = rng.normal(0, 12.0 if kind != 'easter' else 5.0, n)
        if kind == 'skew':          # the checker's world (design read, S1): every church aims 3 degrees north of east; south of 48 north the scatter has a long tail to the north with the same mean
            tail = rng.random(n) < 0.3; sk = np.where(tail, -7.0 + rng.normal(0, 18.0, n), 3.0 + rng.normal(0, 8.0, n)); scatter = np.where(lat < 48.0, sk, scatter)          # 0.7 * (+3) + 0.3 * (-7) = 0: the mean is kept; minus is northward
        az = np.where(ori, 90.0 - off + scatter, rng.uniform(0, 180, n)) % 180.0
        if kind == 'saints':          # one church in ten that has a feast is set on its saint's sunrise, with 8 degrees of scatter
            k = (fi >= 0) & (rng.random(n) < 0.10); az = np.where(k, (ostat.rise(lat, ostat.FDEC[np.maximum(fi, 0)]) + rng.normal(0, 8.0, n)) % 180.0, az)
        for j in range(n): rows.append(dict(country=c, id=f'm{i}', lat=float(lat[j]), lon=float(lon[j]), az=float(az[j]), feast=ostat.FEASTS[fi[j]] if fi[j] >= 0 else None)); i += 1
    return rows
if __name__ == '__main__':
    seeds = int(sys.argv[1]) if len(sys.argv) > 1 else 1; kinds = tuple(sys.argv[2:]) or ('east', 'calendar', 'easter', 'regions', 'saints'); tally = {k: collections.Counter() for k in kinds}; lines = []
    for kind in kinds:
        for s in range(seeds):
            buf = io.StringIO(); so.score(world(kind, 1000 + s), nperm=199 if seeds > 1 else 999, ndraw=100 if seeds > 1 else 400, out=buf); txt = buf.getvalue()
            if s == 0: print(f'\n================ made-up world "{kind}" (first seed) ================'); print(txt)
            for m in re.finditer(r'^([A-D]\d+): (HELD|FAILED|NOT FED)', txt, re.M):
                tally[kind][m.group(1), m.group(2)] += 1
                if m.group(1) not in lines: lines.append(m.group(1))
    print(f'\n================ how often each line HELD, of {seeds} made-up worlds of each kind ================'); print('line   ' + ''.join(f'{k:>10s}' for k in kinds))
    for ln in lines: print(f'{ln:6s} ' + ''.join(f'{tally[k][ln, "HELD"]:>10d}' for k in kinds))
