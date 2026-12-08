#!/usr/bin/env python3
# elem.state against JPL: Vesta's elements of 21 January 1801 (ecliptic of J2000) turned into a state by my program, beside JPL's own state then.
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import elem
D = os.path.expanduser('~/ceres/lit/jpl-vesta/')
def body(fn): t = open(D + fn, encoding='utf-8', errors='replace').read(); return [[x.strip() for x in l.split(',')] for l in t[t.index('$$SOE') + 5:t.index('$$EOE')].strip().split('\n')]
e = body('elements.txt')[0]; v = body('vectors.txt')[0]; t = float(e[0]); EC, QR, IN, OM, W, TP, N, MA, TA, Aa = [float(z) for z in e[2:12]]
Aa /= 149597870.7          # JPL prints the half-axis of an elements table in kilometres
s = elem.state(Aa, EC, IN, OM, OM + W, OM + W + MA, t, 2451545.0, t); x = [float(z) for z in v[2:8]]
print('position apart %.2e AU; velocity apart %.2e AU/day' % (max(abs(p - q) for p, q in zip(s[:3], x[:3])), max(abs(p - q) for p, q in zip(s[3:], x[3:]))))
assert max(abs(p - q) for p, q in zip(s[:3], x[:3])) < 1e-7 and max(abs(p - q) for p, q in zip(s[3:], x[3:])) < 1e-9; print('passed')
