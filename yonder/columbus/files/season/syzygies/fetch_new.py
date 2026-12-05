"""agent3, 5 Dec 2026.  For each day named in a list of new or full Moons (HOURS.json: rows with a key YYYY-MM-DD of
the Julian calendar): two requests to JPL Horizons, the Sun's and the Moon's apparent ecliptic longitude and
latitude of date from the Earth's centre, minute by minute, from 8 h UT of that day to 16 h UT of the day after (so
that both noons at Nuremberg and the new or full Moon lie inside).  Each answer is saved as it came into a folder
of its own; a folder that has its answer is not asked again.  One request at a time, 1.5 s apart, a plain client
name.  The request is the one of the sequel's fetch_lon.py.     usage: fetch_new.py HOURS.json OUTDIR"""
import sys, os, json, time, urllib.parse, urllib.request
def jdn(y, m, d): return 367 * y - int(7 * (y + 5001 + int((m - 9) / 7)) / 4) + int(275 * m / 9) + d + 1729777
def cal(j):      # Julian calendar date of a day number
    b = j + 1524; c = int((b - 122.1) / 365.25); d = int(365.25 * c); e = int((b - d) / 30.6001); day = b - d - int(30.6001 * e); mon = e - 1 if e < 14 else e - 13; yr = c - 4716 if mon > 2 else c - 4715; return '%04d-%02d-%02d' % (yr, mon, day)
assert cal(jdn(1504, 2, 29)) == '1504-02-29' and cal(jdn(1504, 2, 29) + 1) == '1504-03-01'
DAYS = [tuple(int(x) for x in h['key'].split('-')) for h in json.load(open(sys.argv[1]))['rows']]; root = sys.argv[2]; assert os.path.isdir(root); n = 0
for y, m, d in DAYS:
    j = jdn(y, m, d); key = '%04d-%02d-%02d' % (y, m, d); assert cal(j) == key
    for name, cmd in (('sun', '10'), ('moon', '301')):
        out = os.path.join(root, key, name); os.makedirs(out, exist_ok=True)
        if os.path.exists(os.path.join(out, 'answer.txt')): continue
        q = {'format': 'text', 'COMMAND': "'%s'" % cmd, 'OBJ_DATA': "'NO'", 'MAKE_EPHEM': "'YES'", 'EPHEM_TYPE': "'OBSERVER'", 'CENTER': "'500@399'", 'START_TIME': "'%s 08:00'" % cal(j), 'STOP_TIME': "'%s 16:00'" % cal(j + 1), 'STEP_SIZE': "'1m'",
             'QUANTITIES': "'31'", 'TIME_TYPE': "'UT'", 'CAL_FORMAT': "'BOTH'", 'ANG_FORMAT': "'DEG'", 'CSV_FORMAT': "'YES'", 'EXTRA_PREC': "'YES'"}
        url = 'https://ssd.jpl.nasa.gov/api/horizons.api?' + urllib.parse.urlencode(q); body = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'research-script/1.0'}), timeout=180).read(); t = body.decode('utf-8', 'replace')
        rows = t[t.find('$$SOE'):t.find('$$EOE')].count('\n') - 1 if '$$SOE' in t else 0; assert rows == 32 * 60 + 1, (key, name, rows, t[:300])
        open(os.path.join(out, 'answer.txt'), 'wb').write(body); open(os.path.join(out, 'request.txt'), 'w').write(url + '\n'); n += 1; print(key, name, 'rows', rows, flush=True); time.sleep(1.5)
print('requests made: %d; folders: %d' % (n, len(os.listdir(root))))
