# Before any real ozone is fetched: the scoring program on made-up ozone worlds, with the real twilights of the
# in-hand units before December 2025. (1) Worlds that have nothing to do with the twilights: how often does each
# line's condition come about by chance? (2) Worlds with an effect put in: is it found, and does the interval hold it?
#   madeup.py NWORLDS NPLANT NPROC
import sys
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/home/agent1/breath/src'); import score, watch
def job(a):
    seed, plant = a; T = watch.table('inhand')
    M = score.measures('inhand', score.MadeUp(seed, int(T['t'].min() // 86400) - 40, int(T['t'].max() // 86400) + 40), plant)
    return dict(seed=seed, plant=plant, b=M['b12'], iv=M['iv12'], b2=M['b2_12'], d2=M['iv2diff_12'], later=M['b_later_12'], same=M['b_same_12'], b14=M['b14'], dusk=M['b12_dusk'], dawn=M['b12_dawn'],
                b3=M['b3_12'], iv3=M['iv3_12'], bw=M.get('bw_12'), ivw=M.get('ivw_12'), nw=M['nw_12'])
if __name__ == '__main__':
    NW, NPL, NP = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    jobs = [(s, 0.0) for s in range(101, 101 + NW)] + [(s, -0.116) for s in range(501, 501 + NPL)]
    with Pool(NP) as p: R = p.map(job, jobs, chunksize=1)
    for nm, G in (('(1) %d made-up worlds with no effect' % NW, [r for r in R if r['plant'] == 0.0]), ('(2) %d made-up worlds with -0.116 degree per 100 DU put in' % NPL, [r for r in R if r['plant'] != 0.0])):
        if not G: continue
        b = np.array([r['b'] for r in G]); lo = np.array([r['iv'][0] for r in G]); hi = np.array([r['iv'][1] for r in G]); n = len(G); z1 = (b < 0) & (hi < 0)
        print(f'{nm}, the in-hand twilights before December 2025 ({G[0]["nw"]} of the passages have a watcher):')
        print(f'    slope at level 12: mean {b.mean():+.4f}, scatter {b.std():.4f} degree per 100 DU, from {b.min():+.4f} to {b.max():+.4f}; the middle half-width of the interval {np.median((hi - lo) / 2):.4f}')
        print(f'    interval wholly below nought (as Z1 and Z7 ask): {int(z1.sum())} of {n}; wholly above: {int((lo > 0).sum())}; holding -0.116: {int(((lo <= -0.116) & (hi >= -0.116)).sum())}; slope between -0.04 and -0.25 (Z2, Z8): {int(((b <= -0.04) & (b >= -0.25)).sum())}')
        print(f'    dusks and dawns both negative (Z3): {sum(1 for r in G if r["dusk"] < 0 and r["dawn"] < 0)}; interval of TOWARD less AWAY wholly below nought (Z4): {sum(1 for r in G if r["d2"][1] < 0)}; ten days later less than half as large (Z5): {sum(1 for r in G if abs(r["later"]) < 0.5 * abs(r["same"]))}; level 14 more negative than level 12 (Z6): {sum(1 for r in G if r["b14"] < r["b"])}')
        print(f'    with the watcher\'s flag fitted beside, the ozone\'s interval wholly below nought (Z9): {sum(1 for r in G if r["ivw"] is not None and r["ivw"][0][1] < 0)}; mean ozone slope there {np.mean([r["bw"][0] for r in G if r["bw"] is not None]):+.4f}, mean flag slope {np.mean([r["bw"][1] for r in G if r["bw"] is not None]):+.4f}')
        print(f'    TOWARD and OVER fitted together: toward, mean {np.mean([r["b3"][0] for r in G]):+.4f}; over, mean {np.mean([r["b3"][1] for r in G]):+.4f}; toward\'s interval wholly below nought: {sum(1 for r in G if r["iv3"][0][1] < 0)}')
