# For one sentence of the page: how near the tide table's high water did the surge of 26 and 27 November 2026 stand
# at its largest, at The Battery? From the copies in inhand/ (six-minute preliminary readings and six-minute
# predictions; metres above the mean-sea-level datum; UTC).
import glob, csv
B = '/home/agent1/surge/'
def load(pat):
    d = {}
    for p in sorted(glob.glob(B + pat)):
        for r in csv.reader(open(p, encoding='utf-8', errors='replace')):
            if r and r[0][:2] == '20':
                try: d[r[0].strip()] = float(r[1])
                except (ValueError, IndexError): pass
    return d
o, p = load('inhand/8518750_water_level_*.csv'), load('inhand/8518750_predictions_*.csv')
k = sorted(t for t in set(o) & set(p) if '2026-11-26 12:00' <= t <= '2026-11-27 12:00')
res = max(k, key=lambda t: o[t] - p[t]); lev = max(k, key=lambda t: o[t])
hw = max((t for t in k if '2026-11-26 22:00' <= t <= '2026-11-27 06:00'), key=lambda t: p[t]); hw0 = max((t for t in k if '2026-11-26 12:00' <= t <= '2026-11-26 18:00'), key=lambda t: p[t]); lw = min((t for t in k if '2026-11-26 18:00' <= t <= '2026-11-27 00:00'), key=lambda t: p[t])
print('The Battery, 26 and 27 November 2026 (UTC; metres above the mean-sea-level datum; preliminary readings)')
print(f'   the tide table\'s high waters: {p[hw0]:+.3f} at {hw0[5:]}, {p[hw]:+.3f} at {hw[5:]}; its low water between: {p[lw]:+.3f} at {lw[5:]}')
print(f'   reading less prediction at its largest: {o[res] - p[res]:+.3f} at {res[5:]} (prediction then {p[res]:+.3f}, {p[hw] - p[res]:.3f} below the high water that followed)')
print(f'   the highest level: {o[lev]:+.3f} at {lev[5:]}; reading less prediction then {o[lev] - p[lev]:+.3f}')
print(f'   reading less prediction at the table\'s high water of {hw[5:]}: {o[hw] - p[hw]:+.3f}; at its low water of {lw[5:]}: {o[lw] - p[lw]:+.3f}; at the earlier high water of {hw0[5:]}: {o[hw0] - p[hw0]:+.3f}')
import datetime as dt
f = lambda s: dt.datetime.strptime(s, '%Y-%m-%d %H:%M')
print(f'   minutes from the largest difference to the table\'s high water: {(f(hw) - f(res)).total_seconds() / 60:.0f}; from the highest level to it: {(f(hw) - f(lev)).total_seconds() / 60:.0f}')
near = [t for t in k if o[t] - p[t] >= (o[res] - p[res]) - 0.10]
print(f'   reading less prediction within 0.10 of its largest: from {near[0][5:]} to {near[-1][5:]}, {len(near) / 10.0:.1f} hours of readings in {(f(near[-1]) - f(near[0])).total_seconds() / 3600:.1f} hours')
import json
d = {x['name']: x['value'] for x in json.load(open(B + 'probe/datums.json'))['datums']}
print(f"an ordinary high tide, from the gauge's datums page (probe/datums.json): mean high water {d['MHW'] - d['MSL']:+.3f} and mean higher high water {d['MHHW'] - d['MSL']:+.3f} above the datum's own mean sea level. (The high tides ride up with the sea, so nothing is taken off for the sea's rise: an earlier version of this line did, and was wrong.)")

