#!/usr/bin/env python3
# Looking afterwards (7 December 2026, after the sealed scoring of the tenth sheet and the checker's report check-orient-25): the checker's chief counts made again by me.
# Nothing here was sealed.  A country's churches are set against that country's own gridded fields, as in the sealed scoring.
import sys, os, collections
import numpy as np
sys.path.insert(0, os.path.expanduser('~/roman/else')); import score_else as E
G, rows = E.read(); GR = E.groups(G); s = E.Set(G, rows, GR); one = np.ones(s.n)
toE = s.east          # the church's axis stands nearer the arm nearest east than the other arm (whether it lies along the cross or not)
on = s.near; off = ~s.near
def rng(fn, ndraw=2000):
    r = s.ranges(fn, ndraw); return f'{r[0]:+.3f} to {r[1]:+.3f}'
sh = lambda w, m: float((w * m * toE).sum() / (w * m).sum()) if (w * m).sum() > 0 else float('nan')
print(f'churches {s.n}; along the cross {int(on.sum())}, of them nearer the arm nearest east {int((on & toE).sum())} ({sh(one, on):.3f}); not along the cross {int(off.sum())}, of them nearer that arm than the other {int((off & toE).sum())} ({sh(one, off):.3f}); on less off {sh(one, on) - sh(one, off):+.3f} (range {rng(lambda w: sh(w, on) - sh(w, off))})')
print('by how near "along" is (within so many degrees of an arm): ' + '; '.join(f'{d}: {sh(one, s.dg <= d):.3f} of {int((s.dg <= d).sum())}' for d in (5, 10, 15, 20)))
print('by how far the cross is turned (on the cross | off it):')
for lo, hi in ((10, 25), (25, 40), (40, 45.01)):
    b = (s.th >= lo) & (s.th < hi); print(f'   {lo:.0f} to {min(hi, 45):.0f}: {sh(one, on & b):.3f} of {int((on & b).sum())} | {sh(one, off & b):.3f} of {int((off & b).sum())}')
print('country by country, those with 20 or more along the cross (on the cross | off it):'); xs = []; ys = []
for c, v in collections.Counter(s.c[on]).most_common():
    if v >= 20: m = s.c == c; xs.append(sh(one, on & m)); ys.append(sh(one, off & m)); print(f'   {c}: {int((on & m & toE).sum())} of {v}, {xs[-1]:.3f} | {int((off & m & toE).sum())} of {int((off & m).sum())}, {ys[-1]:.3f}')
print(f'   the two go together at {float(np.corrcoef(xs, ys)[0, 1]):+.2f} over {len(xs)} countries')
print('within 5 degrees of the cross, and of the compass, by how far the cross is turned in steps of 5 degrees from 10 to 45 (a church lying anyhow: 0.111):')
for lo, hi in ((10, 15), (15, 20), (20, 25), (25, 30), (30, 35), (35, 40), (40, 45.01)):
    b = (s.th >= lo) & (s.th < hi); print(f'   {lo:.0f} to {min(hi, 45):.0f}: {int(b.sum())} churches; cross {float(on[b].mean()):.3f}; compass {float((s.dc[b] <= 5).mean()):.3f}')
b20 = s.th >= 20; print(f'fields turned 20 degrees or more: {int(b20.sum())} churches; within 5 degrees of the cross {float(on[b20].mean()):.3f}, of the compass {float((s.dc[b20] <= 5).mean()):.3f}; fields turned 10 to 20: {int((~b20).sum())} churches; {float(on[~b20].mean()):.3f} and {float((s.dc[~b20] <= 5).mean()):.3f}')
