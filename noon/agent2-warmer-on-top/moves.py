"""moves.py OUT.json -- the count split by WHERE THE LOWER STATION STOOD (the checker's "one thing", run again by a program of my own; on no
sheet).  Each lower station's sites are read from its archive's Metadaten_Geographie file; two entries less than half a kilometre apart count
as one site.  For each pair and each site: the hours, the hours warmer on top, January at 7 o'clock, July at 5 o'clock, December to February,
the mean gap, and the 288 squares of month and hour.  Also year by year: the share of all hours and of the hours from December to February.
Clocks by the files' names (dwd.py), as on the page."""
import glob, json, math, sys, zipfile
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import dwd
D = '/home/agent2/zug-data/dwd/'; PAIRS = [('Z', 'Zugspitze', '05792', 'Garmisch-Partenkirchen', '01550'), ('F', 'Feldberg', '01346', 'Freiburg', '01443'), ('B', 'Brocken', '00722', 'Wernigerode', '05490')]
MON = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
def km(a, b):
    x = math.sin(math.radians(b[0] - a[0]) / 2) ** 2 + math.cos(math.radians(a[0])) * math.cos(math.radians(b[0])) * math.sin(math.radians(b[1] - a[1]) / 2) ** 2; return 2 * 6371.0 * math.asin(math.sqrt(x))
def sites(sid, first):
    """the station's sites from the day `first` on: [(from 'YYYY-MM-DD', height, (lat, lon)), ...], entries under half a kilometre apart joined"""
    z = zipfile.ZipFile(glob.glob(D + sid + '/*.zip')[0]); t = z.read(next(n for n in z.namelist() if n.startswith('Metadaten_Geographie_') and n.endswith('.txt'))).decode('latin-1').split('\n'); out = []
    for l in t[1:]:
        p = [x.strip() for x in l.split(';')]
        if len(p) < 6 or not p[4]: continue
        frm = '%s-%s-%s' % (p[4][:4], p[4][4:6], p[4][6:8]); to = '%s-%s-%s' % (p[5][:4], p[5][4:6], p[5][6:8]) if p[5] else '9999-12-31'
        if to < first: continue
        pos = (float(p[2]), float(p[3]))
        if out and km(out[-1][2], pos) < 0.5: out[-1] = (out[-1][0], float(p[1]), out[-1][2], out[-1][3] + [float(p[1])]); continue
        out.append((frm, float(p[1]), pos, [float(p[1])]))
    return out
