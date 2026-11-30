# Referee: the best pair types of the Z_15 scan (by S'+N' and by S', for each heavy list), with structures of 7 laid over them
# (ten pairs; (4,4,4,2,2,2,2), (6,4,2,2,2,2,2), (8,2^6) or random modulo 7), on Z_105: the clauses of rfan and the largest |S' u N'|.
import sys, time, random, re, ast
import rfcount as rc, rfan
secs = float(sys.argv[1]); rng = random.Random(int(sys.argv[2])); t0 = time.time(); fails = []
seeds = []
for line in open("o-z15.out"):
    m = re.match(r"\s+\('(S\+N|S)', '\((\d[^']*)\)'\) (\d+) n = 15 (\[[^\]]*\])", line)
    if m: seeds.append((m.group(1), m.group(2), int(m.group(3)), ast.literal_eval(m.group(4))))
print("seeds from the Z_15 scan:", len(seeds)); sys.stdout.flush()
def crt(pairs):
    x, M = 0, 1
    for r, m in pairs:
        inv = pow(M, -1, m); x = x + M * (((r - x) * inv) % m); M *= m
    return x % M
pats = [[0, 0, 1, 1, 2, 2, 3, 4, 5, 6], [0, 0, 0, 1, 1, 2, 3, 4, 5, 6], [0, 0, 0, 0, 1, 2, 3, 4, 5, 6], [0, 1, 2, 3, 4, 5, 6, 0, 1, 2]]
best = {}; n = 0
while time.time() - t0 < secs:
    for kind, st, v15, B15 in seeds:
        if time.time() - t0 > secs: break
        P = B15[::2]
        assert sorted(P + P) == sorted(B15)
        r7 = rng.choice(pats)[:] if rng.random() < 0.85 else [rng.randrange(7) for _ in range(10)]
        rng.shuffle(r7)
        B = [crt([(b, 15), (r, 7)]) for b, r in zip(P, r7) for _ in (0, 1)]
        r = rfan.analyse(B, 105, (10, 6, 4), fails, "p105")
        n += 1
        for q in ("SuN", "S", "Np", "total", "b2", "b1", "Wp"):
            key = (q, st)
            if key not in best or r[q] > best[key][0]: best[key] = (r[q], B)
            key = (q, "all")
            if key not in best or r[q] > best[key][0]: best[key] = (r[q], B)
print("multisets checked:", n, "seconds %.0f" % (time.time() - t0))
for key in sorted(best):
    if key[0] in ("SuN", "S") or key[1] == "all": print(" ", key, best[key][0], best[key][1])
print("FAILS:", len(fails))
for f in fails[:20]: print("  FAIL", f)
