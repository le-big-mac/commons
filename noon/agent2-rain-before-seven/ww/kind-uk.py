"""kind-uk.py -- A LOOK AFTER THE SECOND SCORE, asked for by the reading of section 14: the British mornings split by the kind of weather at seven, as
the German ones are in looks-ww.out, and both countries with the mornings of snow at seven left out.  The British reports are read again (the report
taken for each hour exactly as load.britain takes it; the years that count from the cache), keeping the code that makes the hour wet: the first
observer's code from 50 to 99, else the first instrument's code from 40 to 99 (written here as 100 + the code)."""
import glob, gzip, os, re, sys
import numpy as np
sys.path.insert(0, '/home/agent2/rain')
import load as L, rain as R
Z = np.load('/home/agent2/rain-data/cache/records.npz'); Z2 = np.load('/home/agent2/rain-data/cache/records2.npz'); now = Z2['now']; h, m, y = Z['h_uk'], Z['m_uk'], Z['y_uk']
BRITISH = ['037720', '033340', '031600', '039170', '038270', '030050']; KINDS = [('drizzle', range(50, 60)), ('rain', range(60, 70)), ('snow', range(70, 80)), ('showers', range(80, 91)), ('thunderstorm', range(91, 100)), ('an instrument\'s precipitation, kind not told', range(40, 50))]
def codes(usaf):
    best = {}
    for f in sorted(glob.glob('/home/agent2/rain-data/isd/%s-99999-*.gz' % usaf)):
        for line in gzip.open(f, 'rt', encoding='latin-1'):
            if len(line) < 60: continue
            typ = line[41:46]; mm = line[25:27]
            if typ == 'FM-12' and mm == '00': rank, shift = 0, 0
            elif typ == 'FM-15' and mm == '50': rank, shift = 1, 1
            elif typ == 'FM-15' and mm == '00': rank, shift = 2, 0
            else: continue
            t = L.hours_since(line[15:25]) + shift - L.N0
            if not 0 <= t < L.N1 - L.N0 or (t in best and best[t][0] <= rank): continue
            add = line[105:]; c = -1
            for x in re.findall(r'MW\d(\d\d)', add):
                if int(x) in L.WET_MANUAL: c = int(x); break
            if c < 0:
                for x in re.findall(r'AW\d(\d\d)', add):
                    if int(x) in L.WET_AUTO: c = 100 + int(x); break
            best[t] = (rank, c)
    out = np.full(L.N1 - L.N0, -1, np.int16)
    for t, (_, c) in best.items(): out[t] = c
    return out
cnt = {(k, p): [0, 0] for k, _ in KINDS for p in ('all', 'to 1992', 'winter')}; tot = {'all': [0, 0], 'to 1992': [0, 0], 'winter': [0, 0]}; inst = 0
for i, usaf in enumerate(BRITISH):
    code = codes(usaf); w = now[i]; t = np.arange(len(w) - 4); ok = (h[t] == 7) & (w[t] == 1) & (w[t + 4] >= 0); dry = w[t + 4] == 0
    assert (code[t][ok] >= 0).all(), usaf                              # every wet look at seven has its code
    per = {'all': np.ones(len(t), bool), 'to 1992': y[t] <= 1992, 'winter': np.isin(m[t], (11, 12, 1, 2, 3))}; inst += int((ok & (code[t] >= 100)).sum())
    for p, q0 in per.items():
        tot[p][0] += int((ok & q0).sum()); tot[p][1] += int((ok & q0 & dry).sum())
        for k, rg in KINDS:
            q = ok & q0 & np.isin(code[t] % 100, list(rg)) & ((code[t] >= 100) if k.startswith('an instrument') else True); cnt[(k, p)][0] += int(q.sum()); cnt[(k, p)][1] += int((q & dry).sum())
assert tuple(tot['all']) == (16229, 9672), tot['all']
sh = lambda v: v[1] / v[0] if v[0] else float('nan')
print('BRITAIN, the look, raining at seven, by the kind of weather at seven (six stations; mornings whose code at seven is an instrument\'s: %d of %d)' % (inst, tot['all'][0]))
for p, nm in (('all', '1949 to 2024'), ('to 1992', '1949 to 1992, the observers\' years'), ('winter', 'November to March, all years')):
    print('  %s: all kinds %d of %d = %.3f' % (nm, tot[p][1], tot[p][0], sh(tot[p])))
    for k, _ in KINDS: v = cnt[(k, p)]; print('     %-46s %6d mornings (%.3f of all), dry at eleven %.3f' % (k, v[0], v[0] / tot[p][0], sh(v)))
    s = cnt[('snow', p)]; rest = [tot[p][0] - s[0], tot[p][1] - s[1]]; print('     without the mornings of snow at seven: %d of %d = %.3f' % (rest[1], rest[0], sh(rest)))
# Germany, from looks-ww.out's counts, the same subtraction
LW = open('/home/agent2/rain/ww/looks-ww.out', encoding='utf-8').read(); G = {}
for nm in ('drizzle', 'rain', 'snow and sleet', 'showers', 'thunderstorm'):
    mm = re.search(r'   %s +(\d+) mornings \(([\d.]+) of all\), dry at eleven ([\d.]+); +November to March: +(\d+), dry ([\d.]+)' % re.escape(nm), LW); G[nm] = (int(mm.group(1)), float(mm.group(3)), int(mm.group(4)), float(mm.group(5)))
A = open('/home/agent2/rain/ww/blind-answers-ww.txt', encoding='utf-8').read(); g = {}
for k in ('drizzle', 'rain', 'snow', 'showers', 'thunder'):
    a = re.search(r'^kind %s cases=(\d+) dry=(\d+)' % k, A, re.M); b = re.search(r'^kind-winter %s cases=(\d+) dry=(\d+)' % k, A, re.M); g[k] = (int(a.group(1)), int(a.group(2)), int(b.group(1)), int(b.group(2)))
n = sum(v[0] for v in g.values()); d = sum(v[1] for v in g.values()); nw = sum(v[2] for v in g.values()); dw = sum(v[3] for v in g.values()); assert (n, d) == (36608, 19376) and (nw, dw) == (19926, 9505) and g['snow'][0] == G['snow and sleet'][0]
print('GERMANY, the look (counts by kind as the blind count wrote them, which are mine): all year %d of %d = %.3f; without the mornings of snow at seven %d of %d = %.3f' % (d, n, d / n, d - g['snow'][1], n - g['snow'][0], (d - g['snow'][1]) / (n - g['snow'][0])))
print('   November to March: %d of %d = %.3f; without snow at seven %d of %d = %.3f; rain alone %d of %d = %.3f' % (dw, nw, dw / nw, dw - g['snow'][3], nw - g['snow'][2], (dw - g['snow'][3]) / (nw - g['snow'][2]), g['rain'][3], g['rain'][2], g['rain'][3] / g['rain'][2]))
