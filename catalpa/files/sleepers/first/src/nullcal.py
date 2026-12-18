#!/usr/bin/env python3
"""nullcal.py: made-up records with no memory at all (240 of them under four seeds, 8 stations each): how far the pooled rain hit rate and the pooled lean of
days 11 to 40 wander from record to record, to hold against the give or take that the program's deals and draws tell for one such record (about 1.5 in 100
and about 0.017).  Written when case 7 of the self-check came out with a rain hit rate of 45.3, which the deals call clear of chance: is the range too narrow,
or was that record a rare one?"""
import os, sys
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.expanduser('~/swithin2/src'))
import numpy as np, sw2
ALL = {'hr': [], 'hg': [], 'hw': [], 'ln': []}
f = lambda v: 'mean %.2f, spread %.2f, least %.2f, most %.2f; further than 2 x 1.5 from 50: %d of %d; further than 3 x 1.5: %d' % (100 * np.mean(v), 100 * np.std(v, ddof=1), 100 * np.min(v), 100 * np.max(v), int(np.sum(np.abs(np.array(v) - 0.5) > 0.03)), len(v), int(np.sum(np.abs(np.array(v) - 0.5) > 0.045)))
for seed in (5, 11, 77, 78):
    rng = np.random.default_rng(seed); hr, hg, hw, ln = [], [], [], []
    for k in range(60):
        R, T = sw2.made_up(rng, r=0.0)
        cl = [sw2.period_classes(R[s], T[s], 1.0, 6, 27) for s in range(8)]; hr.append(np.nanmean(sw2.rates(np.array([c[0] for c in cl]), np.array([c[1] for c in cl]))[0]))
        cg = [sw2.period_classes(R[s], T[s], 1.0, 6, 27, sw2.GAP) for s in range(8)]; hg.append(np.nanmean(sw2.rates(np.array([c[0] for c in cg]), np.array([c[1] for c in cg]))[0])); hw.append(np.nanmean(sw2.rates(np.array([c[2] for c in cg]), np.array([c[3] for c in cg]))[0]))
        TS = [sw2.tables(sw2.wet(R[s], 1.0), sw2.SUMMER) for s in range(8)]; b, _ = sw2.lean(TS, sw2.E29, 0, 1); ln.append(b[:, 1].mean())
    print('seed %d, 60 records with no memory: rain hit rate, the 49 days (in 100): ' % seed + f(hr))
    for k, v in (('hr', hr), ('hg', hg), ('hw', hw), ('ln', ln)): ALL[k] += v
print('ALL 240 RECORDS'); print('rain hit rate, the 49 days (in 100): ' + f(ALL['hr'])); print('rain hit rate, ten days left out: ' + f(ALL['hg'])); print('warmth hit rate, ten days left out: ' + f(ALL['hw']))
ln = np.array(ALL['ln']); print('lean, days 11 to 40: mean %+.4f, spread %.4f, least %+.4f, most %+.4f' % (ln.mean(), ln.std(ddof=1), ln.min(), ln.max()))
