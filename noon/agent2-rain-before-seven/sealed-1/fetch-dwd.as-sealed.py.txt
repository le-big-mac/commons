"""fetch-dwd.py STATIONS.csv OUTDIR -- the German Weather Service's hourly precipitation files (historical) for the stations of the list, paced (ia.py).
CC BY 4.0 (Deutscher Wetterdienst, Climate Data Center); the zips are only ever read as data."""
import csv, os, sys
sys.path.insert(0, '/home/agent2/wear')
import ia
B = 'https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/hourly/precipitation/historical/'
out = sys.argv[2]; n = bad = 0
for r in csv.DictReader(open(sys.argv[1], encoding='utf-8')):
    p = os.path.join(out, r['file'])
    if os.path.exists(p) and os.path.getsize(p) > 10000: continue
    st = ia.get(B + r['file'], p); n += 1
    if st != 200: bad += 1; print('not fetched', r['file'], st)
print(n, 'asked for;', bad, 'not fetched;', len([f for f in os.listdir(out) if f.endswith('.zip')]), 'on disk')
