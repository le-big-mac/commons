"""Referee's counter (refcount.analyse) against the brief's sixteen/recount16.py (count(B, n): cyclotomic polynomials
by integer division), which shares nothing with it; multisets of seventeen elements on small moduli."""
import sys, random, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/sixteen')
import recount16
from refcount import analyse
from rowtest import gen_built, SPLITS, crt
rnd = random.Random(77); t0 = time.time(); k = 0; eq = 0
cases = [([546, 576, 1173, 357, 366, 834, 1293, 405, 864, 876, 879, 1335, 909, 472, 472, 472, 17], 1365)]
splits = [s for s in SPLITS if s != (15, 1, 1)] + [(15, 1, 1)]
while len(cases) < 40:
    s = rnd.choice(splits)
    if s == (15, 1, 1):
        B, n, kind = gen_built(rnd, (13, 3, 1))
    else: B, n, kind = gen_built(rnd, s)
    if n <= 1500 and n > 100: cases.append((B, n))
for B, n in cases:
    if time.time() - t0 > 420: break
    a = analyse(B, n)[0]; b = recount16.count(B, n); k += 1; eq += (a['total'] == b)
    print('Z_%d' % n, B, 'split', a['split'], 'mine', a['total'], 'recount16', b, 'EQUAL' if a['total'] == b else 'DIFFERENT', flush=True)
print(k, 'multisets of seventeen elements; equal:', eq, ' seconds %.0f' % (time.time() - t0))
