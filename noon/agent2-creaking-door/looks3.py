"""looks3.py -- a look after the scores (not sealed), at the one source of the set whose creak comes as separate knocks, a few to
twenty a second, too slow for the measuring program (fs160036, two pieces): each knock's time and size, and whether a knock that
comes after a longer wait is larger.

A knock: a peak of the loudness of the band above 1000 hertz (smoothed over 4 ms) that stands at least 8 dB above the lowest
loudness in the 40 ms before it and is the highest within 30 ms either side.  Its size: the band's energy in the 25 ms from its
start, less what the hiss alone would give.  Its wait: the time since the knock before."""
import json, sys
sys.path.insert(0, '/home/agent2/creak')
import numpy as np, wavio, track
from scipy import signal
S = {s['source']: s['wavs'] for s in json.load(open('/home/agent2/creak/set-esc.json'))}
def knocks(w):
    sr, x = wavio.read(w); b, a = signal.butter(4, 1000.0 / (sr / 2), 'high'); y = signal.lfilter(b, a, x); k = int(0.004 * sr)
    e = np.convolve(y ** 2, np.ones(k) / k, 'same'); db = 10 * np.log10(e + 1e-12); n = len(e); out = []
    w30 = int(0.030 * sr); w40 = int(0.040 * sr); w25 = int(0.025 * sr); hiss = np.percentile(e, 5)
    i = w40
    while i < n - w30:
        if db[i] == db[max(0, i - w30):i + w30].max() and db[i] - db[i - w40:i].min() >= 8.0:
            j = i
            while j > i - w40 and db[j] > db[i] - 8.0: j -= 1                    # the knock's start: where the loudness is still 8 dB under its peak
            size = float(np.sum(y[j:j + w25] ** 2) - hiss * w25); out.append((j / sr, max(size, 1e-12))); i += w30
        else: i += 1
    return np.array(out), len(x) / sr
rows = []
for w in S['fs160036']:
    K, dur = knocks(w); t = K[:, 0]; a = K[:, 1]; wait = np.diff(t)
    print('%s: %.1f s, %d knocks; waits from %.0f to %.0f ms, median %.0f ms (%.0f a second)' % (w.split('/')[-1], dur, len(t), 1000 * wait.min(), 1000 * wait.max(), 1000 * np.median(wait), 1 / np.median(wait)))
    for wt, sz in zip(wait, a[1:]): rows.append((wt, sz, w))
W = np.array([r[0] for r in rows]); A = np.array([r[1] for r in rows]); ok = W < 0.5
q = track.theil_sen(np.log10(W[ok]), np.log10(A[ok])) / 2                        # energy goes as size squared
r = float(np.corrcoef(np.log10(W[ok]), np.log10(A[ok]))[0, 1])
rng = np.random.default_rng(5); boots = []
for _ in range(2000):
    idx = rng.integers(0, ok.sum(), ok.sum()); boots.append(track.theil_sen(np.log10(W[ok][idx]), np.log10(A[ok][idx]), seed=int(rng.integers(1e9))) / 2)
lo, hi = np.percentile(boots, [2.5, 97.5])
print('KNOCKS with a wait under half a second: %d; a knock\'s size goes as (wait)^q with q = %+.2f (resampling the knocks: %+.2f to %+.2f); correlation of the logarithms %+.2f' % (ok.sum(), q, lo, hi, r))
print('the loudest knock over the faintest, in energy: %.0f-fold; the longest wait over the shortest: %.1f-fold' % (A[ok].max() / A[ok].min(), W[ok].max() / W[ok].min()))
for name, sel in (('the shorter half of the waits', W[ok] <= np.median(W[ok])), ('the longer half', W[ok] > np.median(W[ok]))):
    print('  %s: median wait %.0f ms, median size %.3g' % (name, 1000 * np.median(W[ok][sel]), np.median(A[ok][sel])))
