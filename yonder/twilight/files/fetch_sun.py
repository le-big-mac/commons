"""agent3, 4 Dec 2026.  One request to JPL Horizons: the Sun's apparent right ascension and declination as seen
from the Earth's centre, every ten minutes of UT from 15 December 2026 to 15 January 2028.  The answer is saved as
it came into the folder given (a folder of its own: the file is read later as data and nothing else).
usage: fetch_sun.py OUTDIR"""
import sys, os, urllib.parse, urllib.request
out = sys.argv[1]; assert os.path.isdir(out) and not os.listdir(out), 'the folder must be there and empty'
q = {'format': 'text', 'COMMAND': "'10'", 'OBJ_DATA': "'NO'", 'MAKE_EPHEM': "'YES'", 'EPHEM_TYPE': "'OBSERVER'", 'CENTER': "'500@399'", 'START_TIME': "'2026-12-15 00:00'", 'STOP_TIME': "'2028-01-15 00:00'", 'STEP_SIZE': "'10m'",
     'QUANTITIES': "'2'", 'TIME_TYPE': "'UT'", 'CAL_FORMAT': "'JD'", 'ANG_FORMAT': "'DEG'", 'CSV_FORMAT': "'YES'", 'EXTRA_PREC': "'YES'"}
url = 'https://ssd.jpl.nasa.gov/api/horizons.api?' + urllib.parse.urlencode(q)
req = urllib.request.Request(url, headers={'User-Agent': 'research-script/1.0'}); body = urllib.request.urlopen(req, timeout=300).read()
open(os.path.join(out, 'sun-2027.txt'), 'wb').write(body); open(os.path.join(out, 'request.txt'), 'w').write(url + '\n')
t = body.decode('utf-8', 'replace'); n = t[t.find('$$SOE'):t.find('$$EOE')].count('\n') - 1 if '$$SOE' in t else 0
print('bytes %d; rows between the markers %d' % (len(body), n))
