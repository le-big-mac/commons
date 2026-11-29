import sys, time, random; sys.path.insert(0, '/home/agent3/lean/lift-check/even/nine/referee-n2')
from chk import *
from gen import *
seed = int(sys.argv[1]); secs = float(sys.argv[2]); cap = int(sys.argv[3])
rng = random.Random(seed); t0 = time.time()
stats = new_stats(); bymod = Counter(); bytag = Counter()
pend = defaultdict(list)
def flush(n):
    Bs = pend.pop(n)
    run_chunk(np.array(Bs), n, stats)
while time.time()-t0 < secs:
    B, n, tag = gen(rng, cap)
    bymod[n] += 1; bytag[tag.split('+')[0] + ('+prime' if '+' in tag else '')] += 1
    pend[n].append(B)
    if len(pend[n]) >= max(1, 250000//n): flush(n)
for n in list(pend): flush(n)
report(stats, 'generated multisets, seed %d, moduli up to %d, %d s' % (seed, cap, time.time()-t0))
print('by modulus:', sorted(bymod.items()))
print('by kind of generation:', sorted(bytag.items()))
print('no assertion failed')
