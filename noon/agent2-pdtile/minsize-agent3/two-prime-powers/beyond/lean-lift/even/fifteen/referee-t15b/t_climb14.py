# Fourteen elements: hill-climbing on |N'(D)| (the signings bad at some e prime to 3, sum not 0), every multiset
# met going through analyse14 (all assertions of Lemma C14).   usage: t_climb14.py seed seconds out
import sys, time, json, random
import rb
seed = int(sys.argv[1]); secs = float(sys.argv[2]); out = sys.argv[3]
rng = random.Random(seed)
L5 = [[10,1,1,1,1],[4,4,2,2,2],[6,2,2,2,2],[9,2,1,1,1],[14],[3,3,3,3,2],[8,2,2,1,1],[5,5,2,1,1],[6,5,1,1,1]]
L7 = [[8,1,1,1,1,1,1],[5,4,1,1,1,1,1],[6,3,1,1,1,1,1],[4,3,3,1,1,1,1],[2]*7,[14],[4,4,2,1,1,1,1]]
L11 = [[4]+[1]*10,[3,2]+[1]*9,[14]]
L13 = [[2]+[1]*12,[14]]
LL = {5: L5, 7: L7, 11: L11, 13: L13}
MODS = [35, 175, 245, 385, 875, 1225, 5005, 5005, 55, 77, 275, 539, 25025, 455, 65, 91]
def start(rng):
    n = rng.choice(MODS)
    cl = {p: (rb.rand_classes(14, rng.choice(LL[p]), rng) if rng.random() < 0.8 else None) for p, _ in rb.factor(n)}
    return rb.build(n, 14, cl, rng), n
def move(B, n, rng):
    f = rb.factor(n); mods = [p ** a for p, a in f]
    B = list(B); t = rng.randrange(14)
    p, a = rng.choice(f); q = p ** a
    r = rng.random()
    if r < 0.5: new = B[rng.randrange(14)] % q
    elif r < 0.8 and a > 1: new = (B[t] % q + rng.randrange(1, p) * p ** rng.randrange(a)) % q
    else: new = rng.randrange(q)
    B[t] = rb.crt([new if pp == p else B[t] % (pp ** aa) for pp, aa in f], mods)
    return B
st = {}; fails = []; t0 = time.time(); evals = 0; climbs = 0; ends = {}; best = (0, None)
def val(B, n):
    global evals
    evals += 1
    try:
        r = rb.analyse14(B, n, st)
    except rb.Fail as e:
        fails.append(str(e)); return -1, (0, 0, 0)
    return int(r["Np"].sum()), (r["n5"], r["n7"], r["n11"])
while time.time() - t0 < secs and len(fails) < 50:
    B, n = start(rng)
    c, pc = val(B, n); stale = 0
    while stale < 150 and time.time() - t0 < secs:
        B2 = move(B, n, rng)
        c2, pc2 = val(B2, n)
        if c2 >= c:
            stale = 0 if c2 > c else stale + 1
            B, c, pc = B2, c2, pc2
        else:
            stale += 1
    climbs += 1
    key = "%d %s" % (c, pc)
    ends[key] = ends.get(key, 0) + 1
    if c > best[0]: best = (c, [B, n, pc])
res = dict(seed=seed, seconds=round(time.time() - t0, 1), evaluations=evals, climbs=climbs, best=best,
           ends=dict(sorted(ends.items(), key=lambda kv: -int(kv[0].split()[0]))[:15]), stats=dict(sorted(st.items())), failures=fails[:20], n_failures=len(fails))
json.dump(res, open(out, "w"), indent=1)
print(json.dumps(res))
