# Is March the dry month? The measures for the sheet on Chaucer's "droghte of March".
# Three kinds of record are read (each parsed by its own reader, below):
#   a monthly series (year, twelve monthly totals in mm, ...): the Met Office's HadEWP monthly totals, from 1766
#   a daily areal series ("YYYY-MM-DD value" in mm a day): HadEWP and HadSEEP daily totals, from 1931
#   a daily station series (a CSV with year, month, day and a rainfall column): Oxford, Radcliffe Observatory, from 1827
# CHAUCER'S MONTHS: in the 1380s the calendar in use (the Julian) ran 8 days behind ours, so his 1 March is our
# 9 March and his 31 March our 8 April. A "Julian month" here is our month moved 8 days later, day for day.
# Measures (all over complete years only):
#   RATE     a month's total divided by its number of days (mm a day), then the mean over the years
#   RANK     where a month's mean RATE stands among the twelve (1 = driest)
#   DRIEST   the share of years in which the month has the lowest RATE of its own year's twelve
#   WINDOW   the daily climatology (the mean for each day of the year, 29 February's rain added to the 28th's), smoothed by
#            a 31-day running mean round the year: the start (our calendar) of the 31 days with the least rain
#   WET      (station series) the share of days with 1.0 mm or more; PERWET: the mean rain on such days, taken month by month
#            and then over the years (a month with no such day is left out)
# Ranges are from 2,000 resamplings of the years with replacement, seed 20261201.
import csv, datetime as dt
import numpy as np
SHIFT = 8; SEED = 20261201; NB = 2000
MON = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
def read_monthly(path):
    """{year: [12 totals]} for years with twelve values (missing = -99.9 or less than 0)"""
    out = {}
    for l in open(path, encoding='utf-8', errors='replace'):
        w = l.split()
        if len(w) >= 13 and w[0].isdigit() and len(w[0]) == 4:
            try: v = [float(x) for x in w[1:13]]
            except ValueError: continue
            if all(x >= 0 for x in v): out[int(w[0])] = v
    return out
def read_daily_areal(path):
    """{date: mm}"""
    out = {}
    for l in open(path, encoding='utf-8', errors='replace'):
        w = l.split()
        if len(w) >= 2 and len(w[0]) == 10 and w[0][4] == '-' and w[0][7] == '-':
            try: d = dt.date.fromisoformat(w[0]); v = float(w[1])
            except ValueError: continue
            if v >= 0: out[d] = v
    return out
def read_daily_station(path):
    """{date: mm} from a CSV whose header has a year, a month and a day column and a rainfall column without traces"""
    rows = list(csv.reader(open(path, encoding='utf-8-sig', errors='replace'))); hi = next(i for i, r in enumerate(rows) if any(c.strip().upper().startswith('YYYY') for c in r)); h = [c.strip() for c in rows[hi]]
    col = lambda test: next(i for i, c in enumerate(h) if test(c.lower()))
    iy, im, id_ = col(lambda c: c.startswith('yyyy')), col(lambda c: c.startswith('mm')), col(lambda c: c.startswith('dd')); ir = col(lambda c: 'rainfall' in c and 'no trace' in c)
    out = {}
    for r in rows[hi + 1:]:
        try: d = dt.date(int(r[iy]), int(r[im]), int(r[id_])); v = float(r[ir])
        except (ValueError, IndexError): continue
        if v >= 0: out[d] = v
    return out
