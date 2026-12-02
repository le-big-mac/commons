"""load2.py -- AFTER THE SCORE (2 December 2026, 17:25 UTC): the British reports read again, for what the blind recount found (blind-report.md, B1, B2, B4).
load.py, as sealed, is not changed.  britain2(dir, usaf, symt=False, upper=0.25) takes the same report for each hour as load.britain (with symt=True also
the reports of kind SY-MT at the hour, after the synoptic report and before the airfield reports: they are the hourly reports of 1993 to 1999 at four
of the stations) and keeps the same rule about years, judged on the look as sealed (upper=None: without the upper bound of 25 wet hours in 100).
It returns three arrays (the third added at 17:50 UTC, after the recount's second look showed that airfield reports almost never carry a code for the
past hour: of those taken 0.3 in 100, of synoptic reports 11.2 in 100):
  now  : 1 if the report says precipitation is falling at the time (observer's code 50 to 99, instrument's 40 to 99), 0 if not, -1 no report;
  hour : 1 if it is falling at the time OR the code says precipitation in the past hour and none now (observer's code 20 to 27: drizzle, rain, snow,
         rain and snow, freezing rain, showers of rain, of snow, of hail 'during the preceding hour but not at the time of observation'; instrument's 21 to 25),
         0 if neither, -1 no report.  So `hour` is the observer's own 'did anything fall in the hour that ends now', the nearest thing in these records
         to Germany's hourly indicator;
  syn  : 1 if the report taken for the hour is the synoptic report (FM-12) at the hour, else 0.  Only a synoptic report can say 'in the past hour',
         so the reading by the hour is to be made on synoptic reports alone."""
import glob, gzip, os, re, sys
import numpy as np
sys.path.insert(0, '/home/agent2/rain')
import load as L
PAST_MANUAL = range(20, 28); PAST_AUTO = range(21, 26)
def britain2(d, usaf, symt=False, upper=0.25, lower=0.03):
    best = {}
    for f in sorted(glob.glob(os.path.join(d, '%s-99999-*.gz' % usaf))):
        for line in gzip.open(f, 'rt', encoding='latin-1'):
            if len(line) < 60: continue
            typ = line[41:46]; mm = line[25:27]
            if typ == 'FM-12' and mm == '00': rank, shift = 0, 0
            elif symt and typ == 'SY-MT' and mm == '00': rank, shift = 0.5, 0
            elif typ == 'FM-15' and mm == '50': rank, shift = 1, 1
            elif typ == 'FM-15' and mm == '00': rank, shift = 2, 0
            else: continue
            t = L.hours_since(line[15:25]) + shift - L.N0
            if not 0 <= t < L.N1 - L.N0 or (t in best and best[t][0] <= rank): continue
            add = line[105:]; now = past = 0
            for c in re.findall(r'MW\d(\d\d)', add):
                if int(c) in L.WET_MANUAL: now = 1
                elif int(c) in PAST_MANUAL: past = 1
            for c in re.findall(r'AW\d(\d\d)', add):
                if int(c) in L.WET_AUTO: now = 1
                elif int(c) in PAST_AUTO: past = 1
            best[t] = (rank, now, 1 if (now or past) else 0)
    n = L.N1 - L.N0; a = np.full(n, -1, np.int8); b = np.full(n, -1, np.int8); syn = np.zeros(n, np.int8)
    for t, (r_, x, y_) in best.items(): a[t] = x; b[t] = y_; syn[t] = 1 if r_ == 0 else 0
    h, m, y = L.clock('Europe/London', L.N0, L.N1); kept = []
    a[y < 1949] = -1; b[y < 1949] = -1                                   # the one stray hour of 1948 (mended-u2.py)
    for yr in range(1949, 2025):
        q = y == yr; k = int((a[q] >= 0).sum()); s = float((a[q] == 1).sum()) / k if k else 0.0
        if k >= 6000 and s >= lower and (upper is None or s <= upper): kept.append(yr)
        else: a[q] = -1; b[q] = -1
    return a, b, kept, syn
