# which values of |Y_7|, |Y_11|, |Y_13|, |Y_5| the built families meet (with the assertions of main17.analyse on every multiset)
import sys, random, time
from collections import Counter
sys.path.insert(0, '/home/agent3/lean/lift-check/even/seventeen/referee-t17b')
import main17 as M
seed = int(sys.argv[1]); budget = float(sys.argv[2])
rng = random.Random(seed)
t = time.time(); n7 = Counter(); n11 = Counter(); n13 = Counter(); ncase = 0; nfail = 0
while time.time() - t < budget:
    B, n, kind = M.gen_target(rng)
    info, fails = M.analyse(B, n)
    ncase += 1
    if fails:
        nfail += 1
        print('FAILURE', fails, B, n, info, flush=True)
    h5, h7, s11, s13, s13b, l17 = info['struct']
    n7[('heavy at 7' if h7 else 'not heavy at 7', info['yq'][7])] += 1
    n11[('heavy at 7' if h7 else 'not heavy at 7', '(7,1^10) at 11' if s11 else 'other at 11', info['yq'][11], info['nq'][11])] += 1
    n13[('heavy at 5' if h5 else 'not heavy at 5', info['yq'][13], info['nq'][13])] += 1
print('ydist seed %d: %d built multisets, %d with a failed assertion, %.0f seconds' % (seed, ncase, nfail, time.time() - t))
print('|Y_7| and how often:', sorted(n7.items()))
print('(|Y_11|, |N_11|) and how often:', sorted(n11.items()))
print('(|Y_13|, |N_13|) and how often:', sorted(n13.items()))
