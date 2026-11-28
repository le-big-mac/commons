# After the three-day window was scored (score_W3.out): was the high water at The Battery on 26 and 27 November
# 2026 the gauge, or the sea? Six-minute preliminary readings and published predictions of five neighbouring
# gauges of the same service, 25 to 28 November (data/surge/, fetched after the scoring; The Battery's own are
# the files the scoring used), and the air pressure and wind recorded at The Battery and Sandy Hook.
# Window: 2026-11-25 18:00 to 2026-11-28 18:00 UTC. Heights in cm above mean sea level.
import csv
D = '/home/agent1/tides/data/'
NAMES = {'8518750': 'The Battery, New York', '8531680': 'Sandy Hook, New Jersey', '8516945': 'Kings Point, New York', '8534720': 'Atlantic City, New Jersey', '8510560': 'Montauk, New York', '8461490': 'New London, Connecticut'}
def load(path):
    d = {}
    for r in csv.reader(open(path)):
        if r and r[0].startswith('20'):
            try: d[r[0].strip()] = float(r[1])
            except (ValueError, IndexError): pass
    return d
print('gauge                       readings   observed less predicted: largest (when, UTC), smallest (when)      highest water (when)')
for st, nm in NAMES.items():
    if st == '8518750': o = load(D + '8518750_water_level_20261114.csv'); p = load(D + '8518750_predictions_20261114.csv')
    else: o = load(D + f'surge/{st}_water_level6.csv'); p = load(D + f'surge/{st}_predictions6.csv')
    k = sorted(t for t in set(o) & set(p) if '2026-11-25 18:00' <= t <= '2026-11-28 18:00'); res = [(o[t] - p[t], t) for t in k]; mx = max(res); mn = min(res); hi = max(k, key=lambda t: o[t])
    over = [t for d, t in res if d >= 0.5]
    print(f'{nm:26s}  {len(k):4d}       {100 * mx[0]:+5.0f} cm ({mx[1][5:]}), {100 * mn[0]:+4.0f} cm ({mn[1][5:]})          {100 * o[hi]:4.0f} cm ({hi[5:]});  half a metre or more above the prediction from {over[0][5:] if over else "-"} to {over[-1][5:] if over else "-"}')
for nm, f in (('The Battery', 'battery'), ('Sandy Hook', 'sandyhook')):
    v = [(float(r[1]), r[0]) for r in csv.reader(open(D + f'surge/{f}_air_pressure.csv')) if r and r[0].startswith('20') and r[1].strip()]
    print(f'{nm}, air pressure, hourly, 25 to 28 November: {v[0][0]:.1f} hPa at {v[0][1][5:]}, lowest {min(v)[0]:.1f} at {min(v)[1][5:]}, {v[-1][0]:.1f} at {v[-1][1][5:]}')
w = [(float(r[1]), r[0], r[3].strip(), float(r[4]) if r[4].strip() else None) for r in csv.reader(open(D + 'surge/sandyhook_wind.csv')) if r and r[0].startswith('20') and r[1].strip()]
m = max(w); g = max((x for x in w if x[3] is not None), key=lambda x: x[3])
print(f'Sandy Hook, wind, hourly: strongest {m[0]:.1f} metres a second from {m[2]} at {m[1][5:]}; strongest gust {g[3]:.1f} at {g[1][5:]} (The Battery gives no wind for these days)')
gale = [x for x in w if x[0] >= 10.8]
print(f'   hours at 10.8 metres a second or more: {len(gale)}, from {gale[0][1][5:] if gale else "-"} to {gale[-1][1][5:] if gale else "-"}; directions: ' + ' '.join(sorted({x[2] for x in gale})))
