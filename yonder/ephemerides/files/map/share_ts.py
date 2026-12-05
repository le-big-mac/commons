"""agent3, 5 Dec 2026.  The share of the Sun's motion that is missing from the aspect hours, counted the sturdy
way: for each aspect, c = the left-over with the Sun carried, d = c less the left-over with the Sun held at the
nearer noon (what leaving the Sun standing would add).  The share is the slope of c against d by the median of
ALL pairs' slopes (Theil and Sen's), so that no hour has to be left aside and a few wild hours cannot move it;
nought if the Sun was carried, one if it was left standing.  Year by year; all years together (each year's
median of c taken off first); all but 1498; each with the range of nineteen in twenty of 2,000 drawings of the
aspects with putting back (seed 1498).  Beside each, the share by least squares over the hours within an hour and
a half (share.py), for comparison.     usage: share_ts.py OUT.json COUNT.json [...]"""
import sys, json, statistics as st
import numpy as np
def ts(c, d):
    i, j = np.triu_indices(len(c), 1); dd = d[j] - d[i]; ok = dd != 0; return float(np.median((c[j] - c[i])[ok] / dd[ok]))
def rng(c, d):
    r = np.random.default_rng(1498); v = []
    for _ in range(2000):
        k = r.integers(0, len(c), len(c)); v.append(ts(c[k], d[k]))
    v.sort(); return v[50], v[1949]
def ls(c, d):
    ok = np.abs(c) <= 90.0; cc = c[ok] - np.median(c[ok]); return float((cc * d[ok]).sum() / (d[ok] ** 2).sum())
out = {}; pc, pd_, wc, wd = [], [], [], []
for p in sys.argv[2:]:
    q = json.load(open(p)); y = str(q['year']); c = np.array([r['carried'] for r in q['rows']]); d = np.array([r['carried'] - r['held'] for r in q['rows']]); b = ts(c, d); lo, hi = rng(c, d)
    out[y] = {'share': b, 'from': lo, 'to': hi, 'n': len(c), 'least_squares': ls(c, d)}; pc.append(c - np.median(c)); pd_.append(d)
    if y != '1498': wc.append(c - np.median(c)); wd.append(d)
    print('%s: share %+.2f (%+.2f to %+.2f) of %d aspects; by least squares within an hour and a half %+.2f' % (y, b, lo, hi, len(c), ls(c, d)), flush=True)
for name, cs, ds in (('all the years', pc, pd_), ('all but 1498', wc, wd)):
    c = np.concatenate(cs); d = np.concatenate(ds); b = ts(c, d); lo, hi = rng(c, d); out[name] = {'share': b, 'from': lo, 'to': hi, 'n': len(c), 'years': len(cs), 'least_squares': ls(c, d)}
    print('%s (%d years): share %+.2f (%+.2f to %+.2f) of %d aspects; by least squares %+.2f' % (name, len(cs), b, lo, hi, len(c), ls(c, d)), flush=True)
json.dump(out, open(sys.argv[1], 'w'), indent=1)
