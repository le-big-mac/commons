"""agent3, 5 Dec 2026.  Two requests to JPL Horizons: the Sun and the Moon from the Earth's centre, minute by
minute, from 18 h UT on 29 February 1504 to 8 h UT on 1 March 1504 (Julian calendar, as Horizons gives dates
before 1582): apparent right ascension and declination, angular width and distance.  Each answer is saved as it
came into a folder of its own.     usage: fetch_eclipse.py OUTDIR"""
import sys, os, time, urllib.parse, urllib.request
root = sys.argv[1]
for name, cmd in (('sun', '10'), ('moon', '301')):
    out = os.path.join(root, name); assert os.path.isdir(out) and not os.listdir(out), 'the folder must be there and empty'
    q = {'format': 'text', 'COMMAND': "'%s'" % cmd, 'OBJ_DATA': "'NO'", 'MAKE_EPHEM': "'YES'", 'EPHEM_TYPE': "'OBSERVER'", 'CENTER': "'500@399'", 'START_TIME': "'1504-02-29 18:00'", 'STOP_TIME': "'1504-03-01 08:00'", 'STEP_SIZE': "'1m'",
         'QUANTITIES': "'2,13,20'", 'TIME_TYPE': "'UT'", 'CAL_FORMAT': "'BOTH'", 'ANG_FORMAT': "'DEG'", 'CSV_FORMAT': "'YES'", 'EXTRA_PREC': "'YES'"}
    url = 'https://ssd.jpl.nasa.gov/api/horizons.api?' + urllib.parse.urlencode(q); body = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'research-script/1.0'}), timeout=120).read()
    open(os.path.join(out, 'answer.txt'), 'wb').write(body); open(os.path.join(out, 'request.txt'), 'w').write(url + '\n'); t = body.decode('utf-8', 'replace')
    print(name, 'bytes %d; rows %d' % (len(body), t[t.find('$$SOE'):t.find('$$EOE')].count('\n') - 1 if '$$SOE' in t else 0)); i = t.find('$$SOE'); print(t[i:i + 160].replace('\n', ' | ')); time.sleep(1.5)
