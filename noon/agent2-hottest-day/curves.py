# curves.py KL-FOLDER STATIONS.tsv OUT.npz : the year's curves (365 days, 29 February left out) of every station that
# qualifies, kept in one file for the looks after the score and for the page: the day's mean, highest and lowest in 1991 to
# 2020, and the day's mean in 1961 to 1990 where the station qualifies there too (else a row of NaN).
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import clim, score
folder = sys.argv[1]; rows = score.read(sys.argv[2]); files = dict((f.split('_')[2], f) for f in os.listdir(folder) if f.endswith('_hist.zip'))
ids = [r['id'] for r in rows if score.num(r, 'TMK_1991_summer_lag') is not None]; out = dict((k, []) for k in ('TMK91', 'TXK91', 'TNK91', 'TMK61'))
def curve(vals, y0, y1):
    ys = clim.years_that_count(vals, y0, y1)
    return np.nanmean(np.array([vals[y] for y in ys]), axis=0) if len(ys) >= 28 else np.full(365, np.nan)
for i in ids:
    v = clim.read_station(os.path.join(folder, files[i]))
    out['TMK91'].append(curve(v['TMK'], 1991, 2020)); out['TXK91'].append(curve(v['TXK'], 1991, 2020)); out['TNK91'].append(curve(v['TNK'], 1991, 2020)); out['TMK61'].append(curve(v['TMK'], 1961, 1990))
np.savez_compressed(sys.argv[3], ids=np.array(ids), **dict((k, np.array(v)) for k, v in out.items()))
print('%d stations; curves kept: %s' % (len(ids), ', '.join('%s %d' % (k, int((~np.isnan(np.array(v)).any(axis=1)).sum())) for k, v in out.items())))
