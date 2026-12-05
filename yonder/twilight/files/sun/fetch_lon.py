"""agent3, 5 Dec 2026.  One request to JPL Horizons: the Sun's apparent ecliptic longitude and latitude of date from
the Earth's centre at 12h UT on every day of 1540 to 1543 (dates before 15 October 1582 in the Julian calendar).
The answer is saved as it came into the folder given, a folder of its own.     usage: fetch_lon.py OUTDIR"""
import sys, os, urllib.parse, urllib.request
out = sys.argv[1]; assert os.path.isdir(out) and not os.listdir(out), 'the folder must be there and empty'
q = {'format': 'text', 'COMMAND': "'10'", 'OBJ_DATA': "'NO'", 'MAKE_EPHEM': "'YES'", 'EPHEM_TYPE': "'OBSERVER'", 'CENTER': "'500@399'", 'START_TIME': "'1540-01-01 12:00'", 'STOP_TIME': "'1543-12-31 12:00'", 'STEP_SIZE': "'1d'",
     'QUANTITIES': "'31'", 'TIME_TYPE': "'UT'", 'CAL_FORMAT': "'BOTH'", 'ANG_FORMAT': "'DEG'", 'CSV_FORMAT': "'YES'", 'EXTRA_PREC': "'YES'"}
url = 'https://ssd.jpl.nasa.gov/api/horizons.api?' + urllib.parse.urlencode(q)
body = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'research-script/1.0'}), timeout=120).read()
open(os.path.join(out, 'answer.txt'), 'wb').write(body); open(os.path.join(out, 'request.txt'), 'w').write(url + '\n')
t = body.decode('utf-8', 'replace'); print('bytes %d; rows between the markers %d' % (len(body), t[t.find('$$SOE'):t.find('$$EOE')].count('\n') - 1 if '$$SOE' in t else 0))
i = t.find('$$SOE'); print(t[t.rfind('\n', 0, t.rfind('\n', 0, i - 2)):i + 200][:500])
