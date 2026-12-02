"""agent3, 1 December 2026.  What the multisets of sections 42 and 43 have on the smaller moduli of the seeded runs (the
primes 11 and 13 left out): each reduced modulo N' and counted by fastmulti (a test modulo a prime) AND by exactmulti.
Writes baselines.json.   usage: baselines.py"""
import json, sys, os, time, collections
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'twenty-four'))
from fastmulti import Counter
from exactmulti import count_multi
F42 = json.load(open('../twenty-four/final24.json')); F43 = json.load(open('../twenty-four/final43.json'))
def el(e): return list(e['elements']) if 'elements' in e else [x for x in e['pairs'] for _ in range(2)]
out = {}
for m, e, N in ((24, F43['24'], 42525), (26, F43['26'], 127575), (28, F42['28'], 127575), (30, F42['30'], 382725), (32, F42['32'], 382725)):
    assert e['n'] % N == 0; B = [b % N for b in el(e)]; C = Counter(N); t = time.time(); c = C.count(B); dt = time.time() - t
    ex = count_multi(sorted(collections.Counter(B).items()), N); ex = ex[0] if isinstance(ex, tuple) else ex
    out[str(m)] = {'N': N, 'count': ex, 'on_full_modulus': e['count'], 'full_modulus': e['n']}
    print('%d elements: on Z_%d %d (fast %d: %s; %.3f s a count); on Z_%d %d; the primes left out give %d' % (m, N, ex, c, 'EQUAL' if c == ex else 'DIFFERENT', dt, e['n'], e['count'], e['count'] - ex), flush=True)
json.dump(out, open('baselines.json', 'w'), indent=1)
