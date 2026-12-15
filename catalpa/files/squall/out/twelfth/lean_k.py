# lean_k.py: in the first try of the worlds, K leaned -0.09 (2.1 of its standard errors) over twenty draws of made-up gusts at the true turns with nothing planted.
# Sixty OTHER draws of the same kind (other seeds), to see whether the lean is the method's or chance. Made-up gusts only: no real gust beside a turn.
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
import sys, importlib.util, multiprocessing as mp
import numpy as np
H = os.path.expanduser; _s = importlib.util.spec_from_file_location('squall_prog', H('~/squall/src/squall.py')); SQ = importlib.util.module_from_spec(_s); sys.modules['squall_prog'] = SQ; _s.loader.exec_module(SQ)
if __name__ == '__main__':
    lines = []
    def out(s=''): print(s, flush=True); lines.append(s)
    data = SQ.load_all(out); SQ.SEL_W = SQ.E.select(data); C, used, kept = SQ.SEL_W; SQ.BOT_W = SQ.BL.find_bottoms(data, kept); SQ.RG_W = SQ.raw_gusts(data, kept); SQ.KEY_W = SQ.keys_of(SQ.RG_W, kept); SQ.WM_W = SQ.BL.weights_months(400); SQ.WY_W = SQ.BL.weights_years(400)
    SQ.UQ_W = SQ.usual_q(SQ.RG_W, used, kept, SQ.KEY_W); SQ.R_TRUE = SQ.BL.events_from(SQ.BOT_W, used, kept); SQ.P_TRUE = SQ.rows_of(SQ.R_TRUE, SQ.RG_W, kept)
    with mp.get_context('fork').Pool(4) as pool: res = pool.map(SQ.made_up, [('null', 20280000 + d) for d in range(60)])
    out('Sixty other draws of made-up gusts at the true turns, nothing planted (ranges from 400 redrawings):')
    for f_ in SQ.FIGS:
        v = np.array([o['F'][f_]['v'] for o in res]); se = v.std(ddof=1) / np.sqrt(len(v)); out(f"   {f_:<10} mean {v.mean():+.4f}; spread {v.std(ddof=1):.3f}; mean over its standard error {v.mean() / se:+.1f}; range holds nought in {sum(SQ.holdd(o['F'][f_]) for o in res)} of {len(res)}")
    open(H('~/squall/scratch/lean_k.out'), 'w').write('\n'.join(lines) + '\n')
