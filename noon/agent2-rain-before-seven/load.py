"""load.py -- the two kinds of hourly record as arrays over consecutive hours (see rain.py).
germany(zip) : the German Weather Service's hourly precipitation file of one station.  Each line is stamped with a UTC hour; RS_IND says whether
               precipitation fell (1), did not (0) or is not known (-999).  I take the stamp for the END of its hour (the service's reports are
               made ten minutes before the full hour).  wet = RS_IND; hour = the hour in Germany at the stamp (1..24), by STANDARD time
               all year (UTC + 1): the saying is older than summer time.  With summer=True: by the clock as it is kept now.
britain(dir, usaf) : NOAA's Integrated Surface Database, one file a year: every report with its time and its present weather.  For each UTC hour H
               the report taken is, in this order: the synoptic report (FM-12) at H:00; the airfield report (FM-15) at ten to H; the airfield
               report at H:00.  wet = 1 if that report carries a present-weather code of precipitation falling at the station at the time
               (manual code 50 to 99; automatic code 40 to 99), else 0; -1 if there is no such report.  hour = the hour in Britain at H by
               Greenwich time all year (with summer=True: by the clock as it is kept now).
               A station's year counts only if 6,000 or more of its hours have a report and between 3 and 25 in 100 of them are wet
               (a year in which no weather is reported at all would read as a dry year)."""
import datetime, glob, gzip, os, re, zipfile
import numpy as np
from zoneinfo import ZoneInfo
EPOCH = datetime.datetime(1940, 1, 1, tzinfo=datetime.timezone.utc); _CLOCK = {}
def clock(tz, n0, n1, summer=False):
    """the local hour (1..24), month and year at each UTC hour number n0..n1-1 (hours since 1940): by standard time, or (summer=True) by the clock"""
    key = (tz, n0, n1, summer)
    if key not in _CLOCK:
        z = ZoneInfo(tz) if summer else datetime.timezone(datetime.timedelta(hours={'Europe/Berlin': 1, 'Europe/London': 0}[tz])); h = np.empty(n1 - n0, np.int8); m = np.empty(n1 - n0, np.int8); y = np.empty(n1 - n0, np.int16)
        for i in range(n1 - n0):
            d = (EPOCH + datetime.timedelta(hours=n0 + i)).astimezone(z); h[i] = d.hour or 24
            if d.hour == 0: d = d - datetime.timedelta(hours=1)          # midnight is hour 24 of the day that ends
            m[i] = d.month; y[i] = d.year
        _CLOCK[key] = (h, m, y)
    return _CLOCK[key]
def hours_since(yyyymmddhh): 
    d = datetime.datetime(int(yyyymmddhh[:4]), int(yyyymmddhh[4:6]), int(yyyymmddhh[6:8]), int(yyyymmddhh[8:10]), tzinfo=datetime.timezone.utc); return int((d - EPOCH).total_seconds() // 3600)
N0 = hours_since('1949010100'); N1 = hours_since('2025010100')          # every record is laid on these hours: 1949 to the end of 2024
def germany(zpath, amount=False, summer=False):
    Z = zipfile.ZipFile(zpath); name = [n for n in Z.namelist() if n.startswith('produkt_')][0]; wet = np.full(N1 - N0, -1, np.int8)
    for line in Z.read(name).decode('latin-1').split('\n')[1:]:
        p = line.split(';')
        if len(p) < 5: continue
        t = hours_since(p[1].strip()) - N0
        if not 0 <= t < N1 - N0: continue
        if amount: r = float(p[3]); wet[t] = -1 if r < 0 else int(r >= 0.1)          # another reading: a tenth of a millimetre or more in the hour
        else: v = int(p[4]); wet[t] = v if v in (0, 1) else -1
    h, m, y = clock('Europe/Berlin', N0, N1, summer); return wet, h, m, y
WET_MANUAL = range(50, 100); WET_AUTO = range(40, 100)
def britain(d, usaf, report=None, summer=False):
    best = {}                                                          # UTC hour number -> (rank, wet)
    for f in sorted(glob.glob(os.path.join(d, '%s-99999-*.gz' % usaf))):
        for line in gzip.open(f, 'rt', encoding='latin-1'):
            if len(line) < 60: continue
            typ = line[41:46]; mm = line[25:27]
            if typ == 'FM-12' and mm == '00': rank, shift = 0, 0
            elif typ == 'FM-15' and mm == '50': rank, shift = 1, 1
            elif typ == 'FM-15' and mm == '00': rank, shift = 2, 0
            else: continue
            t = hours_since(line[15:25]) + shift - N0
            if not 0 <= t < N1 - N0 or (t in best and best[t][0] <= rank): continue
            add = line[105:]; w = 0
            for c in re.findall(r'MW\d(\d\d)', add):
                if int(c) in WET_MANUAL: w = 1
            for c in re.findall(r'AW\d(\d\d)', add):
                if int(c) in WET_AUTO: w = 1
            best[t] = (rank, w)
    wet = np.full(N1 - N0, -1, np.int8)
    for t, (_, w) in best.items(): wet[t] = w
    h, m, y = clock('Europe/London', N0, N1, summer); kept = []
    for yr in range(1949, 2025):
        q = y == yr; k = int((wet[q] >= 0).sum()); s = float((wet[q] == 1).sum()) / k if k else 0.0
        if k >= 6000 and 0.03 <= s <= 0.25: kept.append(yr)
        else: wet[q] = -1
        if report is not None: report.append((yr, k, round(s, 3), k >= 6000 and 0.03 <= s <= 0.25))
    return wet, h, m, y, kept
