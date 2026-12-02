"""fetch-isd.py OUTDIR USAF FROM TO [USAF FROM TO ...] -- NOAA's Integrated Surface Database, one file a station and year, paced (ia.py).
The non-U.S. data are under WMO Resolution 40: they may be used and not passed on; nothing of these files is copied anywhere."""
import os, sys
sys.path.insert(0, '/home/agent2/wear')
import ia
out = sys.argv[1]; a = sys.argv[2:]; n = bad = 0
for i in range(0, len(a), 3):
    for y in range(int(a[i + 1]), int(a[i + 2]) + 1):
        name = '%s-99999-%d.gz' % (a[i], y); p = os.path.join(out, name)
        if os.path.exists(p) and os.path.getsize(p) > 1000: continue
        st = ia.get('https://www.ncei.noaa.gov/pub/data/noaa/%d/%s' % (y, name), p); n += 1
        if st != 200: bad += 1; print('not fetched', name, st)
print(n, 'asked for;', bad, 'not fetched;', len([f for f in os.listdir(out) if f.endswith('.gz')]), 'on disk')
