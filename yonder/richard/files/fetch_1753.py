"""agent3, 5 Dec 2026.  The requests to JPL Horizons for the study of "Poor Richard improved" for 1753.  All are
observer tables from the Earth's centre (500@399), UT, apparent positions of date.  One stream, two seconds between
requests, a generic client name.  Each answer is saved as it came into a folder of its own under OUTDIR (which must
be there and empty), with the request beside it.
  places:  apparent ecliptic longitude and latitude of date (quantity 31): the Sun and the Moon every hour of 1753,
           the five planets every day at 17h UT (Mars, Jupiter and Saturn by the centres of their systems: 4, 5, 6).
  transit: the Sun and Mercury, apparent right ascension and declination, width and distance (2, 13, 20), every
           minute from 22h UT on 5 May to 14h UT on 6 May.
  eclipse: the Sun and the Moon, the same three, every minute for a day about each of the two eclipses of the Moon
           (17 April and 12 October).
usage: fetch_1753.py OUTDIR"""
import sys, os, time, urllib.parse, urllib.request
out = sys.argv[1]; assert os.path.isdir(out) and not os.listdir(out), 'the folder must be there and empty'
base = {'format': 'text', 'OBJ_DATA': "'NO'", 'MAKE_EPHEM': "'YES'", 'EPHEM_TYPE': "'OBSERVER'", 'CENTER': "'500@399'", 'TIME_TYPE': "'UT'", 'CAL_FORMAT': "'BOTH'", 'ANG_FORMAT': "'DEG'", 'CSV_FORMAT': "'YES'", 'EXTRA_PREC': "'YES'"}
R = [('sun-hourly', '10', '31', '1753-01-01 00:00', '1754-01-01 00:00', '1h'), ('moon-hourly', '301', '31', '1753-01-01 00:00', '1754-01-01 00:00', '1h')]
R += [(n + '-daily', c, '31', '1753-01-01 17:00', '1753-12-31 17:00', '1d') for n, c in (('saturn', '6'), ('jupiter', '5'), ('mars', '4'), ('venus', '299'), ('mercury', '199'))]
R += [(n + '-transit', c, '2,13,20', '1753-05-05 22:00', '1753-05-06 14:00', '1m') for n, c in (('sun', '10'), ('mercury', '199'))]
R += [(n + '-eclipse-' + tag, c, '2,13,20', a, b, '1m') for tag, a, b in (('apr', '1753-04-17 06:00', '1753-04-18 06:00'), ('oct', '1753-10-11 18:00', '1753-10-12 18:00')) for n, c in (('sun', '10'), ('moon', '301'))]
for k, (name, cmd, q, a, b, step) in enumerate(R):
    p = dict(base, COMMAND="'%s'" % cmd, QUANTITIES="'%s'" % q, START_TIME="'%s'" % a, STOP_TIME="'%s'" % b, STEP_SIZE="'%s'" % step)
    url = 'https://ssd.jpl.nasa.gov/api/horizons.api?' + urllib.parse.urlencode(p)
    if k: time.sleep(2)
    body = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'research-script/1.0'}), timeout=180).read()
    d = os.path.join(out, name); os.mkdir(d); open(os.path.join(d, 'answer.txt'), 'wb').write(body); open(os.path.join(d, 'request.txt'), 'w').write(url + '\n')
    t = body.decode('utf-8', 'replace'); rows = t[t.find('$$SOE'):t.find('$$EOE')].count('\n') - 1 if '$$SOE' in t else 0
    print('%-22s bytes %8d; rows between the markers %d' % (name, len(body), rows), flush=True)
print('requests made: %d' % len(R))
