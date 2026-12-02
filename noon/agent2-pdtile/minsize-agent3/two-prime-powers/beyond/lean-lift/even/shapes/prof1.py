import time, json, random, numpy as np, cProfile, pstats
from fastmulti import Counter
C = Counter(42525); rng = random.Random(1)
B = [rng.randrange(42525) for _ in range(24)]
F43 = json.load(open('../twenty-four/final43.json')); P = [b % 42525 for b in F43['24']['elements']]
for name, X in (('random singles', B), ('planner (18 values)', P)):
    t = time.time(); c = C.count(X); print(name, c, '%.3f s' % (time.time() - t))
cProfile.run('C.count(B)', 'prof.out'); pstats.Stats('prof.out').sort_stats('cumtime').print_stats(12)
