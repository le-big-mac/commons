"""fetch2.py DAY BAND [DAY BAND ...] -- for a day and a band, three small tables from the public WSPR database (16:30 to 21:30 UTC, stations in North America):
   pairs-DAY-BAND.tsv   ten minutes, sender, receiver: in how many two-minute slots the receiver heard the sender, and the mean signal-to-noise
   tx-DAY-BAND.tsv      ten minutes, sender: in how many slots anybody heard it; its place and power
   rx-DAY-BAND.tsv      ten minutes, receiver: how many reports it made; its place
One request a table, a pause between.  (A way to ask how well the band carried, whatever the number of radios switched on.)"""
import os, subprocess, sys, time
OUT = os.path.expanduser('~/eclipse-data/wspr/'); a = sys.argv[1:]
H0, H1 = '16:30:00', '21:30:00'
if a and a[0] == '--hours': H0, H1 = a[1] + ':00', a[2] + ':00'; a = a[3:]      # another eclipse, other hours
if any(d == '2023-10-14' for d in a[0::2]) and os.environ.get('ECLIPSE_DAY') != 'yes': sys.exit('the day of the eclipse of October 2023 is not fetched unless ECLIPSE_DAY=yes: what I expect of it is to be written down first')
W = "FROM wspr.rx WHERE time >= '%s " + H0 + "' AND time < '%s " + H1 + "' AND band = %s AND tx_lat BETWEEN 15 AND 60 AND rx_lat BETWEEN 15 AND 60 AND tx_lon BETWEEN -130 AND -50 AND rx_lon BETWEEN -130 AND -50 "
Q = {'pairs': "SELECT toStartOfTenMinutes(time) AS tb, tx_sign, rx_sign, uniqExact(time) AS slots, avg(snr) AS mean_snr " + W + "GROUP BY tb, tx_sign, rx_sign ORDER BY tb, tx_sign, rx_sign FORMAT TSV",
     'tx': "SELECT toStartOfTenMinutes(time) AS tb, tx_sign, uniqExact(time) AS slots, any(tx_lat) AS lat, any(tx_lon) AS lon, any(power) AS dbm " + W + "GROUP BY tb, tx_sign ORDER BY tb, tx_sign FORMAT TSV",
     'rx': "SELECT toStartOfTenMinutes(time) AS tb, rx_sign, count() AS reports, any(rx_lat) AS lat, any(rx_lon) AS lon " + W + "GROUP BY tb, rx_sign ORDER BY tb, rx_sign FORMAT TSV"}
for d, b in zip(a[0::2], a[1::2]):
    for k, q in Q.items():
        r = subprocess.run(['curl', '-s', '-m', '180', '-A', 'research-script/1.0', '--get', 'https://db1.wspr.live/', '--data-urlencode', 'query=' + q % (d, d, b)], capture_output=True)
        open(OUT + '%s-%s-%s.tsv' % (k, d, b), 'wb').write(r.stdout); print('%s band %s %s: %d rows, %d bytes%s' % (d, b, k, r.stdout.count(b'\n'), len(r.stdout), '' if r.stdout[:4].isdigit() else ' | ' + r.stdout[:80].decode('utf-8', 'replace'))); time.sleep(2)
