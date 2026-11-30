# AFTER THE FACT: the model's two tallies (screen2.py) seen through the same witness. If each strip of high cloud took
# away the model's share of the light (shares added, which overstates where strips share beams), what slope would one
# sampled point alone show, given how alike the reanalysis's high cloud is from point to point along the line? Set
# beside what the meters show point by point (look1.py, part 5), each level alone.
import pickle, sys, numpy as np, importlib.util
def byp(name, path):
    sp = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
score = byp('hscore', '/home/agent1/horizon/src/score.py'); sample = score.sample; S1 = byp('screen1', '/home/agent1/horizon/src/screen.py')
T = score.load('real'); ok = T['ok']; y = T['y'][ok]; C = T['C'][ok][:, 0, :27]; lev = T['level'][ok]; A = sample.ARCS
wt = {l: S1.SUN[l] * S1.RESP[l] for l in S1.LAMS}
for lv, dep, steep in ((12.0, 5.0, 1.23), (14.0, 6.5, 1.15)):
    P = pickle.load(open(f'/home/agent1/horizon-look/out/screen2_{dep:g}.pkl', 'rb')); R = P['R']; den = sum(wt[l] * R[l][0][1:].sum() for l in S1.LAMS)
    m = lev == lv; c = C[m]; yy = y[m]; cov = np.cov(c.T); var = np.diag(cov)
    obs = np.array([np.polyfit(c[:, i], yy, 1)[0] for i in range(27)])
    print(f'\nlevel {lv:.0f} (model run with the Sun {dep} degrees down; steepness {steep} a degree). Slopes at single points, degrees for full cover:')
    print('   arc from the meter:      ' + ' '.join(f'{a:+6.0f}' for a in A[10:27]))
    print('   the meters:              ' + ' '.join(f'{v:+6.3f}' for v in obs[10:27]))
    for ti, top in ((2, 8.0), (3, 11.0), (4, 14.0)):
        for name, idx in (('sunbeam alone', 1), ('both tallies', 3)):
            share = np.array([sum(wt[l] * R[l][idx][1:, ti, b].sum() for l in S1.LAMS) / den for b in range(S1.NB)])          # strips centred -4 ... +17
            kap = np.zeros(27)
            for b in range(S1.NB):
                a = S1.A0 + 0.5 + b
                if a == 0 or a < A[0] or a > A[-1]: continue                                 # the meter's own strip is left out: its sky is clear by its own test
                kap[int(round(a - A[0]))] = -np.log(1 - min(share[b], 0.95)) / steep
            pred = -(cov @ kap) / var
            pk = A[np.argmin(pred)]; print(f'   model, top {top:2.0f} km, {name:13s}: ' + ' '.join(f'{v:+6.3f}' for v in pred[10:27]) + f'   most negative at {pk:+.0f}')
    print(f'   the meters\' most negative at {A[np.argmin(obs)]:+.0f}')
