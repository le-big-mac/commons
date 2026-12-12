# looks.py KL-FOLDER STATIONS.tsv : three looks named in the sheet before the seal and NOT scored: does the warmest day
# move when it is found another way?  For every station that qualifies (mean temperature, 1991 to 2020):
#   (a) three waves instead of two in the fitted curve;
#   (b) no fitted curve: the highest point of the year's curve after a running mean over 31 days (round the year's end);
#   (c) the two waves fitted to the first fifteen years (1991-2005) and to the last fifteen (2006-2020) apart.
# And (d): the islands and summits that do NOT qualify (fewer than 28 years that count) but have at least 15 such years,
#   measured the sealed way on the years they have, each named with its number of years.
# It prints the medians over all stations and over the three groups, and how the stations' order by (a) and (b) agrees with
# the sealed measure's (rank correlation).
import math, os, statistics, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import clim, score
folder = sys.argv[1]; rows = score.read(sys.argv[2]); S = lambda r: score.num(r, 'TMK_1991_summer_lag')
allr = [r for r in rows if S(r) is not None]; files = dict((f.split('_')[2], f) for f in os.listdir(folder) if f.endswith('_hist.zip'))
T = np.arange(365); W = clim.W
X3 = np.column_stack([np.ones(365)] + [f(k * W * T) for k in (1, 2, 3) for f in (np.cos, np.sin)]); P3 = np.linalg.pinv(X3)
G = clim.G; XG3 = np.column_stack([np.ones(len(G))] + [f(k * W * G) for k in (1, 2, 3) for f in (np.cos, np.sin)])
out = {}
for r in allr:
    vals = clim.read_station(os.path.join(folder, files[r['id']]))['TMK']; ys = clim.years_that_count(vals, 1991, 2020)
    curve = np.nanmean(np.array([vals[y] for y in ys]), axis=0)
    a = clim.lag(float(G[int(np.argmax(XG3 @ (P3 @ curve)))]), clim.JUN21)
    run = np.convolve(np.concatenate([curve[-15:], curve, curve[:15]]), np.ones(31) / 31, mode='valid'); b = clim.lag(float(np.argmax(run)), clim.JUN21)
    h = []
    for y0, y1 in ((1991, 2005), (2006, 2020)):
        yy = [y for y in ys if y0 <= y <= y1]; c = np.nanmean(np.array([vals[y] for y in yy]), axis=0) if len(yy) >= 13 else None
        h.append(clim.lag(clim.fit(c)[0], clim.JUN21) if c is not None and not np.isnan(c).any() else None)
    out[r['id']] = (S(r), a, b, h[0], h[1])
med = statistics.median
def group(name, ids):
    v = [out[i] for i in ids if i in out]
    if not v: return
    print('%-28s %3d stations: sealed measure %.2f; (a) three waves %.2f; (b) running mean of 31 days %.2f; (c) 1991-2005 %s, 2006-2020 %s' % (name, len(v), med([x[0] for x in v]), med([x[1] for x in v]), med([x[2] for x in v]),
          '%.2f' % med([x[3] for x in v if x[3] is not None]) if any(x[3] is not None for x in v) else 'none', '%.2f' % med([x[4] for x in v if x[4] is not None]) if any(x[4] is not None for x in v) else 'none'))
print('median summer lag in days after 21 June, found four ways:')
group('all stations', [r['id'] for r in allr]); group('islands', list(score.ISLANDS)); group('summits', list(score.SUMMITS))
group('inland low', [r['id'] for r in allr if r['id'] not in score.ISLANDS and float(r['height_m']) < 300 and float(r['lat']) < 53.0])
ids = sorted(out); s0 = [out[i][0] for i in ids]
print('rank correlation of the stations\' order by the sealed measure with their order by (a): %.3f; by (b): %.3f' % (score.spearman(s0, [out[i][1] for i in ids]), score.spearman(s0, [out[i][2] for i in ids])))
print('largest change of a station\'s summer lag from the sealed measure to (a): %.2f days; to (b): %.2f days' % (max(abs(out[i][1] - out[i][0]) for i in ids), max(abs(out[i][2] - out[i][0]) for i in ids)))
print('(d) islands and summits that do not qualify, on the years they have (15 or more):')
for title, grp in (('island', score.ISLANDS), ('summit', score.SUMMITS)):
    for sid, name in sorted(grp.items(), key=lambda kv: kv[1]):
        if sid in out or sid not in files: continue
        m = clim.measures(clim.read_station(os.path.join(folder, files[sid]))['TMK'], 1991, 2020, need=15)
        print('   %s %s: %s' % (title, name, 'summer lag %.2f days, winter lag %.2f, on %d years, spread %.2f' % (m['summer'], m['winter'], m['years'], m['spread']) if m else 'fewer than 15 years that count'))
