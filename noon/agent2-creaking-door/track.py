"""track.py -- the measuring program: from a recording, frame by frame (every 10 ms), the RATE at which the sound's pulses come (the
rate of slips, if the model is right: the creak's pitch), how CLEARLY it shows, and the loudness; and from those, for one recording,
the SLOPE: by how much the loudness changes when the rate changes (log power against log rate).

    slope +1   every slip is as large as every other, and there are simply more of them a second (a fixed drop, driven faster)
    slope  0   each slip is smaller by the square root of the rate
    slope -1   a slip is as large as the wait before it was long (the drop grows in proportion to the wait)
    in general: size of a slip goes as (wait)^q with q = (1 - slope) / 2

Pulses that come f times a second put lines into the spectrum at f, 2f, 3f ...  The rate is the f whose COMB fits the frame's
spectrum best: lines where the comb has teeth, nothing halfway between them.  (This is the idea of Camacho and Harris's SWIPE, 2008,
much simplified.  Two simpler ways were tried first on made-up creaks and on the development recordings and dropped: the lag at
which the wave repeats is fooled when one line, lifted by a resonance of the door, outweighs the rest; the shift at which the
spectrum lies on itself is fooled by the spectrum's own slope when there are no lines at all.)

The spectrum's square-rooted magnitude is put on a logarithmic axis (BINS steps to the octave), where a comb for one rate is the comb
for another, shifted.  score(f) = sum over teeth h = 1..TEETH of  w_h * [ the highest value within TOL of h*f
                                  - the mean value around (h - 1/2)*f and around (h + 1/2)*f ],   w_h = 1/sqrt(h)
clearness = (teeth - gaps) / (teeth + gaps) at the best f: 1 when the gaps are empty, 0 when gaps and teeth are alike (noise).
Two frame lengths: a short one (23 ms) for rates from SPLIT up, tried first; where it shows nothing clear, a long one (93 ms) for the
rates below.  A frame is COUNTED when it is clear enough (CLEAR) and not too faint beside the recording's own loud
frames (no more than BELOW dB under the 95th percentile of frame loudness)."""
import numpy as np
from scipy import signal, ndimage
HOP = 0.010; RATE_LO = 70.0; RATE_HI = 3000.0; SPLIT = 300.0; BAND = 9000.0; F_BOTTOM = 30.0; BINS = 96; TEETH = 12; TOL = 0.03
CLEAR = 0.5; BELOW = 30.0; MIN_FRAMES = 30; MIN_SPAN = 1.3
N_LOG = int(np.ceil(BINS * np.log2(BAND / F_BOTTOM))); F_LOG = F_BOTTOM * 2.0 ** (np.arange(N_LOG) / BINS)

def _comb():
    """the comb on the logarithmic axis, for a rate at bin 0: lists of (offset, weight) for the teeth and for the gaps"""
    teeth = [(int(round(BINS * np.log2(h))), 1 / np.sqrt(h)) for h in range(1, TEETH + 1)]; gaps = []
    for h in range(1, TEETH + 1):
        for c in (h - 0.5, h + 0.5):
            a = int(round(BINS * np.log2(c - 0.15))); b = int(round(BINS * np.log2(c + 0.15))); n = b - a + 1
            for o in range(a, b + 1): gaps.append((o, 0.5 / np.sqrt(h) / n))
    return teeth, gaps
TEETH_T, GAPS_T = _comb(); TOL_BINS = max(1, int(round(BINS * np.log2(1 + TOL))))

def comb_fit(seg, sr, lo, hi):
    """one frame -> (rate, clearness, score) for rates between lo and hi"""
    W = len(seg); nfft = 4 * W; X = np.sqrt(np.abs(np.fft.rfft(seg * np.hanning(W), nfft))); f = np.arange(len(X)) * sr / nfft
    M = np.interp(F_LOG, f, X); Mx = ndimage.maximum_filter1d(M, 2 * TOL_BINS + 1)
    k0 = int(np.ceil(BINS * np.log2(lo / F_BOTTOM))); k1 = int(np.floor(BINS * np.log2(hi / F_BOTTOM))); ks = np.arange(k0, k1 + 1)
    pad = lambda A, o: np.where(ks + o < N_LOG, A[np.clip(ks + o, 0, N_LOG - 1)], 0.0) * (ks + o >= 0)
    pos = sum(w * pad(Mx, o) for o, w in TEETH_T); neg = sum(w * pad(M, o) for o, w in GAPS_T)
    sc = pos - neg; j = int(np.argmax(sc)); cl = float(sc[j] / (pos[j] + neg[j] + 1e-12))
    if 0 < j < len(ks) - 1:
        y0, y1, y2 = sc[j - 1], sc[j], sc[j + 1]; den = y0 - 2 * y1 + y2; jf = j + (0.5 * (y0 - y2) / den if abs(den) > 1e-12 else 0.0)
    else: jf = float(j)
    return float(F_BOTTOM * 2.0 ** ((k0 + jf) / BINS)), cl, float(sc[j])

def frames(x, sr):
    """for every hop: (time, rate in Hz, clearness, power)"""
    assert sr == 44100, 'made for 44.1 kHz'
    b, a = signal.butter(2, 100.0 / (sr / 2), 'high'); x = signal.lfilter(b, a, x)
    hop = int(HOP * sr); half = 2048; out = []; pw = int(0.030 * sr)
    for c in range(half, len(x) - half, hop):
        f, cl, _ = comb_fit(x[c - 512:c + 512], sr, SPLIT, RATE_HI)
        if cl < CLEAR:
            f2, cl2, _ = comb_fit(x[c - 2048:c + 2048], sr, RATE_LO, SPLIT)
            if cl2 > cl: f, cl = f2, cl2
        out.append((c / sr, f, cl, float(np.mean(x[c - pw // 2:c + pw // 2] ** 2))))
    return np.array(out) if out else np.zeros((0, 4))

def counted(fr):
    """the frames that are counted: clear enough and loud enough"""
    if len(fr) == 0: return np.zeros(0, bool)
    p_db = 10 * np.log10(fr[:, 3] + 1e-15); top = np.percentile(p_db, 95)
    return (fr[:, 2] >= CLEAR) & (p_db >= top - BELOW) & (fr[:, 1] > 0)

def theil_sen(x, y, max_pairs=200000, seed=1):
    n = len(x); rng = np.random.default_rng(seed)
    if n * (n - 1) // 2 <= max_pairs: i, j = np.triu_indices(n, 1)
    else: i = rng.integers(0, n, max_pairs); j = rng.integers(0, n, max_pairs)
    dx = x[j] - x[i]; ok = np.abs(dx) > 1e-9
    return float(np.median((y[j] - y[i])[ok] / dx[ok])) if ok.any() else float('nan')

def measure(x, sr):
    """one recording -> a dict: frames counted, median rate, span of the rate (90th over 10th percentile), slope (None if it cannot be had)"""
    fr = frames(x, sr); m = counted(fr); f = fr[m, 1]; p = fr[m, 3]; n = int(m.sum())
    out = dict(frames=len(fr), counted=n, seconds=round(n * HOP, 2), rate=None, span=None, slope=None)
    if n >= 5: out['rate'] = float(np.median(f)); out['span'] = float(np.percentile(f, 90) / np.percentile(f, 10))
    if n >= MIN_FRAMES and out['span'] >= MIN_SPAN: out['slope'] = theil_sen(np.log10(f), np.log10(p))
    return out
