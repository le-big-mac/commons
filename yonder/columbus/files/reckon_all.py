"""agent3, 5 Dec 2026.  Every eclipse of the Moon printed in Regiomontanus's Calendar of 1474 and in the table of
Zacuto's almanac of 1496, held against the sky: the Sun and the Moon from NASA/JPL's Horizons (ephem-all/, fetched
by fetch_all.py) and my reckoning of the Earth's dark shadow (skylib.py, as for 1504).
An almanac's error is its printed middle less the modern middle, in the sundial (apparent) time of its own meridian,
minutes; above nought the almanac is late.  The same in mean time is kept beside it.
Zacuto's rows are counted twice, as rule-zacuto.md fixed before any of this was reckoned: by the letter, and mended.
usage: reckon_all.py TRANSCRIPTION.json EPHEMDIR OUT.json"""
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import skylib as K
LON_N = 11 + 5 / 60.0; LON_S = -(5 + 40 / 60.0)
def jdn(y, m, d): return 367 * y - int(7 * (y + 5001 + int((m - 9) / 7)) / 4) + int(275 * m / 9) + d + 1729777
assert jdn(1504, 3, 1) == 2270454
def feria(y, m, d): return (jdn(y, m, d) + 1) % 7 + 1      # 1 = Sunday ... 7 = Saturday
assert feria(1504, 3, 1) == 6      # a Friday
T = json.load(open(sys.argv[1])); root = sys.argv[2]; out = {'regiomontanus': [], 'zacuto': []}; sky = {}
def modern(y, m, d):
    key = '%04d-%02d-%02d' % (y, m, d)
    if key in sky: return sky[key]
    s = os.path.join(root, key, 'sun', 'answer.txt'); mo = os.path.join(root, key, 'moon', 'answer.txt')
    if not (os.path.exists(s) and os.path.exists(mo)): sky[key] = None; return None
    jd0 = float(jdn(y, m, d)); R = K.lunar(s, mo, jd0); Su = K.table(s, K.COLS); Mn = K.table(mo, K.COLS); mm = [(j - jd0) * 1440.0 for j in Su['jd']]
    R['window'] = [mm[0], mm[-1]]; R['least_inside'] = bool(mm[0] + 30 < R['middle_ut_min'] < mm[-1] - 30); R['umbral'] = bool(R['magnitude'] > 0 and 'begin_ut_min' in R and R['least_inside'])
    if R['magnitude'] >= 1:
        dist = [3600.0 * K.sep((a + 180.0) % 360.0, -b, c, e) for a, b, c, e in zip(Su[K.COLS[0]], Su[K.COLS[1]], Mn[K.COLS[0]], Mn[K.COLS[1]])]; inner = K.crossings(mm, dist, R['umbra_arcsec'] - R['moon_half_width_arcsec'])
        if len(inner) == 2: R['total_min'] = inner[1][0] - inner[0][0]
    sky[key] = R; return R
for r in T['calendar']:
    if r['body'] != 'moon': continue
    M = modern(r['year'], r['month'], r['day']); p = r['hours'] * 60 + r['minutes']; half = r['half_h'] * 60 + r['half_m']
    row = dict(year=r['year'], month=r['month'], day=r['day'], leaf=r['leaf'], box=r['box'], printed_middle=p, printed_half=half, printed_points=r['points'], printed_whole=bool(r['points'] == 0))
    if M and M['umbral']:
        loc = M['middle_ut_min'] + 4 * LON_N; row.update(umbral=True, modern_middle_mean=loc, modern_middle_apparent=loc + M['equation_of_time_min'], eot=M['equation_of_time_min'], err_apparent=p - loc - M['equation_of_time_min'], err_mean=p - loc,
            modern_length=M['duration_min'], err_length=2 * half - M['duration_min'], magnitude=M['magnitude'], modern_whole=bool(M['magnitude'] >= 1), middle_ut_min=M['middle_ut_min'], middle_greenwich_printed=p - 4 * LON_N)
    else: row.update(umbral=False, magnitude=(M or {}).get('magnitude'), penumbral=(M or {}).get('penumbral_magnitude'), least_inside=(M or {}).get('least_inside'))
    out['regiomontanus'].append(row)
