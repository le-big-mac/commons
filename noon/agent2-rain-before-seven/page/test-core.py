"""test-core.py -- core.js against a second working.
(1) The words: for every record, season, start hour and wait (4 x 3 x 24 x 12 settings) the two sentences, the note and the picture's figure, made
    here in Python from data.json's counts, against what core.js says.
(2) The counts themselves: a sample of settings counted again from the cache of the records by rain.py (the sealed measures), with the months."""
import json, subprocess, sys
import numpy as np
sys.path.insert(0, '/home/agent2/rain')
import rain as R
D = json.load(open('/home/agent2/rain/page/data.json'))
js = ("const c = require('/home/agent2/rain/page/core.js').init(JSON.parse(require('fs').readFileSync('/home/agent2/rain/page/data.json', 'utf8'))); const o = [];"
      "for (const r of c.RECS) for (let s = 0; s < 3; s++) for (let h = 1; h <= 24; h++) for (let w = 1; w <= 12; w++) { const sc = c.scene(r, s, h, w); const mm = sc.match(/<text class=\"val\"[^>]*>([^<]*): (\\d+)<\\/text>/); const m = mm ? [0, mm[2]] : null; const hn = mm ? [0, mm[1]] : null;"
      " o.push([r, s, h, w, c.words(r, s, h, w), c.note(r, s, h, w), m ? Number(m[1]) : null, (sc.match(/class=\"bar on\"/g) || []).length, (sc.match(/class=\"bar\"/g) || []).length, c.tip(r, s, h, w), hn ? hn[1] : null]); } console.log(JSON.stringify(o));")
C = json.loads(subprocess.run(['node', '-e', js], capture_output=True, text=True, check=True).stdout)
def clock(h): h = (h - 1) % 24 + 1; return 'midnight' if h == 24 else 'noon' if h == 12 else '%d a.m.' % h if h < 12 else '%d p.m.' % (h - 12)
def pct(n, d): return (200 * d + n) // (2 * n)
def stop(t): return t if t.endswith('.') else t + '.'
bad = 0; n_set = 0
for rec, s, h, w, words, note, val, on, off, tip, hname in C:
    n_set += 1; r = D['records'][rec]; n, d = r['n'][s][w - 1][h - 1], r['d'][s][w - 1][h - 1]; h2 = (h + w - 1) % 24 + 1; bn, bd = r['bn'][s][h2 - 1], r['bd'][s][h2 - 1]
    a = 'Rain at %s, fine at %s: %d times in 100%s.' % (clock(h), clock(h2), pct(n, d), ['', ' in summer', ' in winter'][s])
    b = '%s the weather at %s, %s is fine %d times in 100.' % (['Whatever', 'In summer, whatever', 'In winter, whatever'][s], clock(h), clock(h2), pct(bn, bd))
    when = ['', ', May to September', ', November to March'][s]; N = '{:,}'.format(n)
    c = {'de': 'Germany, 128 stations, 1995 to 2024%s. Rain: a tenth of a millimetre or more in the hour before %s (%s such hours). Fine: less than that in the hour after %s' % (when, clock(h), N, stop(clock(h2))),
         'uk': 'Britain, six stations, 1949 to 2024%s. Rain: raining, drizzling or snowing at the moment of the weather report at %s (%s such reports). Fine: not doing so at %s' % (when, clock(h), N, stop(clock(h2))),
         'ub': 'Britain, six stations, 1949 to 2024%s, by the reports that also tell of the hour just past. Rain: any at %s or in the hour before (%s such reports). Fine: none in the hour after %s' % (when, clock(h), N, stop(clock(h2))),
         'tr': 'Germany, 128 stations, 1995 to 2024%s, by each station\u2019s rain detector. Rain: anything, however little, in the hour before %s (%s such hours). Fine: nothing in the hour after %s' % (when, clock(h), N, stop(clock(h2)))}[rec]
    t = '%d in 100: rain at %s, fine at %s (%s times)' % (pct(n, d), clock(h), clock(h2), N)
    ok = words == [a, b] and note == c and val == pct(n, d) and on == 1 and off == 23 and tip == t and round(100 * d / n) in (pct(n, d), pct(n, d) - 1) and hname == clock(h)
    if not ok:
        bad += 1
        if bad < 4: print('DIFFERENT', rec, s, h, w, words, [a, b], note, c, val, on, off, tip, t)
print('%d settings compared (words, note, figure, the name of the chosen hour, bars, pointer words); %d different' % (n_set, bad))
# (2) the counts, again from the records
Z = np.load('/home/agent2/rain-data/cache/records.npz')
Z2 = np.load('/home/agent2/rain-data/cache/records2.npz')
REC = {'de': (Z['amt'], Z['h_de'], Z['m_de'], Z['y_de'], 'sums'), 'uk': (Z['uk'], Z['h_uk'], Z['m_uk'], Z['y_uk'], 'looks'), 'tr': (Z['ind'], Z['h_de'], Z['m_de'], Z['y_de'], 'sums'), 'ub': (np.where(Z2['syn'] == 1, Z2['hour'], -1).astype(np.int8), Z['h_uk'], Z['m_uk'], Z['y_uk'], 'sums')}
MONTHS = [None, (5, 6, 7, 8, 9), (11, 12, 1, 2, 3)]; rng = np.random.default_rng(7); sample = [('de', 0, 7, 4), ('uk', 0, 7, 4), ('tr', 0, 7, 4), ('ub', 0, 7, 4), ('ub', 1, 15, 2), ('ub', 2, 24, 12), ('de', 1, 7, 4), ('uk', 2, 7, 4), ('tr', 2, 24, 12), ('uk', 1, 24, 1), ('de', 2, 1, 12)]
for _ in range(28): sample.append((['de', 'uk', 'tr', 'ub'][int(rng.integers(0, 4))], int(rng.integers(0, 3)), int(rng.integers(1, 25)), int(rng.integers(1, 13))))
bad2 = 0
for rec, s, h, w in sample:
    A, hh, mm, yy, kind = REC[rec]; n = d = 0
    for x in A:
        x = x.copy(); x[yy < 1949] = -1; a, b = R.after(x, hh, kind, h, w, MONTHS[s], mm); n += a; d += b
    r = D['records'][rec]
    if (n, d) != (r['n'][s][w - 1][h - 1], r['d'][s][w - 1][h - 1]): bad2 += 1; print('COUNT DIFFERENT', rec, s, h, w, (n, d), (r['n'][s][w - 1][h - 1], r['d'][s][w - 1][h - 1]))
print('%d settings counted again from the records by the sealed measures; %d different' % (len(sample), bad2))
print('TEST OF THE CORE: %d different' % (bad + bad2))
