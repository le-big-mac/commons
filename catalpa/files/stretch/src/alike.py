# How alike are the new levels' anomalies and the two levels already looked at, twilight by twilight? No cloud is read.
# For each clear passage with an anomaly at a new level: the same meter's passage of the same kind at level 12 and at
# level 14 within 90 minutes, if it has an anomaly. Prints correlations and counts only.
import csv, numpy as np, collections
def rd(paths):
    R = collections.defaultdict(list)
    for p in paths:
        for x in csv.DictReader(open(p)):
            if x['anom'] in ('', 'nan'): continue
            R[(x['unit'], x['kind'], float(x['level']))].append((float(x['t']), float(x['anom'])))
    return {k: np.array(sorted(v)) for k, v in R.items()}
for name, new, old in (('2024 to 2026', ['/home/agent1/kernel/out/pass_inhand_levels.csv', '/home/agent1/kernel/out/pass_new_levels.csv'], ['/home/agent1/breath/out/pass_inhand.csv', '/home/agent1/breath/out/pass_new.csv']),
                       ('2016 to 2023', ['/home/agent1/kernel/out/pass_reserve_levels.csv'], ['/home/agent1/horizon2/out/pass_reserve.csv'])):
    N = rd(new); O = rd(old); print(name)
    for lv in (10.0, 11.0, 13.0, 15.0, 16.0):
        out = []
        for ref in (12.0, 14.0):
            a, b = [], []
            for (u, k, l), v in N.items():
                if l != lv or (u, k, ref) not in O: continue
                w = O[(u, k, ref)]; i = np.clip(np.searchsorted(w[:, 0], v[:, 0]), 1, len(w) - 1); j = np.where(np.abs(w[i - 1, 0] - v[:, 0]) < np.abs(w[i, 0] - v[:, 0]), i - 1, i); m = np.abs(w[j, 0] - v[:, 0]) < 5400
                a += list(np.clip(v[m, 1], -0.3, 0.3)); b += list(np.clip(w[j[m], 1], -0.3, 0.3))
            out.append(f'with level {ref:.0f}: {np.corrcoef(a, b)[0, 1]:+.2f} ({len(a)} twilights)')
        print(f'   level {lv:.0f}: ' + '; '.join(out))
