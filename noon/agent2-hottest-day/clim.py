# clim.py KL-FOLDER STATIONS.txt OUT.tsv [count] : for every station file in the folder, when in the year its warmest and its
# coldest day fall, from the daily values of 1991 to 2020 (and of 1961 to 1990 where the file has them).
#
# For a station, a period of thirty years and one of the three daily temperatures (TMK the day's mean, TXK its highest,
# TNK its lowest):
#   - a year COUNTS if at most 10 of its days lack the value (the file writes -999 for a value that lacks);
#   - the station QUALIFIES if at least 28 of the 30 years count;
#   - the YEAR'S CURVE is, for each of the 365 calendar days (29 February is left out), the mean of that day's values over
#     the years that count;
#   - a curve of five terms is fitted to it by least squares: a constant, and one wave a year and one wave half a year long
#     (cosine and sine of each);
#   - the WARMEST DAY is where the fitted curve is highest, the COLDEST DAY where it is lowest (found on a grid of a
#     hundredth of a day);
#   - the SUMMER LAG is the warmest day less 21 June, the WINTER LAG the coldest day less 21 December, in days;
#   - the ONE-WAVE LAG is the same with the yearly wave alone (its crest less 21 June), the measure of the papers;
#   - the SPREAD of the warmest day (and of the coldest): the years that count are drawn again 200 times with replacement
#     (seed 1), and the standard deviation of the day over the draws is given.
# With "count" as a fourth word only the numbers of stations that qualify are printed, and no lag is worked out.
import io, math, os, re, sys, zipfile
import numpy as np
os.environ.setdefault('OMP_NUM_THREADS', '1')
DAYS = [(m, d) for m, n in zip(range(1, 13), (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)) for d in range(1, n + 1)]
IDX = dict((md, k) for k, md in enumerate(DAYS)); JUN21 = IDX[(6, 21)]; DEC21 = IDX[(12, 21)]
T = np.arange(365); W = 2 * math.pi / 365
X2 = np.column_stack([np.ones(365), np.cos(W * T), np.sin(W * T), np.cos(2 * W * T), np.sin(2 * W * T)])
PINV2 = np.linalg.pinv(X2)
G = np.arange(0, 365, 0.01); XG = np.column_stack([np.ones(len(G)), np.cos(W * G), np.sin(W * G), np.cos(2 * W * G), np.sin(2 * W * G)])
PERIODS = ((1991, 2020), (1961, 1990)); VARS = ('TMK', 'TXK', 'TNK')

def read_station(path):
    """the daily values of one file: {var: {year: array of 365, nan where the value lacks}}"""
    z = zipfile.ZipFile(path); name = [n for n in z.namelist() if n.startswith('produkt_klima_tag')]; assert len(name) == 1, name
    lines = z.read(name[0]).decode('latin-1').split('\n'); head = [h.strip() for h in lines[0].split(';')]
    col = dict((h, k) for k, h in enumerate(head)); assert all(v in col for v in VARS) and 'MESS_DATUM' in col, head
    out = dict((v, {}) for v in VARS)
    for line in lines[1:]:
        f = line.split(';')
        if len(f) < len(head) - 1: continue
        date = f[col['MESS_DATUM']].strip(); y, m, d = int(date[:4]), int(date[4:6]), int(date[6:8])
        if (m, d) not in IDX or not (1961 <= y <= 2020): continue
        for v in VARS:
            x = float(f[col[v]])
            if x > -99:
                if y not in out[v]: out[v][y] = np.full(365, np.nan)
                out[v][y][IDX[(m, d)]] = x
    return out

def years_that_count(vals, y0, y1):
    return [y for y in range(y0, y1 + 1) if y in vals and int(np.isnan(vals[y]).sum()) <= 10]

def fit(curve):
    """(warmest day, coldest day, crest of the yearly wave alone, half-range of the yearly wave, mean) of a year's curve"""
    c = PINV2 @ curve; g = XG @ c
    warm = float(G[int(np.argmax(g))]); cold = float(G[int(np.argmin(g))])
    crest = (math.atan2(c[2], c[1]) / W) % 365; amp = math.hypot(c[1], c[2])
    return warm, cold, crest, amp, float(c[0])

def lag(day, start):
    x = (day - start) % 365
    return x if x < 182.5 else x - 365

def measures(vals, y0, y1, boots=200, need=28):
    ys = years_that_count(vals, y0, y1)
    if len(ys) < need: return None
    M = np.array([vals[y] for y in ys]); curve = np.nanmean(M, axis=0); assert not np.isnan(curve).any()
    warm, cold, crest, amp, mean = fit(curve)
    rng = np.random.default_rng(1); ws = []; cs = []
    for _ in range(boots):
        pick = rng.integers(0, len(ys), len(ys)); cb = np.nanmean(M[pick], axis=0)
        if np.isnan(cb).any(): continue
        fb = fit(cb); ws.append(lag(fb[0], JUN21)); cs.append(lag(fb[1], DEC21))
    return dict(years=len(ys), summer=lag(warm, JUN21), winter=lag(cold, DEC21), onewave=lag(crest, JUN21), amp=amp, mean=mean, spread=float(np.std(ws)), wspread=float(np.std(cs)), curve=curve)

def stations(path):
    """the station list: id -> (height in metres, latitude, longitude, name, state)"""
    out = {}
    for line in open(path, encoding='latin-1').read().split('\n')[2:]:
        m = re.match(r'(\d{5}) (\d{8}) (\d{8})\s+(-?\d+)\s+(-?[\d.]+)\s+(-?[\d.]+) (.{41})(.*)', line)
        if m: out[m.group(1)] = (int(m.group(4)), float(m.group(5)), float(m.group(6)), m.group(7).strip(), m.group(8).split('  ')[0].strip())
    return out

if __name__ == '__main__':
    folder, stlist, outp = sys.argv[1], sys.argv[2], sys.argv[3]; count_only = len(sys.argv) > 4 and sys.argv[4] == 'count'
    st = stations(stlist); files = sorted(f for f in os.listdir(folder) if f.endswith('_hist.zip'))
    rows = []; tally = {}
    for f in files:
        sid = f.split('_')[2]; vals = read_station(os.path.join(folder, f)); row = [sid] + [str(x) for x in st[sid]]
        for (y0, y1) in PERIODS:
            for v in VARS:
                key = '%s %d-%d' % (v, y0, y1)
                if count_only:
                    ok = len(years_that_count(vals[v], y0, y1)) >= 28; tally[key] = tally.get(key, 0) + (1 if ok else 0); continue
                m = measures(vals[v], y0, y1)
                tally[key] = tally.get(key, 0) + (1 if m else 0)
                row += ['%d' % m['years'], '%.2f' % m['summer'], '%.2f' % m['winter'], '%.2f' % m['onewave'], '%.3f' % m['amp'], '%.3f' % m['mean'], '%.2f' % m['spread'], '%.2f' % m['wspread']] if m else [''] * 8
        rows.append(row)
    print('%d station files; qualifying, by temperature and period: %s' % (len(files), '; '.join('%s: %d' % kv for kv in sorted(tally.items()))))
    if not count_only:
        head = ['id', 'height_m', 'lat', 'lon', 'name', 'state'] + ['%s_%d_%s' % (v, y0, q) for (y0, y1) in PERIODS for v in VARS for q in ('years', 'summer_lag', 'winter_lag', 'onewave_lag', 'amp', 'mean', 'spread', 'winter_spread')]
        open(outp, 'w', encoding='utf-8').write('\t'.join(head) + '\n' + '\n'.join('\t'.join(r) for r in rows) + '\n'); print('written:', outp)
