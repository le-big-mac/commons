"""A search for decorations with a large P(E) at d = 15 (on Z_15) or d = 75 (on Z_75): random moves from the planted
decorations and from the best ones met, accepting a move if P(E) does not fall (and sometimes when it falls but stays
positive).  Every decoration evaluated goes through `analyse` of test_w2.py, so all its checks run on it too.
usage: climb.py M SEED SECONDS      (M = 5 or 25)"""
import sys, random, time
from fractions import Fraction as Fr
from test_w2 import analyse, build, even_layers, size, perturb, PLANT15, PLANT75, stats
M, seed, budget = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
rng = random.Random(seed); d = 3 * M; t0 = time.time()
starts = list(PLANT15.values()) if M == 5 else list(PLANT75.values())
if M == 5:
    starts.append({(0, 1): 2, (0, 2): 2, (0, 3): 2, (1, 4): 2, (2, 4): 2})                    # layers (2,2), 1/512 through E0
    starts.append({(0, 1): 1, (0, 2): 2, (0, 3): 2, (0, 4): 2, (1, 1): 1, (2, 1): 1})
else:
    starts.append({(0, 5): 2, (0, 10): 2, (0, 15): 2, (1, 20): 2, (2, 20): 2, (0, 1): 2})
    starts.append({(1, 5): 2, (1, 10): 2, (1, 15): 2, (1, 20): 2, (2, 0): 2})
seen = {}; best = (Fr(0), None); evals = 0; top = []
def val(spec):
    global evals, best
    D = tuple(sorted(build(M, spec)))
    if D not in seen:
        pE, pE0, pE1 = analyse(list(D), 3 * M, d, "climb"); seen[D] = (pE, pE0, pE1); evals += 1
        if pE > best[0]: best = (pE, (D, str(pE0), str(pE1)))
        if pE >= Fr(1, 1024): top.append((pE, D, str(pE0), str(pE1)))
    return seen[D][0]
maxr = 16 if M == 5 else 15
while time.time() - t0 < budget:
    cur = dict(rng.choice(starts)); pc = val(cur) if even_layers(cur) and size(cur) <= maxr else Fr(0)
    sup = sorted(set(y for (t, y) in cur)) + ([0] if M == 5 else [0, 5, 10, 15, 20])
    for step in range(60):
        if time.time() - t0 >= budget: break
        new = perturb(rng, M, cur, rng.choice([1, 1, 2, 3]), support=sup if (M == 25 and rng.random() < 0.8) else None)
        if not even_layers(new) or size(new) > maxr or size(new) < 6: continue
        pn = val(new)
        if pn >= pc or (pn > 0 and rng.random() < 0.15): cur, pc = new, pn
print(f"==== climb on Z_{3 * M}, d = {d}, seed {seed}: {evals} different decorations evaluated in {budget:.0f} seconds, every check of test_w2.py passed on each ====")
print(f"largest P(E): {best[0]} = {float(best[0]):.6f} at {best[1]}")
vals = sorted(set(t[0] for t in top), reverse=True)
print("values of P(E) at or above 1/1024 that were met:", [str(v) for v in vals])
for v in vals[:3]:
    ex = [t for t in top if t[0] == v]
    print(f"  P(E) = {v}: {len(ex)} decorations; with both parts positive: {sum(1 for t in ex if t[2] != '0' and t[3] != '0')}; through E0 only: {sum(1 for t in ex if t[3] == '0')}; through E1 only: {sum(1 for t in ex if t[2] == '0')}; examples: {[ (list(t[1]), t[2], t[3]) for t in ex[:3]]}")
for key in sorted(stats, key=str):
    if isinstance(stats[key], int): print(f"  {key}: {stats[key]}")
