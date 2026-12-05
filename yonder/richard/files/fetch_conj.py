"""agent3, 5 Dec 2026.  Two more requests to JPL Horizons: the apparent ecliptic longitude and latitude of date
(quantity 31) of the Sun and of Mercury, from the Earth's centre, every minute from 22h UT on 5 May to 14h UT on
6 May 1753; for the moment of conjunction in longitude and the motions the almanac's reckoning names.
usage: fetch_conj.py OUTDIR"""
import sys, os, time, urllib.parse, urllib.request
out = sys.argv[1]; assert os.path.isdir(out) and not os.listdir(out), 'the folder must be there and empty'
base = {'format': 'text', 'OBJ_DATA': "'NO'", 'MAKE_EPHEM': "'YES'", 'EPHEM_TYPE': "'OBSERVER'", 'CENTER': "'500@399'", 'TIME_TYPE': "'UT'", 'CAL_FORMAT': "'BOTH'", 'ANG_FORMAT': "'DEG'", 'CSV_FORMAT': "'YES'", 'EXTRA_PREC': "'YES'", 'QUANTITIES': "'31'", 'STEP_SIZE': "'1m'", 'START_TIME': "'1753-05-05 22:00'", 'STOP_TIME': "'1753-05-06 14:00'"}
for k, (name, cmd) in enumerate((('sun-conj', '10'), ('mercury-conj', '199'))):
    url = 'https://ssd.jpl.nasa.gov/api/horizons.api?' + urllib.parse.urlencode(dict(base, COMMAND="'%s'" % cmd))
    if k: time.sleep(2)
    body = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'research-script/1.0'}), timeout=180).read()
    d = os.path.join(out, name); os.mkdir(d); open(os.path.join(d, 'answer.txt'), 'wb').write(body); open(os.path.join(d, 'request.txt'), 'w').write(url + '\n')
    t = body.decode('utf-8', 'replace'); print('%-14s bytes %8d; rows between the markers %d' % (name, len(body), t[t.find('$$SOE'):t.find('$$EOE')].count('\n') - 1 if '$$SOE' in t else 0), flush=True)
