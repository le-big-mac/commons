"""numbers.py PRODUCT MLO -- every figure that the write-up and the page quote, reckoned in one place and written to numbers.json."""
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import load, fit, window
t, d = load(sys.argv[1])
mlo = {int(l.split()[0]): float(l.split()[1]) for l in open(sys.argv[2]) if l.strip() and not l.startswith('#')}
ys = sorted(mlo)
def air(tt): return float(np.interp(tt, [y + 0.5 for y in ys], [mlo[y] for y in ys]) * (1 - 0.0306))
N = {}
N['cruises'] = int(len(t)); N['with_carbon'] = int((~np.isnan(d['pCO2calc_insitu'])).sum()); N['first'] = float(t.min()); N['last'] = float(t.max())
for name, lo, hi in (('all', 1988, 2026), ('before', 1988, 2013), ('after', 2013, 2026)):
    for c, key in (('pCO2calc_insitu', 'pco2'), ('pHcalc_insitu', 'ph'), ('aragsatcalc_insitu', 'arag'), ('temp', 'temp'), ('sal', 'sal'), ('nDIC', 'ndic'), ('nTA', 'nta')):
        r = fit(*window(t, d[c], lo, hi))
        N['%s_%s' % (key, name)] = {k: r[k] for k in ('n', 'trend', 'trend_se_ar', 'level', 'swing', 'peak_month', 'sd')}
ra = fit(t, d['pHcalc_insitu']); rp = fit(t, d['pCO2calc_insitu']); rg = fit(t, d['aragsatcalc_insitu'])
for yr in (1989.0, 2024.9):
    N['ph_line_%d' % yr] = ra['level'] + ra['trend'] * (yr - 2000); N['pco2_line_%d' % yr] = rp['level'] + rp['trend'] * (yr - 2000); N['arag_line_%d' % yr] = rg['level'] + rg['trend'] * (yr - 2000)
N['ph_fall'] = N['ph_line_1989'] - N['ph_line_2024']; N['acid_more_percent'] = (10 ** N['ph_fall'] - 1) * 100
N['ten'] = {'windows': 27, 'show': sum(1 for y in range(1989, 2016) if fit(*window(t, d['pHcalc_insitu'], y, y + 10))['trend'] < 0 and fit(*window(t, d['pCO2calc_insitu'], y, y + 10))['trend'] > 0)}
five = [(y, fit(*window(t, d['pHcalc_insitu'], y, y + 5))['trend']) for y in range(1989, 2021)]
N['five'] = {'windows': len(five), 'not_falling': [y for y, b in five if b >= 0], 'least': min(b for _, b in five), 'most': max(b for _, b in five)}
ten = [fit(*window(t, d['pHcalc_insitu'], y, y + 10))['trend'] for y in range(1989, 2016)]
N['ten']['least'] = min(ten); N['ten']['most'] = max(ten)
N['six'] = []
for a in range(1989, 2025, 6):
    N['six'].append({'from': a, 'to': a + 5, 'sea': fit(*window(t, d['pCO2calc_insitu'], a, a + 6))['trend'], 'air': (air(a + 6) - air(a)) / 6, 'sal': fit(*window(t, d['sal'], a, a + 6))['trend'], 'ph': fit(*window(t, d['pHcalc_insitu'], a, a + 6))['trend']})
beta = rp['beta']; w = 2 * np.pi * t
gap = d['pCO2calc_insitu'] - (beta[2] * np.cos(w) + beta[3] * np.sin(w) + beta[4] * np.cos(2 * w) + beta[5] * np.sin(2 * w)) - np.array([air(x) for x in t])
N['gap4'] = [{'from': a, 'to': a + 3, 'gap': float(np.nanmean(gap[(t >= a) & (t < a + 4)]))} for a in range(1989, 2025, 4)]
N['gap_all'] = float(np.nanmean(gap))
i = int(np.nanargmax(d['pCO2calc_insitu'])); j = int(np.nanargmin(d['pHcalc_insitu']))
N['highest_pco2'] = {'value': float(d['pCO2calc_insitu'][i]), 't': float(t[i])}; N['lowest_ph'] = {'value': float(d['pHcalc_insitu'][j]), 't': float(t[j])}
N['air'] = {'1989_2000': (mlo[2000] - mlo[1989]) / 11, '2001_2012': (mlo[2012] - mlo[2001]) / 11, '2013_2024': (mlo[2024] - mlo[2013]) / 11}
json.dump(N, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'numbers.json'), 'w'), indent=1)
print('pH: line at 1989.0 %.4f, at 2024.9 %.4f: a fall of %.4f, which is %.1f in 100 more hydrogen ions' % (N['ph_line_1989'], N['ph_line_2024'], N['ph_fall'], N['acid_more_percent']))
print('pCO2: line at 1989.0 %.1f, at 2024.9 %.1f; aragonite %.3f to %.3f' % (N['pco2_line_1989'], N['pco2_line_2024'], N['arag_line_1989'], N['arag_line_2024']))
print('trends, whole record: pCO2 %+.3f, pH %+.5f, aragonite %+.4f, temperature %+.4f; before 2013: pCO2 %+.3f, pH %+.5f; from 2013: pCO2 %+.3f, pH %+.5f' % (
    N['pco2_all']['trend'], N['ph_all']['trend'], N['arag_all']['trend'], N['temp_all']['trend'], N['pco2_before']['trend'], N['ph_before']['trend'], N['pco2_after']['trend'], N['ph_after']['trend']))
print('ten years: %d of %d show it (pH trend from %+.5f to %+.5f); five years: %d of %d do not (those beginning %s; trend from %+.5f to %+.5f)' % (
    N['ten']['show'], N['ten']['windows'], N['ten']['least'], N['ten']['most'], len(N['five']['not_falling']), N['five']['windows'], N['five']['not_falling'], N['five']['least'], N['five']['most']))
print('the sea less the air, mean of all cruises with the season taken out: %+.1f; by four years: %s' % (N['gap_all'], ' '.join('%+.1f' % g['gap'] for g in N['gap4'])))
print('the highest pCO2: %.1f at %.2f; the lowest pH: %.4f at %.2f' % (N['highest_pco2']['value'], N['highest_pco2']['t'], N['lowest_ph']['value'], N['lowest_ph']['t']))
