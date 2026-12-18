#!/usr/bin/env python3
"""looks.py: the looks the sealed sheet named, made after the run with the sealed program's functions (none is a counted line).
   1. the 61 rates of each of the four (early German rain and warmth, Oxford rain and warmth), with the 49 days and with ten days left out,
      written to after/out/curves.tsv;  2. the early German years and Oxford stretch by stretch (J and U, hits of station-years classed);
   3. the late German years (already seen) with ten and with twenty days left out by this study's measure, to make the checker's figures of
      report 129 again (J by rain 54.5 and 54.1, by warmth 55.6 and 52.1)."""
import os, sys
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.expanduser('~/swithin3/src')); sys.path.insert(0, os.path.expanduser('~/swithin2/src'))
import numpy as np, sw3, sw2
H = os.path.expanduser; out = []; P = out.append
assert sw3.sealed() and os.path.exists(H('~/swithin3/out/run.out'))
sets = [('early German years', sw3.EARLY, sw3.load_dwd(sw3.EARLY)[1:]), ('Oxford', sw3.OXF, sw3.load_oxford(sw3.OXF))]
cols = ['start']; data = [['%d/%d' % (d, m) for (m, d) in sw3.PLACES]]
P('looks.py: the looks the sheet named')
P('2. STRETCH BY STRETCH (J and U in 100, hits of station-years classed; the 49 days for rain, ten days left out for warmth, as the lines stand)')
def jl(cE, cA, era, s, idx):
    v = ((cE != 0) & (cA != 0))[:, :, era.S == s]; h = ((cE == cA) & (cE != 0) & (cA != 0))[:, :, era.S == s]; n = v[idx].sum((1, 2)); k = h[idx].sum((1, 2))
    return (100 * np.mean(k[n > 0] / n[n > 0]) if (n > 0).any() else float('nan')), int(v[sw3.K7].sum())
for name, era, (R, T) in sets:
    T0 = sw3.tables(era, R, T, 0); T1 = sw3.tables(era, R, T, sw3.GAP)
    for kind, tabs in (('rain, the 49 days', T0[0]), ('rain, ten days left out', T1[0]), ('warmth, the 49 days', T0[1]), ('warmth, ten days left out', T1[1])):
        cols.append('%s: %s' % (name, kind)); data.append(['%.4f' % x for x in sw3.rate61(*tabs)])
    for kind, tabs in (('rain (the 49 days)', T0[0]), ('warmth (ten days left out)', T1[1])):
        P('   %s, %s: ' % (name, kind) + '; '.join('%d: J %.1f, U %.1f (%d station-years)' % (era.E[s], jl(tabs[0], tabs[1], era, s, sw3.JUL)[0], jl(tabs[0], tabs[1], era, s, sw3.JUN)[0], jl(tabs[0], tabs[1], era, s, sw3.JUL)[1]) for s in range(era.NS)))
open(H('~/swithin3/after/out/curves.tsv'), 'w').write('\t'.join(cols) + '\n' + '\n'.join('\t'.join(c[k] for c in data) for k in range(61)) + '\n')
P('1. THE CURVES: written to after/out/curves.tsv (61 placings; 8 columns)')
P('3. THE LATE GERMAN YEARS (seen) by this study\'s measure, with nought, ten and twenty days left out')
ids, st, R, T = sw2.load_all(); fl = [sw2.wet(R[s], 1.0) for s in range(len(ids))]; k77 = list(sw2.SUMMER).index(sw2.DAYS.index((7, 7))); used = np.array([s for s in range(len(ids)) if int(np.sum(~np.isnan(sw2.tables(fl[s], sw2.SUMMER)[0][:, k77]))) >= 60])
for gap in (0, 10, 20):
    (rE, rA), (wE, wA) = sw3.tables(sw3.LATE, R[used], T[used], gap); a = sw3.judge(sw3.LATE, rE, rA, 900 + gap, draws=2); b = sw3.judge(sw3.LATE, wE, wA, 950 + gap, draws=2)
    P('   %2d days left out: rain J %.1f (chance alone %.1f to %.1f), U %.1f, J less U %+.1f (%+.1f to %+.1f); warmth J %.1f (%.1f to %.1f), U %.1f, J less U %+.1f (%+.1f to %+.1f)' % (gap, 100 * a['v'][0], 100 * a['lo'][0], 100 * a['hi'][0], 100 * a['v'][1], 100 * a['v'][2], 100 * a['lo'][2], 100 * a['hi'][2], 100 * b['v'][0], 100 * b['lo'][0], 100 * b['hi'][0], 100 * b['v'][1], 100 * b['v'][2], 100 * b['lo'][2], 100 * b['hi'][2]))
print('\n'.join(out))
