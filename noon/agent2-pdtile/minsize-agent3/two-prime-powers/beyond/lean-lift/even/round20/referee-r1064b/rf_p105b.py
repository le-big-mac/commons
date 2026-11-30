# Referee: the best pair types of the two Z_15 scans with residues modulo 7 given to the single ELEMENTS (so most
# multisets are not made of pairs), on Z_105: every clause of rfan.
# usage: rf_p105b.py split|1244 SECONDS SEED
import sys, time, random, re, ast
import rfcount as rc, rfan
mode = sys.argv[1]; secs = float(sys.argv[2]); rng = random.Random(int(sys.argv[3])); t0 = time.time(); fails = []
src, want = ("o-z15.out", (10, 6, 4)) if mode == "split" else ("o-z15-1244.out", (12, 4, 4))
seeds = []
for line in open(src):
    m = re.match(r"\s+\('(S\+N|S|b1|b2|Wp|W)', '\((\d[^']*)\)'\) (\d+) n = 15 (\[[^\]]*\])", line)
    if m: seeds.append((m.group(1), m.group(2), int(m.group(3)), ast.literal_eval(m.group(4))))
print("seeds from the Z_15 scan:", len(seeds)); sys.stdout.flush()
def crt(pairs):
    x, M = 0, 1
    for r, m in pairs:
        inv = pow(M, -1, m); x = x + M * (((r - x) * inv) % m); M *= m
    return x % M
pats = [[0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6], [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 0, 1, 2, 3], [0, 1, 2, 3, 4, 5, 6] * 2 + [0, 0, 1, 1, 2, 2]]
best = {}; n = 0; notpairs = 0
while time.time() - t0 < secs:
    for kind, st, v15, B15 in seeds:
        if time.time() - t0 > secs: break
        k = rng.random()
        if k < 0.4:
            r7 = rng.choice(pats)[:]; rng.shuffle(r7)
        elif k < 0.7:
            base = rng.choice(pats)[:10]; rng.shuffle(base); r7 = [v for v in base for _ in (0, 1)]
            for _ in range(rng.randint(1, 3)): r7[rng.randrange(20)] = rng.randrange(7)
        else:
            r7 = [rng.randrange(3) for _ in range(20)]
        B = [crt([(b, 15), (r, 7)]) for b, r in zip(B15, r7)]
        if any(B.count(b) % 2 for b in set(B)): notpairs += 1
        r = rfan.analyse(B, 105, want, fails, mode)
        if r["split"] != want: continue
        n += 1
        for q in ("SuN", "S", "Np", "total", "b2", "b1", "Wp", "W", "NA", "NA2", "a"):
            if q in r:
                key = (q, "all")
                if key not in best or r[q] > best[key][0]: best[key] = (r[q], B)
print("mode", mode, "multisets checked:", n, "of them not made of pairs:", notpairs, "seconds %.0f" % (time.time() - t0))
for key in sorted(best): print(" ", key, best[key][0], best[key][1])
print("FAILS:", len(fails))
for f in fails[:20]: print("  FAIL", f)
