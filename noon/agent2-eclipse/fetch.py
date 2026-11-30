"""fetch.py DAY [DAY ...] [--eclipse] -- from the public WSPR database (wspr.live), for each day given (2024-04-DD), the reports of 16:00 to 22:00 UTC between
stations in North America counted by ten minutes, band, the one-degree cell of the path's middle, and class of distance.  One request a day,
a pause between.  It will not fetch the day of the eclipse unless --eclipse is given: what I expect of that day is to be written down first."""
import json, os, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.expanduser('~/eclipse-data/wspr/')
cells = json.load(open(os.path.join(HERE, 'cells.json')))['cells']; tup = ','.join('(%d,%d)' % (c['lat'], c['lon']) for c in cells)
days = [a for a in sys.argv[1:] if not a.startswith('--')]; ok = '--eclipse' in sys.argv
for d in days:
    if d == '2024-04-08' and not ok: sys.exit('the day of the eclipse is not fetched without --eclipse')
    q = ("SELECT toStartOfTenMinutes(time) AS tb, band, toInt16(floor((tx_lat + rx_lat) / 2)) AS mlat, toInt16(floor((tx_lon + rx_lon) / 2)) AS mlon, "
         "multiIf(distance < 500, 0, distance < 1500, 1, 2) AS dc, count() AS n, uniqExact(tx_sign, rx_sign) AS pairs, avg(snr) AS mean_snr, avg(snr - power) AS mean_snr_less_power "
         "FROM wspr.rx WHERE time >= '%s 16:00:00' AND time < '%s 22:00:00' AND band IN (1, 3, 5, 7, 10, 14, 18, 21, 28) "
         "AND tx_lat BETWEEN 15 AND 60 AND rx_lat BETWEEN 15 AND 60 AND tx_lon BETWEEN -130 AND -50 AND rx_lon BETWEEN -130 AND -50 AND distance BETWEEN 100 AND 3000 "
         "GROUP BY tb, band, mlat, mlon, dc ORDER BY tb, band, mlat, mlon, dc FORMAT TSV" % (d, d))      # every cell of the box: the service takes queries by GET only, and the list of cells is too long for an address; the cells are chosen afterwards
    f = OUT + 'agg-%s.tsv' % d
    r = subprocess.run(['curl', '-s', '-m', '180', '-A', 'research-script/1.0', '--get', 'https://db1.wspr.live/', '--data-urlencode', 'query=' + q], capture_output=True)
    open(f, 'wb').write(r.stdout); n = r.stdout.count(b'\n'); head = r.stdout[:120].decode('utf-8', 'replace').split('\n')[0]
    print('%s: %d rows, %d bytes; first: %s' % (d, n, len(r.stdout), head)); time.sleep(3)
