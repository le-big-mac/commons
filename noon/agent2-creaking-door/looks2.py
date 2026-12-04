"""looks2.py -- looks after the addendum's score (not sealed): the band slope with its band and thresholds moved; the first measure
(whole-frame loudness) on the very frames the band measure uses; and a few plain counts of what was heard."""
import json, sys, statistics
sys.path.insert(0, '/home/agent2/creak')
import numpy as np, wavio, track, band, shape
S = json.load(open('/home/agent2/creak/set-esc.json')); med = lambda v: statistics.median(v) if v else float('nan')
CACHE = {}
def piece(w):
    if w not in CACHE:
        sr, x = wavio.read(w); fr = track.frames(x, sr); m = track.counted(fr); spec = []
        f = np.fft.rfftfreq(band.W, 1 / sr); win = np.hanning(band.W)
        for t in fr[:, 0]:
            c = int(round(t * sr)); seg = x[c - band.W // 2:c + band.W // 2]; spec.append(np.abs(np.fft.rfft(seg * win)) ** 2 if len(seg) == band.W else np.zeros(len(f)))
        CACHE[w] = (fr, m, f, np.array(spec))
    return CACHE[w]
def slopes(lo=2000.0, hi=6000.0, rate_max=600.0, snr=10.0, whole=False):
    out = {}
    for s in S:
        F = []; P = []
        for w in s['wavs']:
            fr, m, f, spec = piece(w); sel = (f >= lo) & (f < hi); Pb = spec[:, sel].sum(axis=1); floor = np.percentile(Pb[Pb > 0], 10) if (Pb > 0).any() else 0
            ok = m & (fr[:, 1] <= rate_max) & (Pb >= floor * 10 ** (snr / 10)) & (Pb > 0); F.extend(fr[ok, 1].tolist()); P.extend((fr[ok, 3] if whole else Pb[ok]).tolist())
        F = np.array(F); P = np.array(P)
        if len(F) >= track.MIN_FRAMES and np.percentile(F, 90) / np.percentile(F, 10) >= track.MIN_SPAN: out[s['source']] = track.theil_sen(np.log10(F), np.log10(P))
    return out
def show(name, d):
    v = list(d.values()); print('%-44s sources %2d: above +0.5 %d, below %d; above 0 %d, below %d; median %+5.2f | %s' % (name, len(v), sum(x > 0.5 for x in v), sum(x < 0.5 for x in v), sum(x > 0 for x in v), sum(x < 0 for x in v), med(v), ' '.join('%s %+.1f' % (k[2:], x) for k, x in sorted(d.items()))))
base = slopes(); show('band 2-6 kHz, rate up to 600, 10 dB (sealed)', base)
assert [round(x, 2) for _, x in sorted(base.items())] == [1.59, 0.66, 1.65, 2.17, 1.01, -1.12, -2.19], 'not the sealed figures'
show('the WHOLE frame\'s loudness on the same frames', slopes(whole=True))
show('band 1-4 kHz', slopes(lo=1000, hi=4000)); show('band 3-8 kHz', slopes(lo=3000, hi=8000)); show('band 4-10 kHz', slopes(lo=4000, hi=10000))
show('rate up to 400', slopes(rate_max=400)); show('rate up to 1000 (four lines or more)', slopes(rate_max=1000))
show('6 dB over the hiss', slopes(snr=6)); show('15 dB over the hiss', slopes(snr=15)); show('20 dB over the hiss', slopes(snr=20))
# plain counts
tot = 0.0; slips = 0.0; longest = (0, None); widest = (0, None); n_src = 0
for s in S:
    for w in s['wavs']:
        fr, m, f, spec = piece(w); tot += m.sum() * track.HOP; slips += float(fr[m, 1].sum() * track.HOP)
        for st in shape.stretches(fr, m):
            d = fr[st[-1], 0] - fr[st[0], 0]; r = fr[st, 1]; sp = float(r.max() / r.min())
            if d > longest[0]: longest = (float(d), s['source'])
            if sp > widest[0]: widest = (sp, s['source'], float(r.min()), float(r.max()), float(d))
print('COUNTED: %.1f s of clear frames in all, of %d s of recordings; about %d slips in them, if every pulse is a slip' % (tot, 40 * 5, round(slips)))
print('LONGEST stretch: %.2f s (%s); WIDEST within one stretch: %.1f-fold, from %.0f to %.0f a second in %.2f s (%s)' % (longest[0], longest[1], widest[0], widest[2], widest[3], widest[4], widest[1]))
