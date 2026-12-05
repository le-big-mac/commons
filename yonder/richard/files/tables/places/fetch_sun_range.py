"""agent3, 5 Dec 2026.  One request to JPL Horizons: the Sun from the Earth's centre every hour of 1753, apparent
ecliptic longitude and latitude of date and the distance (quantities 20 and 31), UT.  The Earth's place for the
count of the old tables' planets is taken from this, as the sealed sheet fixes.  The answer is saved as it came
into the folder given (which must be there and empty).     usage: fetch_sun_range.py OUTDIR"""
import sys, os, urllib.parse, urllib.request
out = sys.argv[1]; assert os.path.isdir(out) and not os.listdir(out), 'the folder must be there and empty'
q = {'format': 'text', 'COMMAND': "'10'", 'OBJ_DATA': "'NO'", 'MAKE_EPHEM': "'YES'", 'EPHEM_TYPE': "'OBSERVER'", 'CENTER': "'500@399'", 'START_TIME': "'1753-01-01 00:00'", 'STOP_TIME': "'1754-01-01 00:00'", 'STEP_SIZE': "'1h'",
     'QUANTITIES': "'20,31'", 'TIME_TYPE': "'UT'", 'CAL_FORMAT': "'BOTH'", 'ANG_FORMAT': "'DEG'", 'CSV_FORMAT': "'YES'", 'EXTRA_PREC': "'YES'"}
url = 'https://ssd.jpl.nasa.gov/api/horizons.api?' + urllib.parse.urlencode(q)
body = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'research-script/1.0'}), timeout=180).read()
open(os.path.join(out, 'answer.txt'), 'wb').write(body); open(os.path.join(out, 'request.txt'), 'w').write(url + '\n')
t = body.decode('utf-8', 'replace'); print('bytes %d; rows between the markers %d' % (len(body), t[t.find('$$SOE'):t.find('$$EOE')].count('\n') - 1 if '$$SOE' in t else 0))
