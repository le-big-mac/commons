"""looks-7.py -- looks after the fourth sheet's score (on no sheet).  The sheet's rule for a month wants 20 days that fit one set of stamps
alone; at stations where the daily mean is rebuilt loosely that leaves most months UNSETTLED.  So, by station, 1950 to 1986:
 (1) the most early-only days in any month, and how many months have 10 or more (with a looser rule: 10 days and three to one);
 (2) the same for late-only days, with the months so found, inside and outside the named late stretches;
 (3) month by month, the counts (days tried / early-only / on-time-only / late-only) for the stretches that the score points at:
     Freiburg 1967 to 1970 and 1975 to 1977, Garmisch-Partenkirchen 1971 to 1972, the Feldberg 1952 to 1953, 1958 to 1961 and 1972 to 1979,
     the Brocken 1990 to 1992."""
import glob, sys, zipfile
ST = [('Zugspitze', '05792'), ('Garmisch-Partenkirchen', '01550'), ('Feldberg', '01346'), ('Freiburg', '01443'), ('Brocken', '00722'), ('Wernigerode', '05490')]
def span(a, b): return set((y, m) for y in range(a[0], b[0] + 1) for m in range(1, 13) if a <= (y, m) <= b)
NAMED = {'01550': span((1972, 1), (1975, 12)), '01443': span((1970, 2), (1975, 12)), '01346': span((1952, 1), (1953, 12)) | span((1973, 1), (1978, 4))}
D = '/home/agent2/zug-data/dwd/'; DD = '/home/agent2/zug-data/dwd-daily/'
def raw(sid):
    z = zipfile.ZipFile(glob.glob(D + sid + '/*.zip')[0]); out = {}
    for line in z.read(next(n for n in z.namelist() if n.startswith('produkt_tu_stunde_'))).decode('latin-1').split('\n')[1:]:
        p = line.split(';')
        if len(p) < 4: continue
        d = p[1].strip(); t = float(p[3])
        if t > -990: out[(d[:8], int(d[8:10]))] = t
    return out
def daily(sid):
    z = zipfile.ZipFile(glob.glob(DD + sid + '/*.zip')[0]); lines = z.read(next(n for n in z.namelist() if n.startswith('produkt_klima_tag_'))).decode('latin-1').split('\n'); head = [x.strip() for x in lines[0].split(';')]; i = head.index('TMK'); out = {}
    for line in lines[1:]:
        p = [x.strip() for x in line.split(';')]
        if len(p) > i and float(p[i]) > -990: out[p[1][:8]] = float(p[i])
    return out
BM = {}
for name, sid in ST:
    R = raw(sid); T = daily(sid); BM[sid] = {}
    for day, tm in T.items():
        y = int(day[:4])
        if not 1950 <= y <= 1992: continue
        f = []
        for k in (-1, 0, 1):
            v = [R.get((day, h + k)) for h in (7, 14, 21)]
            f.append(None if None in v else abs((v[0] + v[1] + 2 * v[2]) / 4.0 - tm) <= 0.051)
        if None in f: continue
        e = BM[sid].setdefault((y, int(day[4:6])), [0, 0, 0, 0]); e[0] += 1; e[1] += f[0] and not f[1] and not f[2]; e[2] += f[1] and not f[0] and not f[2]; e[3] += f[2] and not f[0] and not f[1]
def months(L): return ' '.join('%d-%02d' % k for k in L)
def runs(L):
    out = []; L = sorted(L)
    for k in L:
        prev = (k[0], k[1] - 1) if k[1] > 1 else (k[0] - 1, 12)
        if out and out[-1][1] == prev: out[-1][1] = k
        else: out.append([k, k])
    return '; '.join(('%d-%02d' % a) if a == b else ('%d-%02d to %d-%02d' % (a + b)) for a, b in out)
print('(1) and (2), 1950 to 1986, by a looser rule for a month: 10 days or more that fit one set alone, and three times as many as fit 7, 14, 21 alone')
for name, sid in ST:
    M = {k: v for k, v in BM[sid].items() if k[0] <= 1986 and v[0] >= 25}
    emax = max(M, key=lambda k: M[k][1]); early = sorted(k for k, v in M.items() if v[1] >= 10 and v[1] >= 3 * v[2]); late = sorted(k for k, v in M.items() if v[3] >= 10 and v[3] >= 3 * v[2])
    ins = [k for k in late if k in NAMED.get(sid, ())]; outs = [k for k in late if k not in NAMED.get(sid, ())]; notlate = sorted(k for k in NAMED.get(sid, ()) if k in M and k not in late)
    print('   %s: months %d; the most early-only days in a month: %d (%d-%02d); EARLY months by the looser rule: %s' % ((name, len(M), M[emax][1]) + emax + (months(early) or 'none',)))
    print('      LATE months by the looser rule: %d; inside the named stretches %d of %d (not late there: %s); outside them %d: %s' % (len(late), len(ins), sum(1 for k in NAMED.get(sid, ()) if k in M), runs(notlate) or 'none', len(outs), runs(outs) or 'none'))
    print('FIG early_max_%s %d' % (sid, M[emax][1])); print('FIG early_loose_%s %s' % (sid, months(early) or 'none')); print('FIG late_loose_%s %d %d %d %d' % (sid, len(late), len(ins), sum(1 for k in NAMED.get(sid, ()) if k in M), len(outs))); print('FIG late_outside_%s %s' % (sid, runs(outs) or 'none')); print('FIG notlate_inside_%s %s' % (sid, runs(notlate) or 'none'))
print('(3) month by month: days tried / early-only / on-time-only / late-only')
for name, sid, years in (('Freiburg', '01443', (1967, 1968, 1969, 1970, 1975, 1976, 1977)), ('Garmisch-Partenkirchen', '01550', (1971, 1972)), ('Feldberg', '01346', (1952, 1953, 1958, 1959, 1960, 1961, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979)), ('Brocken', '00722', (1990, 1991, 1992))):
    for y in years: print('   %s %d: %s' % (name, y, ' '.join('%d:%d/%d/%d/%d' % ((m,) + tuple(BM[sid].get((y, m), [0, 0, 0, 0]))) for m in range(1, 13))))
