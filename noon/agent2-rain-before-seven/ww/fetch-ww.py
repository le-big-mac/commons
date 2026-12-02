"""fetch-ww.py -- the German Weather Service's hourly weather reports (the folder hourly/weather_phenomena/historical of its open data; CC BY 4.0):
every station of the service's list whose record begins on or before 1 January 1973 and ends on or after 1 January 2024 (the British records of
this study run from 1973 to 2024).  The rule was fixed from the list alone, before any file was opened.  Writes stations-ww.csv and fetches the zips
(one request in a second and a half) to ~/rain-data/dwd-ww/."""
import csv, os, re, sys
sys.path.insert(0, '/home/agent2/wear')
import ia
L = '/home/agent2/rain-data/dwd-ww-listing/'; OUT = '/home/agent2/rain-data/dwd-ww/'; base = 'https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/hourly/weather_phenomena/historical/'
rows = []
for l in open(L + 'stations.txt', encoding='latin-1').read().split('\n')[2:]:
    p = l.split()
    if len(p) > 6 and p[0].isdigit() and int(p[1]) <= 19730101 and int(p[2]) >= 20240101: rows.append((p[0], p[1], p[2], l[61:102].strip()))
zips = {m[1]: m[0] for m in re.findall(r'href="(stundenwerte_WW_(\d{5})_\d{8}_\d{8}_hist\.zip)"', open(L + 'index.html', encoding='utf-8', errors='replace').read())}
with open('/home/agent2/rain/ww/stations-ww.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['id', 'from', 'to', 'name', 'file'])
    for r in rows: w.writerow(list(r) + [zips.get(r[0], '')])
print('%d stations by the rule; %d of them have a file in the historical folder' % (len(rows), sum(1 for r in rows if r[0] in zips)))
if len(sys.argv) > 1 and sys.argv[1] == 'fetch':
    for r in rows:
        if r[0] in zips and not os.path.exists(OUT + zips[r[0]]):
            st = ia.get(base + zips[r[0]], OUT + zips[r[0]]); print(r[0], st, flush=True)
