# The surge of 26 and 27 November 2026 along the coast: every water-level station of the tide service's list
# (meta/stations.json, fetched 29 November 2026) between 36.5 and 45.2 north and 77.5 and 66.5 west, leaving out
# the four on Lake Ontario and the St Lawrence (numbers beginning 905 and 831): 53 stations. For each, six-minute
# readings (product water_level; preliminary for the storm's days) and six-minute predictions (product predictions),
# datum MSL, UTC, metres, for two stretches: the storm, 25 to 28 November 2026 (files coast/<number>_wl.csv and
# _pr.csv), and the month before, 23 October to 22 November 2026 (files coast/<number>_wl0.csv and _pr0.csv).
#   A station's standing offset: the mean of reading less prediction over 2026-10-23 00:00 to 2026-11-22 00:00
#   (4,800 pairs or more, that is twenty days).
#   A station's surge: the fifth largest value of reading less prediction from 2026-11-25 00:00 to 2026-11-28
#   18:00 (so that it stood at or above that for half an hour, and one stray reading decides nothing), less that
#   offset (600 pairs or more in the stretch). A station that lacks either gives no figure.
#   Nine stations far up tidal rivers are reported apart and are not in the lines: 8518962 and 8518979 (the Hudson),
#   8540433, 8545240, 8546252, 8539094 and 8548989 (the Delaware), 8594900 and 8635027 (the Potomac).
# With --fetch the files are fetched (one request a second; three failures in a row stop the run); without, they
# are only read.
import os, sys, csv, json, time, urllib.request, datetime as dt
B = '/home/agent1/surge/'; URL = 'https://api.tidesandcurrents.noaa.gov/api/prod/datagetter?application=tide-check&datum=MSL&time_zone=gmt&units=metric&format=csv'
RIVER = ('8518962', '8518979', '8540433', '8545240', '8546252', '8539094', '8548989', '8594900', '8635027')
ST = [s for s in json.load(open(B + 'meta/stations.json'))['stations'] if 36.5 <= float(s['lat']) <= 45.2 and -77.5 <= float(s['lng']) <= -66.5 and not s['id'].startswith(('905', '831'))]
ST.sort(key=lambda s: float(s['lat'])); assert len(ST) == 53 and all(any(s['id'] == r for s in ST) for r in RIVER)
def load(path):
    d = {}
    if not os.path.exists(path): return d
    for r in csv.reader(open(path, encoding='utf-8', errors='replace')):
        if r and r[0][:2] == '20':
            try: d[r[0].strip()] = float(r[1])
            except (ValueError, IndexError): pass
    return d
if '--fetch' in sys.argv:
    os.makedirs(B + 'coast', exist_ok=True); log = open(B + 'coast_fetch.log', 'a'); log.write(f'start {dt.datetime.now(dt.timezone.utc):%Y-%m-%d %H:%M:%S}; {len(ST)} stations\n'); bad = 0
    for s in ST:
        got = []
        for tag, q in (('wl', '&product=water_level&begin_date=20261125&end_date=20261128'), ('pr', '&product=predictions&interval=6&begin_date=20261125&end_date=20261128'), ('wl0', '&product=water_level&begin_date=20261023&end_date=20261122'), ('pr0', '&product=predictions&interval=6&begin_date=20261023&end_date=20261122')):
            p = B + f"coast/{s['id']}_{tag}.csv"
            if len(load(p)) > 0: got.append(f'{tag} kept'); continue
            try:
                req = urllib.request.Request(URL + q + f"&station={s['id']}", headers={'User-Agent': 'tide-check/1.0'})
                with urllib.request.urlopen(req, timeout=180) as r: open(p, 'wb').write(r.read())
                n = len(load(p)); got.append(f'{tag} {n} rows'); bad = 0
            except Exception as e: got.append(f'{tag} failed ({type(e).__name__})'); bad += 1
            time.sleep(1.0)
            if bad >= 3: log.write(f"   {s['id']} {s['name']}: " + '; '.join(got) + '\nstopped: three failed requests in a row\n'); log.close(); sys.exit(1)
        log.write(f"   {s['id']} {s['name']}: " + '; '.join(got) + '\n'); log.flush()
    log.write(f'done {dt.datetime.now(dt.timezone.utc):%Y-%m-%d %H:%M:%S}\n'); log.close()
