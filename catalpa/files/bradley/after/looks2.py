#!/usr/bin/env python3
"""After-looks, second part: which day do his dates mean, and how does his "by the hypothesis" column run against the modern reckoning?
(after the seal and the run; nothing here was forecast).   usage: looks2.py > after/out/looks2.out"""
import os, sys, math
sys.path.insert(0, os.path.expanduser('~/bradley/src'))
import bradley as B
stars = B.stars; D = B.load(); rms = B.rms

def table_at(T, jds):
    """a Table whose passages are set by hand (for day-reckonings the sealed program does not have)"""
    tb = B.Table(T, [r[0] for r in D[T]]); st = tb.st
    tb.jd = jds; P = [B.parts(st, j) for j in jds]; tb.u = [p[0] for p in P]; tb.t = [(j - jds[0]) / 365.25 for j in jds]
    full = [p[1] + p[2] for p in P]; a0 = sum(B.parts(st, jds[0])[1:]); a1 = sum(B.parts(st, jds[0] + 365.25)[1:])
    tb.slow = {'A': [f - a0 - (a1 - a0) * t for f, t in zip(full, tb.t)], 'N': [0.0] * len(jds)}
    return tb

def figures(T, tb):
    y = [B.SIGN[T] * r[1] for r in D[T]]; h = [B.SIGN[T] * r[2] for r in D[T]]
    K, ra, _ = tb.fit(y, 'A'); Kn, rn, _ = tb.fit(y, 'N'); Kh, rh, _ = tb.fit(h, 'N')
    d5 = [hv - B.KHIS * u for hv, u in zip(h, tb.u)]; m5 = sum(d5) / len(d5)
    return K, rms(ra), Kn, rms(rn), Kh, rms(rh), rms([v - m5 for v in d5]), tb.factor(y)[0]

print('AFTER-LOOKS, second part (not forecasts)')
print('1. WHICH DAY. For each reading of his dates: K by A and its leftovers; K with nothing put in and its leftovers; the constant his hypothesis column asks for and ITS leftovers (a column')
print('   reckoned by him for the right instants and rounded to halves should leave about 0.12 to 0.14); the figure of B5; the multiplier f.')
for T in 'GE':
    st = B.star(*B.STAR[T]); dates = [r[0] for r in D[T]]
    civil = [B.passage(st, *d) for d in dates]
    astro = [stars.transit_jd(st, d[0], d[1], d[2] + B.OS, reckoning='astronomical') for d in dates]
    hours = [((j - (stars.jd_of(d[0], d[1], d[2] + B.OS) - stars.LON / 360.0)) * 24.0) for j, d in zip(civil, dates)]
    print('TABLE %s: local hour of the passage on each civil date: %s' % (T, ' '.join('%.1f' % h for h in hours)))
    print('   passages before noon (which the day reckoned from noon puts a day later): %d of %d' % (sum(a - c > 0.5 for a, c in zip(astro, civil)), len(dates)))
    for name, jds in (('the civil day (the sealed run)', civil), ('the day reckoned from noon', astro), ('every date a day later', [j + 1 for j in civil]), ('two days later', [j + 2 for j in civil]),
                      ('three days later', [j + 3 for j in civil]), ('a day earlier', [j - 1 for j in civil]),
                      ('the day from noon, counted the other way (morning passages a day EARLIER)', [c - 1 if a - c > 0.5 else c for a, c in zip(astro, civil)])):
        print('   %-74s K %.3f lo %.3f | N: K %.3f lo %.3f | his column: %.3f lo %.3f | B5 %.3f | f %+.2f' % ((name + ':',) + figures(T, table_at(T, jds))))
print('2. THE PHASE OF HIS COLUMN, left free: his "by the hypothesis" column fitted by a constant and a multiple of the modern unit aberration reckoned tau days after each (civil) passage;')
print('   the tau that leaves least, and the range of tau within which the leftovers stay under the least plus a tenth:')
for T in 'GE':
    st = B.star(*B.STAR[T]); dates = [r[0] for r in D[T]]; civil = [B.passage(st, *d) for d in dates]; h = [B.SIGN[T] * r[2] for r in D[T]]; y = [B.SIGN[T] * r[1] for r in D[T]]
    best = None; rows = []
    for k in range(-80, 81):
        tau = k / 10.0; tb = table_at(T, [j + tau for j in civil]); Kh, rh, _ = tb.fit(h, 'N'); Ko, ro, _ = tb.fit(y, 'A'); rows.append((tau, Kh, rms(rh), Ko, rms(ro)))
    bh = min(rows, key=lambda r: r[2]); bo = min(rows, key=lambda r: r[4])
    inh = [r[0] for r in rows if r[2] < bh[2] + 0.1]; ino = [r[0] for r in rows if r[4] < bo[4] + 0.1]
    print('   %s: his column runs best %+.1f days from the civil passage (K %.3f, leftovers %.3f; within a tenth from %+.1f to %+.1f days); his OBSERVATIONS best %+.1f days (K by A %.3f, leftovers %.3f; within a tenth from %+.1f to %+.1f)'
          % (T, bh[0], bh[1], bh[2], min(inh), max(inh), bo[0], bo[3], bo[4], min(ino), max(ino)))
