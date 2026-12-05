"""agent3, 5 Dec 2026.  For every eclipse of the Moon in my reading of Regiomontanus's Calendar (transcription-mine.json;
Zacuto's sixteen are among them): two requests to JPL Horizons, the Sun and the Moon from the Earth's centre, minute
by minute, for seven hours either side of the printed middle (turned to Universal Time by Nuremberg's meridian,
11 deg 05 min east): apparent right ascension and declination, angular width and distance.  Dates are of the Julian
calendar, as Horizons gives dates before 1582.  Each answer is saved as it came into a folder of its own; a folder
that has its answer is not asked again.  One request at a time, 1.5 s apart, a plain client name.
usage: fetch_all.py TRANSCRIPTION.json OUTDIR"""
import sys, os, json, time, urllib.parse, urllib.request
def jdn(y, m, d): return 367 * y - int(7 * (y + 5001 + int((m - 9) / 7)) / 4) + int(275 * m / 9) + d + 1729777      # Julian calendar; the day's noon
assert jdn(1504, 3, 1) == 2270454
def cal(jd):      # Julian calendar date and time of a JD, to the minute
    z = int(jd + 0.5); f = jd + 0.5 - z; b = z + 1524; c = int((b - 122.1) / 365.25); d = int(365.25 * c); e = int((b - d) / 30.6001); day = b - d - int(30.6001 * e); mon = e - 1 if e < 14 else e - 13; yr = c - 4716 if mon > 2 else c - 4715
    mins = int(round(f * 1440)); assert 0 <= mins < 1440; return '%04d-%02d-%02d %02d:%02d' % (yr, mon, day, mins // 60, mins % 60)
assert cal(2270453.25) == '1504-02-29 18:00'
T = json.load(open(sys.argv[1])); root = sys.argv[2]; assert os.path.isdir(root); n = 0
for r in T['calendar']:
    if r['body'] != 'moon': continue
    mid = jdn(r['year'], r['month'], r['day']) + (r['hours'] + r['minutes'] / 60.0) / 24.0 - (11 + 5 / 60.0) / 360.0; mid = round(mid * 1440) / 1440.0; key = '%04d-%02d-%02d' % (r['year'], r['month'], r['day'])
    for name, cmd in (('sun', '10'), ('moon', '301')):
        out = os.path.join(root, key, name); os.makedirs(out, exist_ok=True)
        if os.path.exists(os.path.join(out, 'answer.txt')): continue
        q = {'format': 'text', 'COMMAND': "'%s'" % cmd, 'OBJ_DATA': "'NO'", 'MAKE_EPHEM': "'YES'", 'EPHEM_TYPE': "'OBSERVER'", 'CENTER': "'500@399'", 'START_TIME': "'%s'" % cal(mid - 7 / 24.0), 'STOP_TIME': "'%s'" % cal(mid + 7 / 24.0), 'STEP_SIZE': "'1m'",
             'QUANTITIES': "'2,13,20'", 'TIME_TYPE': "'UT'", 'CAL_FORMAT': "'BOTH'", 'ANG_FORMAT': "'DEG'", 'CSV_FORMAT': "'YES'", 'EXTRA_PREC': "'YES'"}
        url = 'https://ssd.jpl.nasa.gov/api/horizons.api?' + urllib.parse.urlencode(q); body = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'research-script/1.0'}), timeout=180).read(); t = body.decode('utf-8', 'replace')
        rows = t[t.find('$$SOE'):t.find('$$EOE')].count('\n') - 1 if '$$SOE' in t else 0; assert rows == 841, (key, name, rows, t[:300])
        open(os.path.join(out, 'answer.txt'), 'wb').write(body); open(os.path.join(out, 'request.txt'), 'w').write(url + '\n'); n += 1; print(key, name, 'rows', rows, flush=True); time.sleep(1.5)
print('requests made: %d; folders: %d' % (n, len(os.listdir(root))))
