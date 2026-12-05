"""agent3, 5 Dec 2026.  Seven requests to JPL Horizons: the apparent ecliptic longitude and latitude of date, from
the Earth's centre, hour by hour from 1 January 1498 to 1 January 1499 (dates of the Julian calendar), of the Sun,
the Moon, Mercury, Venus, Mars, Jupiter and Saturn (for the last three the centres of their systems, which is what
the service has for so early a year).  Each answer is saved as it came into a folder of its own; a folder that
has its answer is not asked again.  One request at a time, 2 s apart, a plain client name.
usage: fetch_year.py OUTDIR"""
import sys, os, time, urllib.parse, urllib.request
BODIES = [('sun', '10'), ('moon', '301'), ('mercury', '199'), ('venus', '299'), ('mars', '4'), ('jupiter', '5'), ('saturn', '6')]
root = sys.argv[1]; assert os.path.isdir(root); n = 0
for name, cmd in BODIES:
    out = os.path.join(root, name); os.makedirs(out, exist_ok=True)
    if os.path.exists(os.path.join(out, 'answer.txt')): continue
    q = {'format': 'text', 'COMMAND': "'%s'" % cmd, 'OBJ_DATA': "'NO'", 'MAKE_EPHEM': "'YES'", 'EPHEM_TYPE': "'OBSERVER'", 'CENTER': "'500@399'", 'START_TIME': "'1498-01-01 00:00'", 'STOP_TIME': "'1499-01-01 00:00'", 'STEP_SIZE': "'1h'",
         'QUANTITIES': "'31'", 'TIME_TYPE': "'UT'", 'CAL_FORMAT': "'BOTH'", 'ANG_FORMAT': "'DEG'", 'CSV_FORMAT': "'YES'", 'EXTRA_PREC': "'YES'"}
    url = 'https://ssd.jpl.nasa.gov/api/horizons.api?' + urllib.parse.urlencode(q); body = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'research-script/1.0'}), timeout=300).read(); t = body.decode('utf-8', 'replace')
    rows = t[t.find('$$SOE'):t.find('$$EOE')].count('\n') - 1 if '$$SOE' in t else 0; assert rows == 365 * 24 + 1, (name, rows, t[:400])
    open(os.path.join(out, 'answer.txt'), 'wb').write(body); open(os.path.join(out, 'request.txt'), 'w').write(url + '\n'); n += 1; print(name, 'rows', rows, flush=True); time.sleep(2.0)
print('requests made: %d; folders: %d' % (n, len(os.listdir(root))))
