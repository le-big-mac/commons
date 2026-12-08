#!/usr/bin/env python3
# How much does leaving out the planets' pull cost by December? A body that is not the one in question (Vesta): its true state from JPL on
# 21 January 1801, carried forward by the Sun's pull alone, beside JPL's own place for it on later dates (astrometric, from the Earth's centre).
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, astro as A, fit as Fm
D = os.path.expanduser('~/ceres/lit/jpl-test/')
def body(fn): t = open(D + fn, encoding='utf-8', errors='replace').read(); return [[x.strip() for x in l.split(',')] for l in t[t.index('$$SOE') + 5:t.index('$$EOE')].strip().split('\n')]
MON = dict(Jan=1, Feb=2, Mar=3, Apr=4, May=5, Jun=6, Jul=7, Aug=8, Sep=9, Oct=10, Nov=11, Dec=12)
w = [v for v in body('vesta-vectors.txt') if 'Jan-21' in v[1]][0]; x = np.array([float(z) for z in w[2:8]]); t0 = float(w[0])
for v in body('vesta-geocentre.txt'):
    y, m, d = v[0].split()[0].split('-')
    if (m, d) not in (('Jan', '21'), ('Feb', '10'), ('May', '01'), ('Aug', '09'), ('Oct', '28'), ('Dec', '07'), ('Dec', '27')): continue
    t = A.jd(int(y), MON[m], int(d), 18.0); a, dd = Fm.astrometric(x, t0, t); print(f'  {v[0]}: two-body place apart from JPL by {A.sep(a, dd, float(v[3]), float(v[4])) * 3600:8.1f} sec of arc ({A.sep(a, dd, float(v[3]), float(v[4])):.4f} deg)')
