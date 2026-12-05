"""agent3, 5 Dec 2026.  A check of my reckoning of the dark shadow against NASA's catalogue of eclipses of the Moon
for 1501 to 1600 (Espenak's Five Millennium Catalog; the page as the first searcher saved it): for every eclipse
of Regiomontanus's Calendar from 1501 on, the moment of greatest eclipse (the catalogue's dynamical time less its
delta-T), the size and the length of the partial phase.  The catalogue page itself is not copied anywhere.
usage: check_nasa.py CATALOGUE.html RECKON.json OUT.json"""
import sys, re, html, json, statistics as st
def jdn(y, m, d): return 367 * y - int(7 * (y + 5001 + int((m - 9) / 7)) / 4) + int(275 * m / 9) + d + 1729777
MON = {m: i + 1 for i, m in enumerate('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split())}
t = html.unescape(re.sub(r'<[^>]+>', '', open(sys.argv[1], encoding='utf-8', errors='replace').read())); cat = []
for l in t.split('\n'):
    m = re.match(r'\s*(\d{5})\s+(\d{4}) (\w{3}) (\d\d)\s+(\d\d):(\d\d):(\d\d)\s+(\d+)\s+(-?\d+)\s+(\d+)\s+(\S+)\s+(\S+)\s+(-?[\d.]+)\s+(-?[\d.]+)\s+(-?[\d.]+)\s+([\d.]+)\s+([\d.-]+)\s+([\d.-]+)', l)
    if m:
        g = m.groups(); jd = jdn(int(g[1]), MON[g[2]], int(g[3])) - 0.5 + (int(g[4]) * 3600 + int(g[5]) * 60 + int(g[6]) - int(g[7])) / 86400.0
        cat.append({'jd_ut': jd, 'type': g[10], 'umbral': float(g[14]), 'partial_min': None if g[16] == '-' else float(g[16]), 'total_min': None if g[17] == '-' else float(g[17]), 'date': '%s %s %s' % (g[1], g[2], g[3]), 'delta_t': int(g[7])})
assert len(cat) > 200 and any(c['date'] == '1504 Mar 01' and abs(c['umbral'] - 1.0956) < 1e-9 for c in cat)
K = json.load(open(sys.argv[2])); rows = []
for r in K['regiomontanus']:
    if r['year'] < 1501 or not r['umbral']: continue
    jd = jdn(r['year'], r['month'], r['day']) + r['middle_ut_min'] / 1440.0; c = min(cat, key=lambda c: abs(c['jd_ut'] - jd)); assert abs(c['jd_ut'] - jd) < 0.02, (r['year'], c['date'])
    rows.append({'date': [r['year'], r['month'], r['day']], 'catalogue_date': c['date'], 'middle_mine_less_catalogue_min': (jd - c['jd_ut']) * 1440.0, 'size_mine': r['magnitude'], 'size_catalogue': c['umbral'], 'length_mine': r['modern_length'], 'length_catalogue': c['partial_min'], 'kind_same': bool((r['magnitude'] >= 1) == (c['type'][0] == 'T'))})
d = [x['middle_mine_less_catalogue_min'] for x in rows]; s = [x['size_mine'] - x['size_catalogue'] for x in rows]; l = [x['length_mine'] - x['length_catalogue'] for x in rows]
S = {'n': len(rows), 'middle_diff_from': min(d), 'middle_diff_to': max(d), 'middle_diff_mean': st.mean(d), 'size_diff_from': min(s), 'size_diff_to': max(s), 'length_diff_from': min(l), 'length_diff_to': max(l), 'length_diff_mean': st.mean(l), 'kind_same': sum(x['kind_same'] for x in rows), 'rows': rows}
json.dump(S, open(sys.argv[3], 'w'), indent=1)
for x in rows: print('  %d-%02d-%02d  catalogue %s  middle: mine %+.1f min; size %.3f against %.4f; length %.1f against %.1f' % (*x['date'], x['catalogue_date'], x['middle_mine_less_catalogue_min'], x['size_mine'], x['size_catalogue'], x['length_mine'], x['length_catalogue']))
print('%d eclipses from 1501 on: my middle is %.1f to %.1f minutes from the catalogue\'s (mean %+.1f); my size %+.3f to %+.3f from its; my length %+.1f to %+.1f minutes from its (mean %+.1f); the kind the same in %d' % (S['n'], S['middle_diff_from'], S['middle_diff_to'], S['middle_diff_mean'], S['size_diff_from'], S['size_diff_to'], S['length_diff_from'], S['length_diff_to'], S['length_diff_mean'], S['kind_same']))
