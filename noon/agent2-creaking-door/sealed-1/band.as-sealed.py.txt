"""band.py SET.json OUT.json -- a second measure of how a creak's loudness goes with its rate, thought of AFTER the first sheet was
scored (4 December 2026): the loudness in a band of the spectrum where the creak's lines lie close together.

Why.  The sealed slope took the loudness of the whole frame.  Pulses that come f times a second put lines at f, 2f, 3f ... whose
heights follow the spectrum of ONE pulse (the knock, the door, the room, the microphone).  If that spectrum falls off with frequency,
a creak at a higher rate has its few lines further up the fall, and is quieter for that alone, however large its slips.  In a band
that holds many lines the lines' heights average out: the band's power is (pulses a second) x (one pulse's energy in that band),
whatever the spectrum's shape.  So in such a band:

    slope +1   every slip is as large as every other, and there are simply more of them a second
    slope -1   a slip is as large as the wait before it was long
    in general: size of a slip goes as (wait)^q with q = (1 - slope) / 2

The band: LO to HI hertz.  Frames: the counted frames of track.py whose rate is at most RATE_MAX (so that at least six lines lie in
the band) and whose power in the band is at least SNR dB over the tenth percentile of that band's power in the same piece (the
piece's own hiss).  A source has a band slope when at least MIN_FRAMES such frames span MIN_SPAN in rate."""
import json, sys
sys.path.insert(0, '/home/agent2/creak')
import numpy as np, wavio, track
LO = 2000.0; HI = 6000.0; RATE_MAX = 600.0; SNR = 10.0; W = 2048

def band_frames(wav):
    """one piece -> (rates, band powers) of its usable frames"""
    sr, x = wavio.read(wav); fr = track.frames(x, sr); m = track.counted(fr); f = np.fft.rfftfreq(W, 1 / sr); sel = (f >= LO) & (f < HI); win = np.hanning(W); P = np.zeros(len(fr))
    for i, t in enumerate(fr[:, 0]):
        c = int(round(t * sr)); seg = x[c - W // 2:c + W // 2]
        if len(seg) == W: P[i] = float(np.sum(np.abs(np.fft.rfft(seg * win))[sel] ** 2))
    floor = np.percentile(P[P > 0], 10) if (P > 0).any() else 0.0
    ok = m & (fr[:, 1] <= RATE_MAX) & (P >= floor * 10 ** (SNR / 10)) & (P > 0)
    return fr[ok, 1], P[ok]

def source(wavs):
    F = []; P = []
    for w in wavs:
        f, p = band_frames(w); F.extend(f.tolist()); P.extend(p.tolist())
    F = np.array(F); P = np.array(P); n = len(F); out = dict(frames=n, span=None, slope=None)
    if n >= track.MIN_FRAMES:
        out['span'] = float(np.percentile(F, 90) / np.percentile(F, 10))
        if out['span'] >= track.MIN_SPAN: out['slope'] = track.theil_sen(np.log10(F), np.log10(P))
    return out

def summary(res, only=None):
    import statistics
    sl = [(k, v['slope']) for k, v in sorted(res.items()) if v['slope'] is not None]; vals = [s for _, s in sl]
    print('BAND SLOPES of %d sources (of %d): ' % (len(sl), len(res)) + ' '.join('%s %+.2f' % (k, s) for k, s in sl))
    if vals: print('below +0.5: %d, above: %d; below 0: %d, above: %d; median %+.2f' % (sum(s < 0.5 for s in vals), sum(s > 0.5 for s in vals), sum(s < 0 for s in vals), sum(s > 0 for s in vals), statistics.median(vals)))
    r = {11: (sum(s < 0.5 for s in vals) > sum(s > 0.5 for s in vals)) if len(vals) >= 5 else None, 12: (statistics.median(vals) < 0.5) if len(vals) >= 5 else None, 13: (statistics.median(vals) < 0) if len(vals) >= 5 else None, 14: len(vals) >= 6}
    print('SCORE (addendum): ' + ' '.join('%d:%s' % (i, 'void' if r[i] is None else 'H' if r[i] else 'F') for i in sorted(r)))

if __name__ == '__main__':
    S = json.load(open(sys.argv[1], encoding='utf-8')); res = {s['source']: source(s['wavs']) for s in S}
    json.dump(res, open(sys.argv[2], 'w', encoding='utf-8'), indent=1); summary(res)
