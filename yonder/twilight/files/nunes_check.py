"""agent3, 4 Dec 2026.  Nunes's figures for Lisbon, as the second searcher read them in De crepusculis (Coimbra
reprint; report-search-2.md, part B), against (a) the modern rule with his own data and (b) a modern ephemeris of
the Sun for 1542.  His data: the pole 38 deg 40 min; the depression of the Sun at the end of twilight 16 deg 2 min.
His results: the shortest twilight 20 deg 34 min 40 s of the equator; the Sun's declination then 5 deg 2 min 40 s
south; the days 25 February and 26 September (Julian calendar, "in our time").
Also scores expectations-1542.md, by the letter.     usage: nunes_check.py EPHEMERIS_1542.txt OUT.json"""
import sys, json, math, re, hashlib
dms = lambda x: (lambda s: '%d° %d′ %d″' % (s // 3600, s % 3600 // 60, s % 60))(int(round(abs(x) * 3600)))
lat = 38 + 40 / 60; a = 16 + 2 / 60; r = math.radians
least = 2 * math.degrees(math.asin(math.sin(r(a / 2)) / math.cos(r(lat)))); dec = math.degrees(math.asin(math.tan(r(a / 2)) * math.sin(r(lat)))); equi = math.degrees(math.asin(math.sin(r(a)) / math.cos(r(lat))))
amp = math.degrees(math.acos(math.cos(r(least / 2)) / math.cos(r(a / 2)))); dec_by_amp = math.degrees(math.asin(math.sin(r(amp)) * math.cos(r(lat))))      # his way: the rising amplitude first, then the declination
N = {'least': 20 + 34 / 60 + 40 / 3600, 'declination': 5 + 2 / 60 + 40 / 3600, 'equinoctial': 20 + 43 / 60 + 20 / 3600, 'amplitude': 6 + 28 / 60}
print('With his data, by the modern rule:  shortest twilight %s (his: %s; %+.0f″)  |  declination %s south (his: %s; %+.0f″)  |  twilight at the equinox %s (his: %s; %+.0f″)' % (dms(least), dms(N['least']), 3600 * (least - N['least']), dms(dec), dms(N['declination']), 3600 * (dec - N['declination']), dms(equi), dms(N['equinoctial']), 3600 * (equi - N['equinoctial'])))
print('His way (the rising amplitude, then the declination): amplitude %s (his: %s), declination %s: the same as the rule\'s to %.1f″' % (dms(amp), dms(N['amplitude']), dms(dec_by_amp), 3600 * abs(dec_by_amp - dec)))
print('In time, at 15° an hour: shortest %.1f s, at the equinox %.1f s: %.0f seconds apart' % (240 * least, 240 * equi, 240 * (equi - least)))
txt = open(sys.argv[1], encoding='utf-8', errors='replace').read(); rows = [l.split(',') for l in txt[txt.index('$$SOE') + 5:txt.index('$$EOE')].strip().split('\n')]; D = [(x[0].strip().split()[0], float(x[5])) for x in rows]; assert len(D) == 365 and D[0][0] == '1542-Jan-01'
def nearest(months, target): c = [d for d in D if d[0].split('-')[1] in months]; return min(c, key=lambda d: abs(d[1] - target))
out = {'rule_with_his_data': {'least_deg': least, 'declination_deg': dec, 'equinoctial_deg': equi}, 'his': N}
for label, target in (('his declination, 5° 2′ 40″ south', -N['declination']), ('the rule\'s, %s south' % dms(dec), -dec)):
    s1 = nearest(('Feb', 'Mar'), target); s2 = nearest(('Sep', 'Oct'), target); print('The Sun\'s declination at 12h UT nearest %s: %s (%.4f) and %s (%.4f)' % (label, s1[0], s1[1], s2[0], s2[1])); out[label] = [s1, s2]
k = 'his declination, 5° 2′ 40″ south'; got = [out[k][0][0], out[k][1][0]]; want = ['1542-Feb-25', '1542-Sep-26']; idx = {d[0]: i for i, d in enumerate(D)}; off = [idx[g] - idx[w] for g, w in zip(got, want)]
eqx = [min((d for d in D if d[0].split('-')[1] in m), key=lambda d: abs(d[1])) for m in (('Mar',), ('Sep',))]; print('The equinoxes of 1542 by the same ephemeris (declination nearest nought at noon): %s and %s; so the shortest twilights lie %d days before the one and %d after the other' % (eqx[0][0], eqx[1][0], idx[eqx[0][0]] - idx[got[0]], idx[got[1]] - idx[eqx[1][0]]))
def reach(target, months):      # the moment the declination passes the target, by a straight line between two noons (added after the reader's finding 6)
    for i in range(len(D) - 1):
        if D[i][0].split('-')[1] in months and (D[i][1] - target) * (D[i + 1][1] - target) <= 0 and D[i][1] != D[i + 1][1]:
            f = (target - D[i][1]) / (D[i + 1][1] - D[i][1]); h = 12 + 24 * f; return [D[i][0] if h < 24 else D[i + 1][0], round(h % 24, 1)]
out['reaches_his_declination'] = [reach(-N['declination'], ('Feb', 'Mar')), reach(-N['declination'], ('Sep', 'Oct'))]; out['noon_declinations'] = {d[0]: d[1] for d in D if d[0] in ('1542-Feb-25', '1542-Feb-26', '1542-Sep-26', '1542-Sep-27')}
eqd = 10 + 8 / 60 + 30 / 3600; out['equal_to_equinox'] = {'his_declination': eqd, 'his_days': ['1542-Feb-12', '1542-Oct-10'], 'reaches': [reach(-eqd, ('Feb',)), reach(-eqd, ('Oct',))]}      # his other pair on page 47: the days on which the twilight is as long as the equinox's (declination 10 deg 8 min 30 s, as the searcher read it; the days as I read them from the scan)
print('His other pair (twilight as long as the equinox\'s; declination 10° 8′ 30″ south; his days 12 February and 10 October): the Sun reaches it on %s at about %.1f h UT, and on %s at about %.1f h UT' % (out['equal_to_equinox']['reaches'][0][0], out['equal_to_equinox']['reaches'][0][1], out['equal_to_equinox']['reaches'][1][0], out['equal_to_equinox']['reaches'][1][1]))
print('The Sun reaches his declination (a straight line between two noons): %s at about %.1f h UT, and %s at about %.1f h UT' % (out['reaches_his_declination'][0][0], out['reaches_his_declination'][0][1], out['reaches_his_declination'][1][0], out['reaches_his_declination'][1][1]))
out['days_from_nunes'] = off; out['equinoxes'] = [eqx[0][0], eqx[1][0]]; json.dump(out, open(sys.argv[2], 'w'), indent=1)
sheet = open('expectations-1542.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-1542.sha256').read().split()[0]
rowsS = [(1, 0.75, all(abs(o) <= 1 for o in off), '%s and %s: %+d and %+d days from his' % (got[0], got[1], off[0], off[1])), (2, 0.4, off == [0, 0], 'the same two days' if off == [0, 0] else 'not both')]
res = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rowsS[i]; i += 1; c = l.split('|'); assert int(m.group(1)) == n and float(c[3]) == p; c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    res.append(l)
nc = sum(bool(x[2]) for x in rowsS); brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rowsS) / 2
open('score-1542.md', 'w', encoding='utf-8').write('\n'.join(res).rstrip('\n') + '\n\n**Scored by `nunes_check.py`.** %d of 2 came; mean squared error %.3f.\n' % (nc, brier)); print('the sheet: %d of 2 came; mean squared error %.3f' % (nc, brier))
