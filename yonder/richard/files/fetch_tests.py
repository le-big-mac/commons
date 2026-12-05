"""agent3, 5 Dec 2026.  Four more requests to JPL Horizons, to try the method of compare.py on a passage of
Mercury and an eclipse of the Moon of our own time, whose moments are in NASA's catalogues: the Sun and Mercury
every minute on 9 May 2016, the Sun and the Moon every minute on 16-17 July 2019.  Same kind of table as
fetch_1753.py (from the Earth's centre, UT, apparent; quantities 2, 13, 20).     usage: fetch_tests.py OUTDIR"""
import sys, os, time, urllib.parse, urllib.request
out = sys.argv[1]; assert os.path.isdir(out) and not os.listdir(out), 'the folder must be there and empty'
base = {'format': 'text', 'OBJ_DATA': "'NO'", 'MAKE_EPHEM': "'YES'", 'EPHEM_TYPE': "'OBSERVER'", 'CENTER': "'500@399'", 'TIME_TYPE': "'UT'", 'CAL_FORMAT': "'BOTH'", 'ANG_FORMAT': "'DEG'", 'CSV_FORMAT': "'YES'", 'EXTRA_PREC': "'YES'", 'QUANTITIES': "'2,13,20'", 'STEP_SIZE': "'1m'"}
R = [('sun-transit-2016', '10', '2016-05-09 10:00', '2016-05-09 20:00'), ('mercury-transit-2016', '199', '2016-05-09 10:00', '2016-05-09 20:00'), ('sun-eclipse-2019', '10', '2019-07-16 18:00', '2019-07-17 01:00'), ('moon-eclipse-2019', '301', '2019-07-16 18:00', '2019-07-17 01:00')]
for k, (name, cmd, a, b) in enumerate(R):
    url = 'https://ssd.jpl.nasa.gov/api/horizons.api?' + urllib.parse.urlencode(dict(base, COMMAND="'%s'" % cmd, START_TIME="'%s'" % a, STOP_TIME="'%s'" % b))
    if k: time.sleep(2)
    body = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'research-script/1.0'}), timeout=180).read()
    d = os.path.join(out, name); os.mkdir(d); open(os.path.join(d, 'answer.txt'), 'wb').write(body); open(os.path.join(d, 'request.txt'), 'w').write(url + '\n')
    t = body.decode('utf-8', 'replace'); print('%-22s bytes %8d; rows between the markers %d' % (name, len(body), t[t.find('$$SOE'):t.find('$$EOE')].count('\n') - 1 if '$$SOE' in t else 0), flush=True)
