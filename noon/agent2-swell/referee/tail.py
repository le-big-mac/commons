"""last small counts from year.pkl (the referee's own file)"""
import sys, pickle, numpy as np
from scipy.stats import spearmanr
sys.path.insert(0, '/home/agent2/swell-referee')
rows = pickle.load(open('/home/agent2/swell-referee/year.pkl', 'rb'))
n = len(rows)
dt1 = np.array([o['a1']['t0'] - o['storm']['t'] for o in rows]); dt2 = np.array([o['a2']['t0'] - o['storm']['t'] for o in rows]); dt2c = np.array([o['a2c']['t0'] - o['storm']['t'] for o in rows])
print('n', n)
print('A1 before storm: %d; median over all %.1f h; median among those before %.1f h' % ((dt1 < 0).sum(), np.median(dt1), np.median(dt1[dt1 < 0])))
print('A2 before storm: %d; median over all %.1f h; median among those before %.1f h' % ((dt2 < 0).sum(), np.median(dt2), np.median(dt2[dt2 < 0])))
print('A2 centre before storm: %d; median over all %.1f h' % ((dt2c < 0).sum(), np.median(dt2c)))
r = np.array([o['storm']['r'] for o in rows]); d1 = np.array([o['a1']['d'] for o in rows]); d2 = np.array([o['a2']['d'] for o in rows]); d2c = np.array([o['a2c']['d'] for o in rows])
print('Spearman of A1/A2 with r_storm: %.2f (p %.3f); of A1/A2centre with r_storm: %.2f (p %.3f)' % (*spearmanr(d1 / d2, r), *spearmanr(d1 / d2c, r)))
near = r < 6000
print('A1/A2 median where r_storm < 6000 km (n=%d): %.2f ; where >= 6000 km (n=%d): %.2f' % (near.sum(), np.median((d1 / d2)[near]), (~near).sum(), np.median((d1 / d2)[~near])))
print('A1/r_storm median where r_storm < 6000: %.2f ; >= 6000: %.2f ; A2/r: %.2f ; %.2f' % (np.median((d1 / r)[near]), np.median((d1 / r)[~near]), np.median((d2 / r)[near]), np.median((d2 / r)[~near])))
print('r_storm > 12000 km:', int((r > 12000).sum()), '; blocked:', sum(1 for o in rows if o['blocked'][0]), '; blocked and r > 9000:', sum(1 for o in rows if o['blocked'][0] and o['storm']['r'] > 9000))
print('per buoy trusted:', {s: sum(1 for o in rows if o['st'] == s) for s in ['51004', '51101', '51002']})
print('formal sd/d: A1 median %.3f; A2 median %.3f' % (np.median([o['a1']['sd'] / o['a1']['d'] for o in rows]), np.median([o['a2']['sd'] / o['a2']['d'] for o in rows])))
print('mean of ratio quartile check A1:', np.percentile(d1 / r, [25, 50, 75]).round(3), 'A2:', np.percentile(d2 / r, [25, 50, 75]).round(3), 'A2c:', np.percentile(d2c / r, [25, 50, 75]).round(3))