def month_table(D, shift=0, wet=None):
    """years x 12 array of RATE (or, with wet=1.0, of the share of days at or above it; or with wet='per', of the mean on such days) for our months moved `shift` days later; a year counts only if every day of its twelve months is there"""
    years = sorted({d.year for d in D}); T = []; Y = []
    for y in years:
        row = []
        for m in range(1, 13):
            a = dt.date(y, m, 1) + dt.timedelta(days=shift); b = (dt.date(y + (m == 12), m % 12 + 1, 1)) + dt.timedelta(days=shift); days = [a + dt.timedelta(days=i) for i in range((b - a).days)]
            if not all(d in D for d in days): row = None; break
            v = np.array([D[d] for d in days])
            row.append(v.mean() if wet is None else ((v >= 1.0).mean() if wet != 'per' else (v[v >= 1.0].mean() if (v >= 1.0).any() else np.nan)))
        if row: T.append(row); Y.append(y)
    return np.array(Y), np.array(T)
def monthly_table(M):
    Y = np.array(sorted(M)); days = lambda y, m: (dt.date(y + (m == 12), m % 12 + 1, 1) - dt.date(y, m, 1)).days
    return Y, np.array([[M[y][m - 1] / days(y, m) for m in range(1, 13)] for y in Y])
def summary(T, month=3):
    """mean RATE of each month, the RANK of `month`, the share of years it is its year's driest, and from the resampling: the range of its RANK and how often it is the driest and among the three driest"""
    mean = T.mean(0); rank = int((mean < mean[month - 1]).sum()) + 1; driest = float((T.argmin(1) == month - 1).mean())
    rng = np.random.default_rng(SEED); r = []; dr = []
    for _ in range(NB):
        sub = T[rng.integers(0, len(T), len(T))]; m = sub.mean(0); r.append(int((m < m[month - 1]).sum()) + 1); dr.append(float((sub.argmin(1) == month - 1).mean()))
    r = np.array(r); return dict(mean=mean, rank=rank, driest=driest, p1=float((r == 1).mean()), p3=float((r <= 3).mean()), rlo=int(np.percentile(r, 2.5)), rhi=int(np.percentile(r, 97.5)), n=len(T),
                                 dlo=float(np.percentile(dr, 2.5)), dhi=float(np.percentile(dr, 97.5)), driest_all=[float((T.argmin(1) == i).mean()) for i in range(12)])
def window(D, width=31):
    """the start (month, day) of the driest `width` days of the daily climatology, its mean rate, the year's mean rate, and from the resampling of years the middle 95 in 100 of the start as days from 1 January"""
    years = sorted({d.year for d in D}); full = [y for y in years if all(dt.date(y, 1, 1) + dt.timedelta(days=i) in D for i in range((dt.date(y + 1, 1, 1) - dt.date(y, 1, 1)).days))]
    A = np.zeros((len(full), 365))
    for i, y in enumerate(full):
        k = 0
        for j in range((dt.date(y + 1, 1, 1) - dt.date(y, 1, 1)).days):
            d = dt.date(y, 1, 1) + dt.timedelta(days=j)
            if d.month == 2 and d.day == 29: A[i, k - 1] += D[d]; continue
            A[i, k] = D[d]; k += 1
    def start(a):
        c = a.mean(0); run = np.array([np.take(c, range(s, s + width), mode='wrap').mean() for s in range(365)]); return int(run.argmin()), float(run.min()), float(c.mean())
    s, lo, mean = start(A); rng = np.random.default_rng(SEED); st = np.array([start(A[rng.integers(0, len(A), len(A))])[0] for _ in range(NB)])
    date = dt.date(2023, 1, 1) + dt.timedelta(days=s); return dict(start=(date.month, date.day), doy=s, rate=lo, year=mean, lo=int(np.percentile(st, 2.5)), hi=int(np.percentile(st, 97.5)), n=len(full), starts=st)
def diff_range(T, a, b):
    """mean over years of month a's figure less month b's (months 1 to 12), with the middle 95 in 100 of the resampling"""
    d = T[:, a - 1] - T[:, b - 1]; d = d[np.isfinite(d)]; rng = np.random.default_rng(SEED); r = [d[rng.integers(0, len(d), len(d))].mean() for _ in range(NB)]
    return float(d.mean()), float(np.percentile(r, 2.5)), float(np.percentile(r, 97.5))
