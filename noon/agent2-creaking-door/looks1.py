"""looks1.py -- looks after the score (not sealed): the sheet's figures with the thresholds moved, without the largest source, and the
slope within single stretches.  The frames are computed once for each piece with both frame lengths (looks1-cache/), so that the
threshold of clearness can be moved afterwards; with the sealed thresholds the figures are those of score-1.out (asserted)."""
import json, os, sys, statistics
sys.path.insert(0, '/home/agent2/creak')
import numpy as np, wavio, track, shape
from scipy import signal
S = json.load(open('/home/agent2/creak/set-esc.json')); CACHE = '/home/agent2/creak/looks1-cache/'; os.makedirs(CACHE, exist_ok=True)

def raw(w):
    """every hop of one piece: time, short-frame rate and clearness, long-frame rate and clearness, power"""
    p = CACHE + os.path.basename(w) + '.npy'
    if os.path.exists(p): return np.load(p)
    sr, x = wavio.read(w); b, a = signal.butter(2, 100.0 / (sr / 2), 'high'); x = signal.lfilter(b, a, x); hop = int(track.HOP * sr); pw = int(0.030 * sr); out = []
    for c in range(2048, len(x) - 2048, hop):
        f1, c1, _ = track.comb_fit(x[c - 512:c + 512], sr, track.SPLIT, track.RATE_HI); f2, c2, _ = track.comb_fit(x[c - 2048:c + 2048], sr, track.RATE_LO, track.SPLIT)
        out.append((c / sr, f1, c1, f2, c2, float(np.mean(x[c - pw // 2:c + pw // 2] ** 2))))
    out = np.array(out); np.save(p, out); return out

def frames_for(w, clear):
    r = raw(w); use2 = (r[:, 2] < clear) & (r[:, 4] > r[:, 2]); f = np.where(use2, r[:, 3], r[:, 1]); cl = np.where(use2, r[:, 4], r[:, 2])
    return np.column_stack([r[:, 0], f, cl, r[:, 5]])

def figures(clear=0.5, below=30.0, tilt=0.10, min_stretch=0.20, drop=()):
    track.CLEAR, track.BELOW, shape.TILT, shape.MIN_STRETCH = clear, below, tilt, min_stretch
    rates = []; spans = []; slopes = []; tonal = 0; H = C = lo = hi = 0; srcH = srcC = 0; within = []; n_st = 0
    for s in S:
        if s['source'] in drop: continue
        F = []; P = []; h = c = 0
        for w in s['wavs']:
            fr = frames_for(w, clear); m = track.counted(fr); F.extend(fr[m, 1].tolist()); P.extend(fr[m, 3].tolist())
            for st in shape.stretches(fr, m):
                d = shape.describe(fr, st); n_st += 1; h += d['kind'] == 'hump'; c += d['kind'] == 'cup'; lo += d['ends'] < 0; hi += d['ends'] > 0
                r = fr[st, 1]; p = fr[st, 3]
                if len(st) >= 30 and np.percentile(r, 90) / np.percentile(r, 10) >= track.MIN_SPAN: within.append((s['source'], track.theil_sen(np.log10(r), np.log10(p))))
        F = np.array(F); P = np.array(P); n = len(F); tonal += n * track.HOP >= 0.3; H += h; C += c; srcH += h > c; srcC += c > h
        if n >= 20: rates.append(float(np.median(F)))
        if n >= 30:
            sp = float(np.percentile(F, 90) / np.percentile(F, 10)); spans.append(sp)
            if sp >= track.MIN_SPAN: slopes.append(track.theil_sen(np.log10(F), np.log10(P)))
    med = lambda v: statistics.median(v) if v else float('nan')
    return dict(tonal=tonal, rate=med(rates), span=med(spans), n_slopes=len(slopes), pos=sum(x > 0 for x in slopes), neg=sum(x < 0 for x in slopes), slope=med(slopes), stretches=n_st, H=H, C=C, lo=lo, hi=hi, srcH=srcH, srcC=srcC, within=within)

def show(name, f):
    w = [x for _, x in f['within']]
    print('%-34s clear sources %2d  rate %4.0f  span %4.2f | slopes %2d: +%d -%d median %+5.2f | stretches %2d: humps %2d cups %2d; ends below %2d above %2d; sources %d to %d | within stretches %2d: +%d -%d median %+5.2f' % (
        name, f['tonal'], f['rate'], f['span'], f['n_slopes'], f['pos'], f['neg'], f['slope'], f['stretches'], f['H'], f['C'], f['lo'], f['hi'], f['srcH'], f['srcC'], len(w), sum(x > 0 for x in w), sum(x < 0 for x in w), statistics.median(w) if w else float('nan')))

base = figures(); show('as sealed', base)
assert (base['tonal'], base['H'], base['C'], base['lo'], base['hi'], base['pos'], base['neg'], base['srcH'], base['srcC']) == (13, 15, 7, 20, 21, 4, 8, 6, 3), 'the cache does not give the sealed figures'
show('without the largest source', figures(drop=('fs51805',)))
for c in (0.4, 0.6): show('clearness %.1f (sealed 0.5)' % c, figures(clear=c))
for b in (20.0, 40.0): show('faint limit %d dB (sealed 30)' % b, figures(below=b))
for t in (0.05, 0.20): show('tilt %.2f (sealed 0.10)' % t, figures(tilt=t))
for ms in (0.15, 0.30, 0.40): show('shortest stretch %.2f s (sealed 0.20)' % ms, figures(min_stretch=ms))
print('WITHIN SINGLE STRETCHES (as sealed; at least 0.3 s and a span of 1.3), by source: ' + '; '.join('%s %s' % (s, ' '.join('%+.1f' % x for ss, x in base['within'] if ss == s)) for s in sorted({ss for ss, _ in base['within']})))
by = {}
for s, x in base['within']: by.setdefault(s, []).append(x)
ms = [statistics.median(v) for v in by.values()]
print('SOURCES with such a stretch: %d; their median within-stretch slopes: positive %d, negative %d; the median of those medians %+.2f' % (len(ms), sum(x > 0 for x in ms), sum(x < 0 for x in ms), statistics.median(ms)))
