# Referee, part D (1): climbs from random starts (not from the table's system), counted with syscount.bad_count.
# Start: the singles of 3, 5, 7 are twelve different elements; every other prime gets a random set, with probability 0.7 away
# from the singles of 3 and 5.  Then exchanges of one element of one set; an exchange is kept if the count is not lower.
# usage: restart.py ODDBEST.json M SECONDS SEED
import sys, time, random
from syscount import bad_count, load

path, m, secs, seed = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
rng = random.Random(seed)
sets0, table = load(path, m)
P = sorted(sets0)
t0 = time.time()
n = runs = 0
ends = {}
best = 0
while time.time() - t0 < secs:
    d = {3: frozenset(range(0, 2)), 5: frozenset(range(2, 6)), 7: frozenset(range(6, 12))}
    for p in P:
        if p > 7:
            pool = list(range(6, m)) if (p - 1 <= m - 6 and rng.random() < 0.7) else list(range(m))
            d[p] = frozenset(rng.sample(pool, p - 1))
    cc = bad_count(d, m); n += 1
    for step in range(2500):
        if time.time() - t0 > secs:
            break
        p = rng.choice(P)
        cand = [x for x in range(m) if x not in d[p]]
        if not cand:
            continue
        d2 = dict(d)
        d2[p] = (d[p] - {rng.choice(sorted(d[p]))}) | {rng.choice(cand)}
        c2 = bad_count(d2, m); n += 1
        if c2 >= cc:
            d, cc = d2, c2
    runs += 1
    ends[cc] = ends.get(cc, 0) + 1
    if cc > best:
        best = cc
        if cc > table:
            print("ABOVE THE TABLE:", cc, {p: sorted(v) for p, v in d.items()}, flush=True)
print(f"m {m}: table {table}; climbs from random starts {runs}; systems counted {n}; largest end {best}; ends from the top (count: times) {sorted(ends.items(), reverse=True)[:5]}; seconds {round(time.time() - t0)}", flush=True)
