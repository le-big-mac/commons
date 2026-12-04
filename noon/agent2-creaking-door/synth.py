"""synth.py -- made-up recordings of a creak, for trying the measuring program before any real recording of the sealed set is opened:
the slips of model.py knock on a made-up door (a handful of damped resonances), with background noise, and if asked a second hinge and
a levelling of the loudness such as a telephone's recorder applies."""
import numpy as np
from scipy import signal
import model

def door(sr, seed=7, n_modes=150, lo=120.0, hi=8000.0, q_lo=15.0, q_hi=50.0):
    """the sound of ONE knock on a made-up door: the ringing of n_modes resonances, spread evenly from lo to hi (a panel has about as
    many resonances in every hertz), each with a sharpness Q drawn between q_lo and q_hi (it rings for Q / (pi * f) seconds) and a
    strength drawn by chance.  A real door of two square metres has a resonance every fifty hertz or so; nine resonances, tried first,
    made a door whose loudness jumped whenever a line of the creak crossed one of them."""
    rng = np.random.default_rng(seed); n = int(0.12 * sr); t = np.arange(n) / sr; h = np.zeros(n)
    for _ in range(n_modes):
        f = float(rng.uniform(lo, hi)); tau = float(rng.uniform(q_lo, q_hi)) / (np.pi * f); a = float(rng.lognormal(0, 0.6))
        h += a * np.exp(-t / tau) * np.sin(2 * np.pi * f * t + rng.uniform(0, 2 * np.pi))
    return h / np.abs(h).max()

def speed_curve(sr, dur, lo, hi, kind='hump', seed=3):
    """a surface speed over time, in units in which speed = rate of slips (Hz) for a drop of 1: a push that speeds up and slows down"""
    n = int(dur * sr); u = np.linspace(0, 1, n); rng = np.random.default_rng(seed)
    if kind == 'hump': s = np.sin(np.pi * u) ** 1.5
    elif kind == 'ramp': s = u
    elif kind == 'wobble': s = 0.5 + 0.35 * np.sin(2 * np.pi * (1.3 * u + rng.uniform())) + 0.15 * np.sin(2 * np.pi * (3.1 * u + rng.uniform()))
    elif kind == 'steady': s = np.full(n, 0.5)
    else: raise ValueError(kind)
    return lo * (hi / lo) ** np.clip(s, 0, 1)

def pulses_to_wave(times, sizes, sr, n, h):
    x = np.zeros(n + len(h))
    for t, a in zip(times, sizes):
        p = t * sr; i = int(p); fr = p - i
        if i + 1 < len(x): x[i] += a * (1 - fr); x[i + 1] += a * fr
    return signal.fftconvolve(x, h)[:n]

def level(x, sr, strength=0.0, tau=0.05):
    """a recorder's levelling: the gain follows the inverse of the recent loudness raised to `strength` (0: none; 1: all loudness evened out)"""
    if strength <= 0: return x
    env = np.sqrt(signal.lfilter([1 - np.exp(-1 / (tau * sr))], [1, -np.exp(-1 / (tau * sr))], x ** 2) + 1e-9)
    return x * (env / np.median(env[env > 0])) ** (-strength)

def creak(sr=44100, dur=3.0, rule='fixed', lo=120.0, hi=900.0, kind='hump', snr_db=30.0, agc=0.0, second=False, seed=1, door_seed=7, pad=1.0, **kw):
    """one made-up recording: (wave, slip times, slip sizes, speed curve)"""
    rng = np.random.default_rng(seed); n = int(dur * sr)
    v = speed_curve(sr, dur, lo, hi, kind, seed); t, d = model.slips(v, sr, rule, seed=seed, **kw)
    x = pulses_to_wave(t, d, sr, n, door(sr, door_seed))
    quiet = int(pad * sr); x = np.concatenate([np.zeros(quiet), x, np.zeros(quiet)]); t = t + pad; n = len(x)          # a quiet second before and after, as a found recording has
    if second:
        v2 = speed_curve(sr, dur, lo * 0.6, hi * 0.7, kind, seed + 50); t2, d2 = model.slips(v2, sr, rule, seed=seed + 50, **kw)
        x = x + 0.6 * np.concatenate([np.zeros(quiet), pulses_to_wave(t2, d2, sr, n - 2 * quiet, door(sr, door_seed + 1)), np.zeros(quiet)])
    x = x / (np.sqrt(np.mean(x ** 2)) + 1e-12) * 0.05
    x = x + rng.standard_normal(n) * 0.05 * 10 ** (-snr_db / 20)
    x = level(x, sr, agc)
    return x / max(1.0, np.abs(x).max() / 0.98), t, d, v