def date_words(d): return '%d %s %s' % (int(d[8:10]), MON[int(d[5:7]) - 1], d[:4])
OUT = {}
for key, top, a, foot, b in PAIRS:
    A, _ = dwd.series(glob.glob(D + a + '/*.zip')[0]); B, _ = dwd.series(glob.glob(D + b + '/*.zip')[0]); hours = sorted(h for h in A if h in B and dwd.when(h)[0] <= 2025)
    y0, m0, d0, _h = dwd.when(hours[0]); first = '%04d-%02d-%02d' % (y0, m0, d0); S = sites(b, first); ST = sites(a, first)
    print('%s: %s over %s.  The lower station\'s sites since %s: %s' % (key, top, foot, first, '; '.join('from %s at %s m%s' % (date_words(s[0]), ', then '.join('%.0f' % x for x in s[3]), '' if i == 0 else ' (%.1f km from the one before)' % km(S[i - 1][2], s[2])) for i, s in enumerate(S))))
    print('   the summit station\'s sites: %s' % '; '.join('from %s at %.0f m' % (date_words(s[0]), s[1]) for s in ST))
    E = [dict(n=0, k=0, n7=0, k7=0, n5=0, k5=0, nw=0, kw=0, gap=0.0, grid=[[[0, 0] for _ in range(24)] for _ in range(12)]) for _ in S]; byyear = {}
    for h in hours:
        y, m, d, hr = dwd.when(h); day = '%04d-%02d-%02d' % (y, m, d); i = max(j for j, s in enumerate(S) if s[0] <= day or j == 0); e = E[i]; x = A[h] > B[h]
        e['n'] += 1; e['k'] += x; e['gap'] += B[h] - A[h]; g = e['grid'][m - 1][hr]; g[0] += x; g[1] += 1
        if m == 1 and hr == 7: e['n7'] += 1; e['k7'] += x
        if m == 7 and hr == 5: e['n5'] += 1; e['k5'] += x
        if m in (12, 1, 2): e['nw'] += 1; e['kw'] += x
        yy = byyear.setdefault(y, [0, 0]); yy[0] += 1; yy[1] += x
    views = []
    for i, (s, e) in enumerate(zip(S, E)):
        to = date_words(S[i + 1][0]) if i + 1 < len(S) else 'the end of 2025'
        print('   site %d (%.0f m, from %s until %s): hours %d, warmer on top %d (%.2f of 100); January at 7 o\'clock %d of %d (%.1f); July at 5 o\'clock %d of %d (%.1f); December to February %.2f; the foot warmer by %.2f degrees on average' % (
            i + 1, s[1], date_words(s[0]) if i else 'the first hour', to, e['n'], e['k'], 100.0 * e['k'] / e['n'], e['k7'], e['n7'], 100.0 * e['k7'] / e['n7'], e['k5'], e['n5'], 100.0 * e['k5'] / e['n5'], 100.0 * e['kw'] / e['nw'], e['gap'] / e['n']))
        for name, val in (('n', e['n']), ('k', e['k']), ('jan7_k', e['k7']), ('jan7_n', e['n7']), ('jul5_k', e['k5']), ('jul5_n', e['n5']), ('djf_k', e['kw']), ('djf_n', e['nw']), ('gap4', '%.4f' % (e['gap'] / e['n'])), ('height', '%.0f' % s[1]), ('from', s[0])): print('FIG %s_site%d_%s %s' % (key, i + 1, name, val))
        views.append({'height': round(s[1]), 'from': s[0], 'n': e['n'], 'k': e['k'], 'grid': e['grid']})
    print('FIG %s_sites %d' % (key, len(S)))
    for i in range(1, len(S)): print('FIG %s_move%d_km %.1f' % (key, i, km(S[i - 1][2], S[i][2])))
    assert sum(e['n'] for e in E) == len(hours)
    print('   by year, of 100 hours: ' + ' '.join('%d:%.1f' % (y, 100.0 * v[1] / v[0]) for y, v in sorted(byyear.items()) if v[0] >= 8000))
    # the 18 years before the end of 1967 and the 18 after (the move at Garmisch-Partenkirchen), for all three pairs, from the exact shares
    sh = {y: 100.0 * v[1] / v[0] for y, v in byyear.items() if v[0] >= 8000}; bef = [sh[y] for y in range(1950, 1968) if y in sh]; aft = [sh[y] for y in range(1968, 1986) if y in sh]
    top_before = max(bef); above = sum(1 for y in range(1968, 2026) if y in sh and sh[y] > top_before); since = sum(1 for y in range(1968, 2026) if y in sh)
    print('   the years 1950 to 1967: %d with hours, of 100 hours on average %.2f, the largest %.4f; the years 1968 to 1985: %d with hours, on average %.2f; of the %d years from 1968 to 2025, %d have more than the largest before' % (len(bef), sum(bef) / len(bef), top_before, len(aft), sum(aft) / len(aft), since, above))
    for name, val in (('before18', '%.2f' % (sum(bef) / len(bef))), ('before18_years', len(bef)), ('after18', '%.2f' % (sum(aft) / len(aft))), ('after18_years', len(aft)), ('year_max_before', '%.4f' % top_before), ('years_above_after', above), ('years_after', since)): print('FIG %s_%s %s' % (key, name, val))
    # July at 5 o'clock in the ten Julys before 23 November 2006 (the last move of Freiburg's station) and the ten after, for all three pairs
    j = {'before': [0, 0], 'after': [0, 0]}
    for h in hours:
        y, m, d, hr = dwd.when(h)
        if m == 7 and hr == 5 and 1997 <= y <= 2016: e = j['before' if y <= 2006 else 'after']; e[1] += 1; e[0] += A[h] > B[h]
    print('   July at 5 o\'clock, the ten Julys 1997 to 2006: %d of %d; the ten Julys 2007 to 2016: %d of %d' % (j['before'][0], j['before'][1], j['after'][0], j['after'][1]))
    for w in ('before', 'after'): print('FIG %s_jul5_ten_%s_k %d' % (key, w, j[w][0])); print('FIG %s_jul5_ten_%s_n %d' % (key, w, j[w][1]))
    OUT[key] = views
if len(sys.argv) > 1: json.dump(OUT, open(sys.argv[1], 'w'), sort_keys=True); print('wrote moves.json')
