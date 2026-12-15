# cover_w4.py: in the worlds of the twice-mended program, W4's ranges for D_low held nought in 17 of 20 draws, the mark itself. Sixty OTHER draws of the same kind
# (the true turns; made-up gusts with the chance of the report's own stratum times 1.5 for every report in a window of any event), with the full 2,000 redrawings,
# to see whether the ranges are too narrow there or the 17 was chance. Made-up gusts only.
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
import sys, importlib.util, multiprocessing as mp
import numpy as np
H = os.path.expanduser; _s = importlib.util.spec_from_file_location('squall_prog', H('~/squall/src/squall.py')); SQ = importlib.util.module_from_spec(_s); sys.modules['squall_prog'] = SQ; _s.loader.exec_module(SQ)
if __name__ == '__main__':
    lines = []
    def out(s=''): print(s, flush=True); lines.append(s)
    data = SQ.load_all(out); SQ.SEL_W = SQ.E.select(data); C, used, kept = SQ.SEL_W; SQ.BOT_W = SQ.BL.find_bottoms(data, kept); SQ.RG_W = SQ.raw_gusts(data, kept); SQ.KEY_W = SQ.keys_of(SQ.RG_W, kept); SQ.WM_W = SQ.BL.weights_months(); SQ.WY_W = SQ.BL.weights_years()
    SQ.UQ_W = SQ.usual_q(SQ.RG_W, used, kept, SQ.KEY_W); SQ.R_TRUE = SQ.BL.events_from(SQ.BOT_W, used, kept); SQ.P_TRUE = SQ.rows_of(SQ.R_TRUE, SQ.RG_W, kept)
    with mp.get_context('fork').Pool(4) as pool: res = pool.map(SQ.made_up, [('gusty', 20290000 + d) for d in range(60)])
    out('Sixty other draws of made-up gusts at the true turns, the weather about every turn half as gusty again on both sides alike (2,000 redrawings):')
    for f_ in SQ.FIGS:
        v = np.array([o['F'][f_]['v'] for o in res]); se = v.std(ddof=1) / np.sqrt(len(v)); out(f"   {f_:<10} mean {v.mean():+.4f}; spread {v.std(ddof=1):.3f}; mean over its standard error {v.mean() / se:+.1f}; range holds nought in {sum(SQ.holdd(o['F'][f_]) for o in res)} of {len(res)}; mean width of the range {np.mean([o['F'][f_]['range'][1] - o['F'][f_]['range'][0] for o in res]):.2f}")
    open(H('~/squall/scratch/cover_w4.out'), 'w').write('\n'.join(lines) + '\n')
