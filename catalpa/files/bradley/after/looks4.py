#!/usr/bin/env python3
"""After-looks, fourth part: his "by the hypothesis" column line by line against the modern aberration, the dates read as days from noon.
usage: looks4.py > after/out/looks4.out"""
import os, sys, math, io, contextlib
sys.path.insert(0, os.path.expanduser('~/bradley/src')); sys.path.insert(0, os.path.expanduser('~/bradley/after'))
import bradley as B
with contextlib.redirect_stdout(io.StringIO()): import looks2 as L2
stars = B.stars; D = B.load(); rms = B.rms
print('AFTER-LOOKS, fourth part (not forecasts): his column line by line, the dates read as days from noon')
for T in 'GE':
    st = B.star(*B.STAR[T]); dates = [r[0] for r in D[T]]
    astro = [stars.transit_jd(st, d[0], d[1], d[2] + B.OS, reckoning='astronomical') for d in dates]; tb = L2.table_at(T, astro)
    h = [B.SIGN[T] * r[2] for r in D[T]]; y = [B.SIGN[T] * r[1] for r in D[T]]
    Kh, rh, co = tb.fit(h, 'N'); K, ra, _ = tb.fit(y, 'A')
    print('TABLE %s: his column asks for %.3f; leftovers %.3f. Line by line: date, his column as printed, the modern curve with that constant (in his counting), the difference; the observation\'s leftover by A' % (T, Kh, rms(rh)))
    for r, hv, res, u, o in zip(D[T], h, rh, tb.u, ra):
        print('   %d-%02d-%02d  %5.1f  %6.2f  %+5.2f   %+5.2f' % (r[0] + (r[2], B.SIGN[T] * (hv - res), B.SIGN[T] * res, o)))
    # each line of his column left out in turn: does one line carry the misfit?
    lo = []
    for i in range(len(h)):
        X = [[1.0, tb.u[j]] for j in range(len(h)) if j != i]; co2, res2, _ = B.lsq(X, [h[j] for j in range(len(h)) if j != i]); lo.append((rms(res2), dates[i]))
    lo.sort(); print('   with one line left out the leftovers run from %.3f (without %d-%02d-%02d) to %.3f' % ((lo[0][0],) + lo[0][1] + (lo[-1][0],)))
    print('   observations by A with the day from noon: K %.3f +- %.3f, leftovers %.3f; f %+.2f +- %.2f' % (K, tb.se(y, 'A'), rms(ra), tb.factor(y)[0], tb.factor(y)[1]))
