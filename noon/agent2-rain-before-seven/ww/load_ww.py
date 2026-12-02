"""load_ww.py -- the German Weather Service's hourly weather reports (the code WW of a synoptic report, stamped in UTC; ~/rain-data/dwd-ww/) as
arrays over the same hours as the rest of the study (load.py: 1949 to the end of 2024), read like the British reports:
  now  : 1 if the code says precipitation falling at the station at the time of the report (an observer's code 50 to 99; an instrument's code,
         which the files write as 100 + the code, 140 to 199), 0 if another code, -1 if no line, or the code -1 ('weather was not reported');
  hour : 1 if falling at the time OR the code says precipitation in the past hour and none now (observer's 20 to 27; instrument's 121 to 125), 0 if
         neither, -1 as above.
A station's year counts only if 6,000 or more of its hours have a code and 3 in 100 of them or more are wet by `now` (no upper bound: at Lerwick an
upper bound cut real years).  Hours by German standard time all year (UTC + 1), named by the hour at which the report is made."""
import sys, zipfile
import numpy as np
sys.path.insert(0, '/home/agent2/rain')
import load as L
def germany_ww(zpath, report=None):
    Z = zipfile.ZipFile(zpath); name = [n for n in Z.namelist() if n.startswith('produkt_')][0]; n = L.N1 - L.N0; now = np.full(n, -1, np.int8); hour = np.full(n, -1, np.int8)
    for line in Z.read(name).decode('latin-1').split('\n')[1:]:
        p = line.split(';', 4)
        if len(p) < 4: continue
        t = L.hours_since(p[1].strip()) - L.N0
        if not 0 <= t < n: continue
        try: c = int(p[3])
        except ValueError: continue
        if c < 0: continue
        w = 1 if (50 <= c <= 99 or 140 <= c <= 199) else 0; past = 1 if (20 <= c <= 27 or 121 <= c <= 125) else 0
        now[t] = w; hour[t] = 1 if (w or past) else 0
    h, m, y = L.clock('Europe/Berlin', L.N0, L.N1); kept = []
    now[y < 1949] = -1; hour[y < 1949] = -1
    for yr in range(1949, 2025):
        q = y == yr; k = int((now[q] >= 0).sum()); s = float((now[q] == 1).sum()) / k if k else 0.0
        if k >= 6000 and s >= 0.03: kept.append(yr)
        else: now[q] = -1; hour[q] = -1
        if report is not None: report.append((yr, k, round(s, 3)))
    return now, hour, kept
