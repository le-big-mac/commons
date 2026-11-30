"""analyze.py [--with-eclipse] -- what each day's WSPR reports show around the time the Moon's shadow passed (or, on the other days, WOULD have passed).
For every report-group of a day (ten minutes, band, cell of the path's middle, class of distance; from fetch.py) whose cell is one of cells.json (within 400 km
of the centre line): tau = the middle of its ten minutes minus the time the shadow's centre passed that cell.  CORE: |tau| <= 20 minutes.  REFERENCE: 100 to
160 minutes before or after (outside the partial eclipse).  For each band and day:
   ratio  = reports in CORE / reports in REFERENCE
   dsnr   = mean of (SNR - power) over the reports in CORE, less the same over REFERENCE (dB)
   short  = share of the CORE's reports with a path under 500 km, less the same share in REFERENCE
and then each day is held against the OTHER days: R = its ratio over the median of theirs; D = its dsnr less the median of theirs; S likewise for short.
The fourteen days without an eclipse, each treated as if it had had one, are the ruler: they say how far R, D and S stray with no shadow at all."""
import collections, glob, json, os, sys, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.expanduser('~/eclipse-data/wspr/')
cells = {(c['lat'], c['lon']): c['t'] for c in json.load(open(os.path.join(HERE, 'cells.json')))['cells']}
BANDS = {1: '160 m', 3: '80 m', 5: '60 m', 7: '40 m', 10: '30 m', 14: '20 m', 18: '17 m', 21: '15 m', 28: '10 m'}
def day(path):
    acc = collections.defaultdict(lambda: [0, 0.0, 0, 0, 0.0, 0])      # band -> [core n, core sum(snr-p), core short n, ref n, ref sum, ref short n]
    for l in open(path, encoding='utf-8'):
        p = l.rstrip('\n').split('\t')
        if len(p) != 9: continue
        key = (int(p[2]), int(p[3]))
        if key not in cells: continue
        hh, mm = int(p[0][11:13]), int(p[0][14:16]); tau = (hh * 3600 + mm * 60 + 300 - cells[key]) / 60.0; n = int(p[5]); a = acc[int(p[1])]
        if abs(tau) <= 20: a[0] += n; a[1] += n * float(p[8]); a[2] += n * (p[4] == '0')
        elif 100 <= abs(tau) <= 160: a[3] += n; a[4] += n * float(p[8]); a[5] += n * (p[4] == '0')
    out = {}
    for b, a in acc.items():
        if a[0] >= 30 and a[3] >= 30: out[b] = {'core': a[0], 'ref': a[3], 'ratio': a[0] / a[3], 'dsnr': a[1] / a[0] - a[4] / a[3], 'short': a[2] / a[0] - a[5] / a[3]}
    return out
files = sorted(glob.glob(DATA + 'agg-2024-04-*.tsv')); days = {os.path.basename(f)[4:14]: day(f) for f in files if '--with-eclipse' in sys.argv or '2024-04-08' not in f}
res = {}
print('%d days: %s' % (len(days), ' '.join(d[8:] for d in days)))
for b, name in BANDS.items():
    rows = []
    for d in days:
        if b not in days[d]: continue
        oth = [days[o][b] for o in days if o != d and o != '2024-04-08' and b in days[o]]
        if len(oth) < 8: continue
        x = days[d][b]; rows.append((d, x['core'], x['ref'], x['ratio'] / np.median([o['ratio'] for o in oth]), x['dsnr'] - np.median([o['dsnr'] for o in oth]), x['short'] - np.median([o['short'] for o in oth])))
    if not rows: print('%-6s too few reports' % name); continue
    ctl = [r for r in rows if r[0] != '2024-04-08']; R = [r[3] for r in ctl]; D = [r[4] for r in ctl]; S = [r[5] for r in ctl]
    print('%-6s %2d days without an eclipse: reports in the core, middle day %5d | R from %.2f to %.2f | D from %+.1f to %+.1f dB | S from %+.2f to %+.2f' % (name, len(ctl), np.median([r[1] for r in ctl]), min(R), max(R), min(D), max(D), min(S), max(S)))
    res[name] = {'R': [min(R), max(R)], 'D': [min(D), max(D)], 'S': [min(S), max(S)], 'core': float(np.median([r[1] for r in ctl]))}
    for r in rows:
        if r[0] == '2024-04-08':
            print('       THE DAY OF THE ECLIPSE: %d reports in the core, %d in the reference | R %.2f (%s) | D %+.1f dB (%s) | S %+.2f (%s)' % (r[1], r[2], r[3], 'beyond every other day' if r[3] > max(R) or r[3] < min(R) else 'within the other days', r[4], 'beyond every other day' if r[4] > max(D) or r[4] < min(D) else 'within the other days', r[5], 'beyond every other day' if r[5] > max(S) or r[5] < min(S) else 'within the other days'))
            res[name]['eclipse'] = {'core': r[1], 'ref': r[2], 'R': r[3], 'D': r[4], 'S': r[5]}
json.dump(res, open(os.path.join(HERE, 'analyze%s.json' % ('.with-eclipse' if '--with-eclipse' in sys.argv else '.ruler')), 'w'), indent=0)
