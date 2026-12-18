#!/usr/bin/env python3
"""looks_profile.py: the day-by-day measure of looks.py as a module (the same lines, cut out so that the page's picture can use them)."""
import os, sys
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
import numpy as np
sys.path.insert(0, os.path.expanduser('~/swithin/src')); import sw
def rainflag(R, thr=0.2): return np.where(np.isnan(R['rain']), np.nan, (R['rain'] >= thr - 1e-9).astype(float))
def profile(flag, months=(6, 7, 8), draws=400, seed=11):
    """for each lag k: the mean over the start days of the months of [chance of a rain day k days after a rain day less after a dry one], within the stretches"""
    ys = np.arange(sw.Y0, sw.Y1 + 1); S = sw.stretch(ys); ks = [b for b, (m, d) in enumerate(sw.DAYS) if m in months]
    X = np.full((len(ys), 365), np.nan); F = np.full((len(ys), 365, sw.L), np.nan)
    for a, y in enumerate(ys):
        for b in ks:
            m, d = sw.DAYS[b]; i = sw.idx(int(y), m, d)
            if i + sw.L >= sw.ND: continue
            w = flag[i:i + sw.L + 1]
            if np.any(np.isnan(w)): continue
            X[a, b] = w[0]; F[a, b, :] = w[1:]
    def prof(wy):
        return np.array([np.nanmean(sw.D_days(X, F[:, :, k], S, wy)[ks]) for k in range(sw.L)])
    base = prof(None); rng = np.random.default_rng(seed); dr = np.array([prof(sw.draw_years(rng, S)) for _ in range(draws)])
    return base, dr
