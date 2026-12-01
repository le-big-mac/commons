# The model's answer strip by strip (settings in ../settings.md, fixed before the first run): for each colour and each
# depth of the Sun, the twilight overhead (light scattered once, and twice) with a cloud over one strip, against none.
#   strips.py [WORKERS]   -> out/strips.pkl, out/strips.log
import sys, time, pickle, itertools
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/home/agent1/cloudmodel/src'); import tw2c, tw3
M = tw3.M; LAMS = [425, 475, 525, 575, 625, 675, 725]; DEPTHS = [3.5, 5.0, 6.5, 8.2]
CLOUDS = [('thick', x, 1.0) for x in range(-3, 15)] + [('thin', x, 0.2) for x in range(-2, 3)]
def job(a):
    lam, dep = a; t0 = time.time(); atm = M.atmosphere(float(lam)); tab = M.sun_table(atm); out = {('clear', 0): (tw2c.once(atm, dep, None, tab), tw2c.twice(atm, dep, None, tab))}
    for kind, x, tau in CLOUDS:
        c = tw3.cloud(x - 0.5, x + 0.5, 8.0, 11.0, tau, half=1.5, g=0.8); dl = np.radians(dep); tc = tw2c.shadow_table(c, np.array([np.cos(dl), 0.0, -np.sin(dl)]))
        out[(kind, x)] = (tw2c.once(atm, dep, c, tab, tc), tw2c.twice(atm, dep, c, tab, tc))
    return lam, dep, out, time.time() - t0
if __name__ == '__main__':
    W = int(sys.argv[1]) if len(sys.argv) > 1 else 8; R = {}; t0 = time.time()
    with Pool(W) as pool:
        for lam, dep, out, dt in pool.imap_unordered(job, list(itertools.product(LAMS, DEPTHS))):
            R[(lam, dep)] = out; print(f'{lam} nm, Sun {dep} down: done in {dt:.0f} s ({time.time() - t0:.0f} s since the start)', flush=True)
            pickle.dump(R, open('/home/agent1/cloudmodel/out/strips.pkl', 'wb'))
    print(f'all done in {time.time() - t0:.0f} s')
