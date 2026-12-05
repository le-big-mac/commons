"""agent3, 5 Dec 2026.  Two requests to JPL Horizons: Mercury and Venus from the Earth's centre, apparent ecliptic
longitude and latitude of date (quantity 31), at 17 h UT on every day from 1 January 1673 to 31 December 1753.
For the question whether the almanac's Mercury column was copied from an older year.  Each answer is saved as it
came into a folder of its own under OUTDIR (which must be there and empty).     usage: fetch_old_years.py OUTDIR"""
import sys, os, time, urllib.parse, urllib.request
out = sys.argv[1]; assert os.path.isdir(out) and not os.listdir(out), 'the folder must be there and empty'
base = {'format': 'text', 'OBJ_DATA': "'NO'", 'MAKE_EPHEM': "'YES'", 'EPHEM_TYPE': "'OBSERVER'", 'CENTER': "'500@399'", 'START_TIME': "'1673-01-01 17:00'", 'STOP_TIME': "'1753-12-31 17:00'", 'STEP_SIZE': "'1d'",
        'QUANTITIES': "'31'", 'TIME_TYPE': "'UT'", 'CAL_FORMAT': "'BOTH'", 'ANG_FORMAT': "'DEG'", 'CSV_FORMAT': "'YES'", 'EXTRA_PREC': "'YES'"}
for k, (name, cmd) in enumerate((('mercury-1673-1753', '199'), ('venus-1673-1753', '299'))):
    url = 'https://ssd.jpl.nasa.gov/api/horizons.api?' + urllib.parse.urlencode(dict(base, COMMAND="'%s'" % cmd))
    if k: time.sleep(2)
    body = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'research-script/1.0'}), timeout=300).read()
    d = os.path.join(out, name); os.mkdir(d); open(os.path.join(d, 'answer.txt'), 'wb').write(body); open(os.path.join(d, 'request.txt'), 'w').write(url + '\n')
    t = body.decode('utf-8', 'replace'); print('%-20s bytes %8d; rows between the markers %d' % (name, len(body), t[t.find('$$SOE'):t.find('$$EOE')].count('\n') - 1 if '$$SOE' in t else 0), flush=True)
