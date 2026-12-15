# hold_g221.py: before the lock, the twice-mended program held to the figures my checker laid down (its g221.json) for three named made-up worlds with the ten degrees in
# the stratum: the six figures with their ranges and the five checks on D_low. Shifted worlds only (the real gusts beside another year's barometer).
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
import sys, json, importlib.util
import numpy as np
H = os.path.expanduser; _s = importlib.util.spec_from_file_location('squall_prog', H('~/squall/src/squall.py')); SQ = importlib.util.module_from_spec(_s); sys.modules['squall_prog'] = SQ; _s.loader.exec_module(SQ)
lines = []
def out(s=''): print(s, flush=True); lines.append(s)
g = json.load(open(H('~/night/check/s221/out/g221.json'))); data = SQ.load_all(out); C, used, kept = SQ.E.select(data); bots = SQ.BL.find_bottoms(data, kept); Rg = SQ.raw_gusts(data, kept); KEY = SQ.keys_of(Rg, kept); Wm = SQ.BL.weights_months(); Wy = SQ.BL.weights_years()
r2 = lambda x: round(float(x) + 0.0, 2); ncmp = ndiff = 0
def same(mine, theirs, lab):
    global ncmp, ndiff
    a = [r2(mine['v']), r2(mine['range'][0]), r2(mine['range'][1])]; b = [r2(x) for x in theirs[:3]]; ncmp += 1
    if a != b: ndiff += 1; out(f"   DIFFERS {lab}: mine {a}, the checker's {b}")
for k, off in ((3, 0), (-5, 7), (8, -7)):
    assert abs(365 * k + off) >= 358; R = SQ.BL.events_from(bots, used, kept, shift=(365 * k + off) * SQ.DAY); S = SQ.Study(R, Rg, kept, KEY, Wm, Wy); G = g[f'{k},{off}']; assert int(S.P['ok'].sum()) == G['n'], (int(S.P['ok'].sum()), G['n'])
    F = S.figures(); Ck = S.checks('D_low')
    for n_ in SQ.FIGS: same(F[n_], G['F'][n_], f'world {k},{off} {n_}')
    same(Ck['once'], G['once'], 'once'); same(Ck['alike'], G['alike'], 'alike'); same(Ck['eight'], G['eight'], 'eight')
    names = [SQ.NAME[st] for st in kept]
    for i, n_ in enumerate(names): same(Ck['left_out'][n_], G['left'][i] if isinstance(G['left'], list) else G['left'][n_], f'left out {n_}'); same(Ck['each'][n_], G['each'][i] if isinstance(G['each'], list) else G['each'][n_], f'each {n_}')
    out(f"   world k = {k:+d}, off = {off:+d}: events IN {int(S.P['ok'].sum())}; D_low {SQ.fmd(F['D_low'])}")
out(f"compared {ncmp} figures (value and both ends of the range, to two decimals); differing: {ndiff}")
open(H('~/squall/scratch/hold_g221.out'), 'w').write('\n'.join(lines) + '\n')
