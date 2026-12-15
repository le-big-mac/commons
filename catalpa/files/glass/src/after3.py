# after3.py: one more look made after the scoring, by a rule written the same day for another study (my rule 124: a figure pooled over stations is tried with each station
# left out in turn). The chief figure of the barometer rhyme, LONG less SHORT in the sealed strata, and two others, each with every airfield left out in turn.
#   after3.py -> out/after3.out, out/after3.json
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'          # one thread, before numpy is imported
import sys, json, importlib.util
import numpy as np
H = os.path.expanduser; B = H('~/glass/'); sys.path.insert(0, B + 'src')
import glass as G
_sp = importlib.util.spec_from_file_location('glass_after2', B + 'src/after2.py'); A2 = importlib.util.module_from_spec(_sp); sys.modules['glass_after2'] = A2; _sp.loader.exec_module(A2)
E = G.E; NAME = G.NAME; wdiff = A2.wdiff; fm = A2.fm; clean = A2.clean
if __name__ == '__main__':
    lines_ = []
    def out(s=''): print(s, flush=True); lines_.append(s)
    out('One more look made after the scoring (14 December 2026): the figures with each airfield left out in turn. It decides nothing.')
    data = G.load_cache(out); C, used, kept = E.select(data, horizon=72); Wm = G.weights_months(); Wy = G.weights_years(); R = G.rows(data, C, used, kept); c = G.classes(R); J = {}
    S_, M_, L_, N_, g = c['S'], c['M'], c['L'], c['N'], c['G']; w24 = R['w24']; st = R['s']; sealed = json.load(open(B + 'out/real.json'))['figures']
    for key, m1, m2, lab in (('D_LS', L_, S_, 'LONG less SHORT'), ('D_MS', M_, S_, 'MIDDLE less SHORT'), ('D_FN', g, N_, 'falling (first rain since the sign) less not falling')):
        SD = G.strata_of(R, key); base = wdiff(R, SD, m1, m2, w24, Wm, Wy); assert abs(base['v'] - sealed[key]['v']) < 1e-9 and abs(base['range'][0] - sealed[key]['range'][0]) < 1e-9, key
        out(f"\n{key} ({lab}), as sealed: {fm(base)}"); J[key] = dict(all=clean(base), left_out={})
        for i, s_ in enumerate(kept):
            d = wdiff(R, SD, m1 & (st != i), m2 & (st != i), w24, Wm, Wy); J[key]['left_out'][NAME[s_]] = clean(d); out(f"   without {NAME[s_]}: {d['v']:+.2f} (range {d['range'][0]:+.2f} to {d['range'][1]:+.2f})")
        vals = [v['v'] for v in J[key]['left_out'].values()]; sgn = 1 if base['v'] > 0 else -1; ncl = sum(1 for v in J[key]['left_out'].values() if (v['range'][0] > 0 if sgn > 0 else v['range'][1] < 0))
        out(f"   with each airfield left out in turn: from {min(vals):+.2f} to {max(vals):+.2f}; clear with the sign of the whole in {ncl} of {len(vals)}"); J[key]['clear'] = ncl
    open(B + 'out/after3.out', 'w').write('\n'.join(lines_) + '\n'); json.dump(J, open(B + 'out/after3.json', 'w'), indent=1, default=float)
