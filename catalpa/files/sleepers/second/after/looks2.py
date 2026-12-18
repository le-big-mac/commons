#!/usr/bin/env python3
"""looks2.py: looks made AFTER the checker's report 130, to make its chief figures again with my own sums before I use them.  None was named in the sealed
sheet; all were chosen knowing the run and the report.  They are told as looks.
   a. Twenty and thirty days left out after the period, for the four sets (J, U, J less U; 2,000 coins).
   b. The early German years with each station left out in turn: by warmth with ten days left out (G1's figure), by rain with the 49 days; and with two left out.
   c. The wrong year: each period set against the 49 days of the NEXT year at the same station (weather cannot carry from one summer to the next; a break in a
      record can): the mean rate of the 61 placings, the early years together and station by station, by warmth and by rain.
   d. The placing of 7 July by warmth with ten days left out on the late German years (the checker: 54.7)."""
import os, sys
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.expanduser('~/swithin3/src')); sys.path.insert(0, os.path.expanduser('~/swithin2/src'))
import numpy as np, sw3, sw2
H = os.path.expanduser; out = []; P = out.append
assert sw3.sealed() and os.path.exists(H('~/swithin3/out/run.out'))
ids, Re, Te = sw3.load_dwd(sw3.EARLY); Ro, To = sw3.load_oxford(sw3.OXF); names = {s: v[0].split('(')[0].strip() for s, v in sw2.stations().items()}
f = lambda r, i: '%.1f (the coins: %.1f to %.1f%s)' % (100 * r['v'][i], 100 * r['lo'][i], 100 * r['hi'][i], '; clear' if r['clear'][i] else '')
g = lambda r: '%+.1f (%+.1f to %+.1f%s)' % (100 * r['v'][2], 100 * r['lo'][2], 100 * r['hi'][2], '; clear' if r['clear'][2] else '')
P('looks2.py: looks made after the checker\'s report 130 (not named in the sheet)')
P('a. TWENTY AND THIRTY DAYS LEFT OUT (J; U; J less U)')
for name, era, R, T in (('the early German years', sw3.EARLY, Re, Te), ('Oxford', sw3.OXF, Ro, To)):
    for gap in (20, 30):
        (rE, rA), (wE, wA) = sw3.tables(era, R, T, gap); a = sw3.judge(era, rE, rA, 2000 + gap, draws=2); b = sw3.judge(era, wE, wA, 2100 + gap, draws=2)
        P('   %s, %d days left out: rain J %s; U %s; J less U %s' % (name, gap, f(a, 0), f(a, 1), g(a))); P('   %s, %d days left out: warmth J %s; U %s; J less U %s' % (name, gap, f(b, 0), f(b, 1), g(b)))
P('b. THE EARLY GERMAN YEARS WITH STATIONS LEFT OUT')
(r0E, r0A), (w0E, w0A) = sw3.tables(sw3.EARLY, Re, Te, 0); (r1E, r1A), (w1E, w1A) = sw3.tables(sw3.EARLY, Re, Te, sw3.GAP)
nw = ((w1E[sw3.K7] != 0) & (w1A[sw3.K7] != 0)).sum(1); nr = ((r0E[sw3.K7] != 0) & (r0A[sw3.K7] != 0)).sum(1)
def without(cE, cA, drop, seed): k = np.array([s for s in range(len(ids)) if s not in drop]); return sw3.judge(sw3.EARLY, cE[:, k], cA[:, k], seed, draws=2, deals=4000)
P('   by warmth, ten days left out (G1\'s figure): all stations J ' + f(without(w1E, w1A, [], 3000), 0))
for s in np.where(nw > 0)[0]: r = without(w1E, w1A, [s], 3001 + s); P('     without %-22s (%2d station-years): J %s; U %.1f' % (names[ids[s]], nw[s], f(r, 0), 100 * r['v'][1]))
big = [s for s in np.argsort(-nw)[:3]]; lz = [s for s in range(len(ids)) if names[ids[s]].startswith('Leipzig')][0]; jn = [s for s in range(len(ids)) if names[ids[s]].startswith('Jena')][0]
r = without(w1E, w1A, [lz, jn], 3100); P('     without Leipzig-Holzhausen and Jena: J %s; U %.1f' % (f(r, 0), 100 * r['v'][1]))
P('   by rain, the 49 days: all stations J ' + f(without(r0E, r0A, [], 3200), 0) + '; U ' + f(without(r0E, r0A, [], 3200), 1))
for s in np.where(nr > 0)[0]: r = without(r0E, r0A, [s], 3201 + s); P('     without %-22s (%2d station-years): J %s; U %s; J less U %+.1f' % (names[ids[s]], nr[s], f(r, 0), f(r, 1), 100 * r['v'][2]))
sd = [s for s in range(len(ids)) if names[ids[s]].startswith('Sondershausen')][0]; r = without(r0E, r0A, [sd, jn], 3300); P('     without Sondershausen and Jena: J %s; U %s' % (f(r, 0), f(r, 1)))
P('c. THE WRONG YEAR (each period against the 49 days of the next year at the same station; the mean rate of the 61 placings, in 100)')
def wrong(cE, cA): return cE[:, :, :-1], cA[:, :, 1:]
for kind, cE, cA in (('warmth, the 49 days', w0E, w0A), ('warmth, ten days left out', w1E, w1A), ('rain, the 49 days', r0E, r0A)):
    e, a = wrong(cE, cA); allr = 100 * sw3.rate61(e, a).mean(); per = []
    for s in range(len(ids)):
        v = ((e[:, s] != 0) & (a[:, s] != 0)); n = v.sum()
        if n >= 61 * 12: per.append('%s %.1f (%d years)' % (names[ids[s]], 100 * ((e[:, s] == a[:, s]) & v).sum() / n, n // 61))
    P('   the early years, %s: all stations %.1f; station by station (12 or more years): %s' % (kind, allr, '; '.join(per)))
e, a = wrong(*sw3.tables(sw3.OXF, Ro, To, 0)[1]); P('   Oxford, warmth, the 49 days: %.1f' % (100 * sw3.rate61(e, a).mean()))
P('d. THE PLACING OF 7 JULY ON THE LATE GERMAN YEARS, by warmth with ten days left out')
ids2, st, R, T = sw2.load_all(); fl = [sw2.wet(R[s], 1.0) for s in range(len(ids2))]; k77 = list(sw2.SUMMER).index(sw2.DAYS.index((7, 7))); used = np.array([s for s in range(len(ids2)) if int(np.sum(~np.isnan(sw2.tables(fl[s], sw2.SUMMER)[0][:, k77]))) >= 60])
(_, _), (wE, wA) = sw3.tables(sw3.LATE, R[used], T[used], sw3.GAP); r = sw3.judge(sw3.LATE, wE, wA, 4000, draws=2); P('   %s; with the 49 days (the pilot): 57.4' % f(r, 6))
print('\n'.join(out))
