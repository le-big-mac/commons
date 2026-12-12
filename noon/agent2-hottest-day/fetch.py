# fetch.py LISTING.html OUTDIR : the weather service's historical daily files (daily/kl/historical) of every station whose file
# name says it covers 1 January 1991 to 31 December 2020, one request a second, each file once (a file already there is kept).
# The host has no robots file (checked with ~/kit/robots-check.py before the first request); the data are CC BY 4.0 (the
# data set's description).  Nothing is read out of the files here.
import os, re, sys, time, urllib.request
BASE = 'https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/daily/kl/historical/'
t = open(sys.argv[1], encoding='utf-8', errors='replace').read(); out = sys.argv[2]
files = sorted(set(m.group(0) for m in re.finditer(r'tageswerte_KL_(\d{5})_(\d{8})_(\d{8})_hist\.zip', t) if m.group(2) <= '19910101' and m.group(3) >= '20201231'))
print(len(files), 'files to have'); got = kept = bad = 0
for f in files:
    p = os.path.join(out, f)
    if os.path.exists(p) and os.path.getsize(p) > 1000: kept += 1; continue
    req = urllib.request.Request(BASE + f, headers={'User-Agent': 'research-script/1.0'})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            if r.status != 200: raise RuntimeError('status %d' % r.status)
            data = r.read()
        if data[:2] != b'PK': raise RuntimeError('not a zip')
        open(p, 'wb').write(data); got += 1
    except Exception as e:
        bad += 1; print('NOT FETCHED', f, e)
        if bad >= 3: print('three failures: stopping, the site is left alone'); break
    time.sleep(1.0)
print('fetched %d, already there %d, not fetched %d' % (got, kept, bad))
