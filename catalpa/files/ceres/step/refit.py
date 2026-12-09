#!/usr/bin/env python3
# AFTERWARDS (9 December; under no lock). A phone reader asked how a step squares with the bend. The same fit as on the page, with the six
# high declinations lowered by the step (the difference of the two heaps' means), and the bend that such a step alone makes.
import os, sys, math
sys.path.insert(0, os.path.expanduser('~/ceres/src')); sys.argv = sys.argv[:1]
import numpy as np, astro as A, obs, fit as Fm
B = os.path.expanduser('~/ceres/'); TD = B + 'lit/jpl-ceres/'
def body(fn): t = open(TD + fn, encoding='utf-8', errors='replace').read(); return [[x.strip() for x in l.split(',')] for l in t[t.index('$$SOE') + 5:t.index('$$EOE')].strip().split('\n')]
O = obs.load()
for o in O: o['use_ra'] = (o['mark'] != '::'); o['use_dec'] = (not o['est'])
PAL = body('palermo.txt'); G = {w[0]: (float(w[3]), float(w[4])) for w in body('geocentre.txt')}; at, dt = G['1801-Dec-07 18:00']; T7 = A.jd(1801, 12, 7, 18.0)
tde = np.array([float(w[7]) for w in PAL]); ed = np.array([(o['dec'] - t) * 3600 for o, t in zip(O, tde)]); UD = np.array([o['use_dec'] for o in O]); tt = np.array([o['t'] for o in O]); XX = (tt - tt[0]) / (tt[-1] - tt[0]) - 0.5
high = (ed >= 4.0) & UD; step = ed[high].mean() - ed[UD & ~high].mean(); print(f'the six high nights: {", ".join(o["date"][5:] for o, h in zip(O, high) if h)}; the heaps\' means {ed[high].mean():+.2f} and {ed[UD & ~high].mean():+.2f}: a step of {step:.2f} sec')
def bend(y): return np.polyfit(XX[UD], y[UD], 2)[0] / 4.0
def refit(shift):
    M = [dict(o) for o in O]
    for m, s in zip(M, shift): m['dec'] -= s / 3600.0
    F = Fm.fit(M); a, d = Fm.astrometric(F['x'], F['t0'], T7); return A.sep(at, dt, a, d), F['chi2']
print(f'the bend of the declinations\' errors (ends above the middle): {bend(ed):+.2f} sec; the bend that a step of {step:.2f} on those six nights makes by itself: {bend(np.where(high, step, 0.0)):+.2f}; what is left when the step is taken off: {bend(ed - np.where(high, step, 0.0)):+.2f}')
d0, c0 = refit(np.zeros(len(O))); d1, c1 = refit(np.where(high, step, 0.0)); print(f'the fit as printed: {d0:.3f} deg from the planet (sum of squares {c0:.1f}); with the six high declinations lowered by the step: {d1:.3f} deg (sum of squares {c1:.1f})')