REG = {(r['year'], r['month'], r['day']): r for r in out['regiomontanus']}
for z in T['zacuto']:
    if z['table'] != 'moon': continue
    y, m, d = z['year'], z['month'], z['day']; b = z['hours'] * 60 + z['minutes']; e = z['end_h'] * 60 + z['end_m']; row = dict(year=y, month=m, day=d, digits=z['digits'], feria_printed=z['feria'], feria_of_printed_date=feria(y, m, d), printed_first=b, printed_end=e)
    # by the letter
    M = modern(y, m, d); eL = e + (1440 if e < b else 0); midL = (b + eL) / 2.0; row['letter'] = dict(middle=midL, length=eL - b, has_sky=bool(M and M['umbral']))
    if M and M['umbral']:
        loc = M['middle_ut_min'] + 4 * LON_S; row['letter'].update(err_apparent=midL - loc - M['equation_of_time_min'], err_mean=midL - loc, err_length=eL - b - M['duration_min'], middle_greenwich_printed=midL - 4 * LON_S)
    # mended (rule-zacuto.md)
    y2 = y + 1 if (y, m) in ((1514, 1), (1515, 1)) else y; M2 = modern(y2, m, d); e2 = e
    if (y, m) in ((1494, 9),): e2 = e + 18 * 60      # 2 h 33 -> 20 h 33
    if (y, m) in ((1509, 6), (1511, 10)): e2 = e + 10 * 60      # 2 h -> 12 h
    as_middle = y >= 1514; mid2 = float(b) if as_middle else (b + e2) / 2.0; len2 = 2.0 * (e2 - b) if as_middle else float(e2 - b)
    row['mended'] = dict(year=y2, middle=mid2, length=len2, first_is_middle=as_middle, feria_of_date=feria(y2, m, d), has_sky=bool(M2 and M2['umbral']))
    if M2 and M2['umbral']:
        loc = M2['middle_ut_min'] + 4 * LON_S; row['mended'].update(err_apparent=mid2 - loc - M2['equation_of_time_min'], err_mean=mid2 - loc, err_length=len2 - M2['duration_min'], magnitude=M2['magnitude'], middle_greenwich_printed=mid2 - 4 * LON_S, modern_middle_apparent=loc + M2['equation_of_time_min'])
        g = REG.get((y2, m, d))
        if g and g.get('umbral'): row['mended']['regiomontanus_less_zacuto_printed'] = g['printed_middle'] - mid2; row['mended']['apart_greenwich'] = g['middle_greenwich_printed'] - row['mended']['middle_greenwich_printed']
    g = REG.get((y, m, d))
    if g and g.get('umbral') and 'middle_greenwich_printed' in row['letter']: row['letter']['apart_greenwich'] = g['middle_greenwich_printed'] - row['letter']['middle_greenwich_printed']
    out['zacuto'].append(row)
json.dump(out, open(sys.argv[3], 'w'), indent=1)
def hm(x): x = int(round(x)); return '%d:%02d' % (x // 60, x % 60)
print("Regiomontanus's Calendar: printed middle (hours after noon at Nuremberg), the sky's middle by the sundial there, the error; the printed and the modern length; the size")
print('  date         printed  sky(app)  err app  err mean   eot | len pr  len sky  diff | points  size  kind agrees')
for r in out['regiomontanus']:
    if not r['umbral']: print('  %04d-%02d-%02d   %6s   NO ECLIPSE OF THE DARK SHADOW in the window (size %s, least inside %s)' % (r['year'], r['month'], r['day'], hm(r['printed_middle']), r.get('magnitude'), r.get('least_inside'))); continue
    print('  %04d-%02d-%02d   %6s   %6s   %+6.1f   %+6.1f  %+6.1f | %5d   %6.1f  %+5.1f |  %2d    %.3f  %s' % (r['year'], r['month'], r['day'], hm(r['printed_middle']), hm(r['modern_middle_apparent']), r['err_apparent'], r['err_mean'], r['eot'], 2 * r['printed_half'], r['modern_length'], r['err_length'], r['printed_points'], r['magnitude'], 'yes' if r['printed_whole'] == r['modern_whole'] else 'NO'))
print("Zacuto's table: by the letter, then mended")
for z in out['zacuto']:
    L = z['letter']; N = z['mended']
    print('  %04d-%02d-%02d  feria printed %d, of the date %d (mended year %d: %d) | letter: middle %6s length %5s err app %s | mended: middle %6s length %5s err app %s len err %s size %s | Regiomontanus less Zacuto, printed: %s; apart at Greenwich: %s' % (z['year'], z['month'], z['day'], z['feria_printed'], z['feria_of_printed_date'], N['year'], N['feria_of_date'],
        hm(L['middle']), hm(L['length']), ('%+.1f' % L['err_apparent']) if 'err_apparent' in L else 'no eclipse', hm(N['middle']), hm(N['length']), ('%+.1f' % N['err_apparent']) if 'err_apparent' in N else 'no eclipse', ('%+.1f' % N['err_length']) if 'err_length' in N else '-', ('%.3f' % N['magnitude']) if 'magnitude' in N else '-',
        ('%+.0f' % N['regiomontanus_less_zacuto_printed']) if 'regiomontanus_less_zacuto_printed' in N else '-', ('%+.1f' % N['apart_greenwich']) if 'apart_greenwich' in N else '-'))