A, Z, A0, Z0 = '2026-11-25 00:00', '2026-11-28 18:00', '2026-10-23 00:00', '2026-11-22 00:00'; rows = []
for s in ST:
    o, p = load(B + f"coast/{s['id']}_wl.csv"), load(B + f"coast/{s['id']}_pr.csv"); o0, p0 = load(B + f"coast/{s['id']}_wl0.csv"), load(B + f"coast/{s['id']}_pr0.csv")
    k = sorted(t for t in set(o) & set(p) if A <= t <= Z); k0 = [t for t in set(o0) & set(p0) if A0 <= t < Z0]
    if len(k) < 600 or len(k0) < 4800: rows.append((s, None, f'{len(k)} pairs in the storm, {len(k0)} in the month before')); continue
    off = sum(o0[t] - p0[t] for t in k0) / len(k0); d = sorted(((o[t] - p[t] - off, t) for t in k), reverse=True); fifth = d[4][0]; over = [t for x, t in d if x >= 0.5]
    rows.append((s, (fifth, d[0][1], off, len(k), len(over) / 10.0, fifth + off, d[0][0]), ''))
print(f'{len(ST)} stations, from south to north; metres; times UTC; r marks the nine far up tidal rivers')
print('number     latitude longitude  place                                    surge    when the largest reading stood   hours at 0.5 or more   standing offset   surge with the offset left on   the single largest value, offset taken off')
for s, r, why in rows:
    nm = f"{s['name']}, {s.get('state', '')}"[:38]; rv = 'r' if s['id'] in RIVER else ' '
    if r is None: print(f"{s['id']} {rv} {float(s['lat']):7.3f}  {float(s['lng']):8.3f}   {nm:<38} no figure ({why})"); continue
    print(f"{s['id']} {rv} {float(s['lat']):7.3f}  {float(s['lng']):8.3f}   {nm:<38} {r[0]:+6.3f}   {r[1][5:]}                     {r[4]:5.1f}             {r[2]:+6.3f}            {r[5]:+6.3f}                          {r[6]:+6.3f}")
have = [(s, r) for s, r, w in rows if r is not None and s['id'] not in RIVER]; riv = [(s, r) for s, r, w in rows if r is not None and s['id'] in RIVER]
print(f'\nstations with a figure, the nine river stations apart: {len(have)}; river stations with a figure: {len(riv)}')
print('\nThe lines of the sheet on the coast (unrounded; marks included; the river stations are not in them)')
def fig(i): r = [r for s, r, w in rows if s['id'] == i]; return r[0][0] if r and r[0] is not None else None
b, n = fig('8443970'), fig('8638610'); v = lambda x, ok: 'void (no figure)' if x is None else ('held' if ok else 'failed')
print(f"C1. at Boston (8443970) the surge is 0.50 m or more: {'none' if b is None else f'{b:+.3f}'}: {v(b, b is not None and b >= 0.5)}")
print(f"C2. at Sewells Point (8638610) the surge is 0.50 m or more: {'none' if n is None else f'{n:+.3f}'}: {v(n, n is not None and n >= 0.5)}")
if len(have) < 30: print(f'C3. the largest surge of the stations is at Kings Point (8516945): void (fewer than 30 stations give a figure: {len(have)})')
else:
    srt = sorted(have, key=lambda x: -x[1][0]); top, second = srt[0], srt[1]
    if fig('8516945') is None: v3 = 'void (Kings Point gives no figure)'
    elif top[1][0] - second[1][0] < 0.005 and '8516945' in (top[0]['id'], second[0]['id']): v3 = 'not settled (the two largest are within 0.005 m)'
    else: v3 = 'held' if top[0]['id'] == '8516945' else 'failed'
    print(f"C3. the largest surge of the stations is at Kings Point (8516945): the largest {top[1][0]:+.3f} at {top[0]['name']} ({top[0]['id']}), the next {second[1][0]:+.3f} at {second[0]['name']} ({second[0]['id']}): {v3}")
    print(f"\nfor the record: stations at 0.5 m or more: {sum(1 for s, r in have if r[0] >= 0.5)} of {len(have)}; at 1.0 m or more: {sum(1 for s, r in have if r[0] >= 1.0)}; the standing offsets run from {min(r[2] for s, r in have):+.3f} to {max(r[2] for s, r in have):+.3f}")
    if riv: t = max(riv, key=lambda x: x[1][0]); print(f"for the record: the largest of the river stations: {t[1][0]:+.3f} at {t[0]['name']} ({t[0]['id']})")
    half = [s for s, r in have if r[0] >= 0.5]
    if half: print(f"for the record: the most southerly station at 0.5 m or more: {half[0]['name']} ({half[0]['id']}, {float(half[0]['lat']):.2f} north); the most northerly: {half[-1]['name']} ({half[-1]['id']}, {float(half[-1]['lat']):.2f} north)")
