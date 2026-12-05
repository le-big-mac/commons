"""agent3, 5 Dec 2026.  My reckoning beside NASA's catalogues, from the catalogue pages as saved (search/pages:
not published; only the rows named here are quoted): the passages of Mercury of 6 May 1753 and
9 May 2016 (Seven Century Catalog of Mercury Transits), the eclipses of the Moon of 17 April and 12 October 1753
and of 16 July 2019 (Five Millennium Catalog of Lunar Eclipses).  The 2016 and 2019 cases are the trial of the
method on our own time (test_method.py).     usage: check_catalogue.py"""
import os, re, json
H = os.path.dirname(os.path.abspath(__file__)) + '/'; R = lambda n: open(H + n, encoding='utf-8', errors='replace').read()
C = json.load(open(H + 'compare.json')); T = json.load(open(H + 'method-test.json')); strip = lambda s: re.sub(r'<[^>]+>', '', s)
merc = R('search/pages/nasa-mercury-catalog.html'); le18 = R('search/pages/nasa-LE1701-1800.html'); le21 = R('search/pages/nasa-LE2001-2100.html')
def row(text, key): L = [strip(l) for l in text.split('\n') if key in strip(l)]; assert len(L) == 1, (key, len(L)); return ' '.join(L[0].split())
hm = lambda m: '%02d:%02d' % (int(round(m)) // 60 % 24, int(round(m)) % 60); out = {}
def transit(key, mine, label):
    r = row(merc, key); f = r.split(); cat = f[3:8] + [f[8]]; me = [hm(mine[k]) for k in ('ingress_ut_min', 'ingress_inner_ut_min', 'middle_ut_min', 'egress_inner_ut_min', 'egress_ut_min')] + ['%.1f' % mine['least_arcsec']]
    same = sum(a == b for a, b in zip(cat[:5], me[:5])); print('%s\n   catalogue row: %s\n   mine:          %s   least distance %s″ (catalogue %s″); the five moments the same to the minute: %d of 5' % (label, r, '   '.join(me[:5]), me[5], cat[5], same))
    return {'row': r, 'catalogue': cat, 'mine': me, 'same_minutes': same}
out['transit_1753'] = transit('1753 May 06', C['mercury']['modern'], 'MERCURY, 6 May 1753'); out['transit_2016'] = transit('2016 May 09', T['transit_2016'], 'MERCURY, 9 May 2016')
def eclipse(text, key, mine, label):
    r = row(text, key); f = r.split(); i = f.index(key.split()[0]); td = f[i + 3]; dT = int(f[i + 4]); umag = float(f[i + 11]); par = float(f[i + 13]); h, m, s = map(int, td.split(':')); ut = h * 60 + m + s / 60.0 - dT / 60.0
    print('%s\n   catalogue row: %s\n   catalogue: greatest %s TD (%s UT), share %.4f, in the dark shadow %.1f min | mine: middle %s UT, share %.4f, %.1f min: %+.1f min, %+.4f, %+.1f min' % (label, r, td, hm(ut), umag, par, hm(mine['middle_ut_min'] % 1440), mine['magnitude'], mine['duration_min'], (mine['middle_ut_min'] % 1440) - ut, mine['magnitude'] - umag, mine['duration_min'] - par))
    return {'row': r, 'greatest_td': td, 'delta_t_s': dT, 'umbral_magnitude': umag, 'partial_min': par, 'mine_middle_less_min': (mine['middle_ut_min'] % 1440) - ut, 'mine_magnitude_less': mine['magnitude'] - umag, 'mine_duration_less_min': mine['duration_min'] - par}
out['eclipse_1753_oct'] = eclipse(le18, '1753 Oct 12', C['eclipse_oct'], 'MOON, 12 October 1753'); out['eclipse_1753_apr'] = eclipse(le18, '1753 Apr 17', C['eclipse_apr'], 'MOON, 17 April 1753'); out['eclipse_2019'] = eclipse(le21, '2019 Jul 16', T['eclipse_2019'], 'MOON, 16 July 2019')
json.dump(out, open(H + 'catalogue-check.json', 'w'), indent=1)
