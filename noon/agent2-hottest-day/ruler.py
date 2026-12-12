# ruler.py WORKDIR : the measuring program (clim.py) and the scorer (score.py) tried on made-up stations whose answers are
# known, before any real station is measured.  It writes made-up station files in the weather service's form into WORKDIR
# (which must be empty) and prints what the programs make of them beside what was put in.
import datetime, math, os, subprocess, sys, zipfile
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import clim
work = sys.argv[1]; assert os.path.isdir(work) and not os.listdir(work), 'the working folder must be there and empty'
W = 2 * math.pi / 365
HEAD = 'STATIONS_ID;MESS_DATUM;QN_3;  FX;  FM;QN_4; RSK;RSKF; SDK;SHK_TAG;  NM; VPM;  PM; TMK; UPM; TXK; TNK; TGK;eor'

def truth(c1, a2, c2):
    g = np.arange(0, 365, 0.001); y = 9 * np.cos(W * (g - c1)) + a2 * np.cos(2 * W * (g - c2))
    return clim.lag(float(g[int(np.argmax(y))]), clim.JUN21), clim.lag(float(g[int(np.argmin(y))]), clim.DEC21)

def make(sid, c1, a2, c2, rng, noise=3.5, first=1961, last=2020, holes={}, dropped_years=()):
    """a made-up station: a yearly wave with its crest on day c1, a half-yearly wave of size a2 with a crest on day c2,
    weather that lingers from day to day; holes = {year: number of days without a value}; dropped_years lack altogether"""
    lines = [HEAD]; e = 0.0; day = datetime.date(first, 1, 1)
    while day.year <= last:
        e = 0.7 * e + rng.normal(0, noise * math.sqrt(1 - 0.49))
        if day.year not in dropped_years:
            md = (day.month, day.day); k = clim.IDX.get(md)
            base = 9 + 9 * math.cos(W * (k - c1)) + a2 * math.cos(2 * W * (k - c2)) if k is not None else 5.0   # 29 February gets any value: it must be left out
            t = base + e; miss = day.timetuple().tm_yday <= holes.get(day.year, 0)
            v = '-999' if miss else '%.1f' % t; vx = '-999' if miss else '%.1f' % (t + 4); vn = '-999' if miss else '%.1f' % (t - 4)
            lines.append('%11s;%s;   10;-999;-999;   10;-999;-999;-999;-999;-999;-999;-999;%7s;-999;%7s;%7s;-999;eor' % (sid, day.strftime('%Y%m%d'), v, vx, vn))
        day += datetime.timedelta(days=1)
    p = os.path.join(work, 'tageswerte_KL_%s_%d0101_%d1231_hist.zip' % (sid, first, last))
    with zipfile.ZipFile(p, 'w') as z:
        z.writestr('produkt_klima_tag_%d0101_%d1231_%s.txt' % (first, last, sid), '\r\n'.join(lines) + '\r\n'); z.writestr('Metadaten_Geographie_%s.txt' % sid, 'made up')
    return p

rng = np.random.default_rng(7); bad = 0
print('PART 1: the measuring program on made-up stations (lags in days; "put in" is worked out from the made-up curve itself)')
cases = [('90001', 200.0, 0.0, 0.0, 'one wave a year, crest on 20 July'), ('90002', 215.0, 0.0, 0.0, 'one wave, crest on 4 August'),
         ('90003', 205.0, 0.9, 190.0, 'two waves: summer later than winter'), ('90004', 205.0, 0.9, 10.0, 'two waves: the other way'),
         ('90005', 232.0, 0.5, 220.0, 'an island: crest late in August')]
for sid, c1, a2, c2, what in cases:
    p = make(sid, c1, a2, c2, rng); vals = clim.read_station(p); ts, tw = truth(c1, a2, c2)
    for (y0, y1) in clim.PERIODS:
        m = clim.measures(vals['TMK'], y0, y1); ok = abs(m['summer'] - ts) <= 3 * m['spread'] + 0.5 and abs(m['winter'] - tw) <= 3 * m['spread'] + 2.5 and m['years'] == 30
        bad += 0 if ok else 1
        print('  %s %d-%d (%s): summer lag found %.1f, put in %.1f; winter lag found %.1f, put in %.1f; spread %.1f; years %d: %s' % (sid, y0, y1, what, m['summer'], ts, m['winter'], tw, m['spread'], m['years'], 'as it should' if ok else 'NOT AS IT SHOULD'))
    mx = clim.measures(vals['TXK'], 1991, 2020); mn = clim.measures(vals['TNK'], 1991, 2020); m = clim.measures(vals['TMK'], 1991, 2020)
    ok = abs(mx['summer'] - m['summer']) < 0.6 and abs(mn['summer'] - m['summer']) < 0.6 and abs(mx['mean'] - m['mean'] - 4) < 0.01 and abs(m['amp'] - 9) < 0.5; bad += 0 if ok else 1
    print('     its highest and lowest of the day (made 4 degrees above and below): lags %.1f and %.1f, means %.2f above and %.2f below, half-range %.2f (put in 9): %s' % (mx['summer'], mn['summer'], mx['mean'] - m['mean'], m['mean'] - mn['mean'], m['amp'], 'as it should' if ok else 'NOT AS IT SHOULD'))
print('PART 2: which years count, and which stations qualify')
for sid, holes, dropped, want in (('90011', {1995: 10, 2003: 10}, (), 30), ('90012', {1995: 11, 2003: 12}, (), 28), ('90013', {1995: 11, 2003: 12, 2010: 40}, (), None), ('90014', {}, (1991, 1992), 28), ('90015', {}, (1991, 1992, 2020), None)):
    p = make(sid, 205.0, 0.5, 190.0, rng, first=1991, holes=holes, dropped_years=dropped); vals = clim.read_station(p); m = clim.measures(vals['TMK'], 1991, 2020); m61 = clim.measures(vals['TMK'], 1961, 1990)
    got = m['years'] if m else None; ok = got == want and m61 is None; bad += 0 if ok else 1
    print('  %s: days without a value %s, years lacking %s: years that count %s (should be %s); 1961-1990, of which the file has nothing: %s: %s' % (sid, holes or 'none', list(dropped) or 'none', got if got else 'does not qualify', want if want else 'does not qualify', 'does not qualify' if m61 is None else 'QUALIFIES', 'as it should' if ok else 'NOT AS IT SHOULD'))
print('PART 3: 29 February is left out: the made-up files give it 5.0 degrees every leap year, and no curve shows a dent')
vals = clim.read_station(os.path.join(work, [f for f in os.listdir(work) if '_90001_' in f][0])); m = clim.measures(vals['TMK'], 1991, 2020)
dent = float(m['curve'][clim.IDX[(2, 28)]] - (m['curve'][clim.IDX[(2, 27)]] + m['curve'][clim.IDX[(3, 1)]]) / 2); ok = abs(dent) < 1.5; bad += 0 if ok else 1
print('  28 February against its neighbours: %.2f degrees: %s' % (dent, 'as it should' if ok else 'NOT AS IT SHOULD'))
print('RULER, measuring: %d not as it should' % bad)
