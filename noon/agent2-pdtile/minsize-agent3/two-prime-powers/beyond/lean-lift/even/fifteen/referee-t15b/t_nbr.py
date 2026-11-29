# Neighbours of multisets with 4654: (1) EVERY multiset that differs from the brief's multiset on Z_15015 in the
# residue of one element modulo one prime; (2) random multisets that differ from a multiset with (i) to (vi) in two
# or three such residues (also on moduli with 9, 25, 49).  Every one goes through analyse15 (all assertions).
# usage: t_nbr.py seed seconds out
import sys, time, json, random
import rb
rb.EXTRA = True
seed = int(sys.argv[1]); secs = float(sys.argv[2]); out = sys.argv[3]
rng = random.Random(seed)
BR = [12090, 6930, 8010, 12015, 9156, 8442, 9730, 1008, 8250, 4914, 8160, 9240, 10010, 14805, 12375]
st = {}; st14 = {}; fails = []
hist = {}
t0 = time.time()
n = 15015; f = rb.factor(n); mods = [p ** a for p, a in f]
single = 0
for t in range(15):
    for p, a in f:
        for r in range(p):
            if r == BR[t] % p: continue
            B = list(BR)
            B[t] = rb.crt([r if pp == p else BR[t] % pp for pp, aa in f], mods)
            try:
                c = rb.analyse15(B, n, st, st14, "one residue changed")
                hist[c] = hist.get(c, 0) + 1
            except rb.Fail as e:
                fails.append(str(e))
            single += 1
t1 = time.time()
C = list(range(13)); u1, u2 = 13, 14
hist2 = {}; double = 0
while time.time() - t0 < secs and len(fails) < 50:
    Cs = rng.sample(C, 13); S5 = Cs[:4]; S7 = Cs[4:10]
    cl = {3: [C, [u1], [u2]],
          5: [[t for t in range(15) if t not in S5]] + [[t] for t in S5],
          7: [[t for t in range(15) if t not in S7]] + [[t] for t in S7],
          11: rb.rand_classes(15, [5] + [1] * 10, rng), 13: rb.rand_classes(15, [3] + [1] * 12, rng)}
    nn = rng.choice([15015, 15015, 45045, 75075, 105105])
    B = rb.build(nn, 15, cl, rng)
    B = rb.perturb(B, nn, rng, rng.choice([2, 2, 3]))
    try:
        c = rb.analyse15(B, nn, st, st14, "two or three residues changed")
        hist2[c] = hist2.get(c, 0) + 1
    except rb.Fail as e:
        fails.append(str(e))
    double += 1
res = dict(seed=seed, seconds=round(time.time() - t0, 1), seconds_single=round(t1 - t0, 1), single=single, double=double,
           counts_single=dict(sorted(hist.items(), reverse=True)), counts_double_top=dict(sorted(hist2.items(), reverse=True)[:12]),
           stats15=dict(sorted(st.items())), stats14=dict(sorted(st14.items())), failures=fails[:20], n_failures=len(fails))
json.dump(res, open(out, "w"), indent=1)
print(json.dumps(res))
