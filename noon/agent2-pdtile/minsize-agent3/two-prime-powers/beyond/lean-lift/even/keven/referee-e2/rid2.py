# Referee: Lemmas 1 and 2 again, on decorations aimed at having values at the divisors with 9 | d and 3 || d
# (classes 1, 2 built of pairs and of triples x, x + d/3, x + 2d/3; inner part chains and small sets).
import sys, time, random
from collections import Counter
from rk import divisors
from rid import lemma12
seed = int(sys.argv[1]); budget = float(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
st = {"FAIL": [], **{k: 0 for k in ["pairs 9|d", "pairs 9|d with a value", "pairs 3||d", "pairs 3||d with a value", "pairs 3||d, one class empty"]}}
n = 0
inner = [[3, 6], [3, 3, 6, 6], [9, 18], [3, 6, 9, 18], [3, 3, 6, 6, 9, 9, 18, 18], [0], [], [3, 12, 21], [15, 30], [3, 6, 15, 30]]
while time.time() - t0 < budget:
    L = rng.choice([9, 27, 45, 81, 135, 63, 189, 315, 405])
    D = []
    for t in (1, 2):
        if rng.random() < 0.25: continue
        k = rng.random()
        ds = [d for d in divisors(L) if d % 9 == 0]; d = rng.choice(ds)
        x = (t + 3*rng.randrange(L//3)) % L
        if k < 0.35: D += [x, (x + d*rng.randrange(L//d)) % L]
        elif k < 0.7: D += [(x + j*(d//3) + d*rng.randrange(L//d)) % L for j in range(3)]
        elif k < 0.85: D += [(x + j*(d//3)) % L for j in range(3)] + [x, x]
        else: D += [x]
    D += [b % L for b in rng.choice(inner)]
    if rng.random() < 0.3: D += [3*rng.randrange(L//3) for _ in range(rng.randint(1, 3))]
    if 2 <= len(D) <= 14:
        lemma12(D, L, st); n += 1
print("aimed decorations:", n)
for k, v in st.items():
    if k != "FAIL": print(k, ":", v)
print("FAILURES:", len(st["FAIL"]))
for f in st["FAIL"][:10]: print("  ", f)
