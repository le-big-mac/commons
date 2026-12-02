# Referee u22b: the author's named multisets (read from a COPY of the lines of named-4.out) counted by my own counter uc.py.
import sys, re, ast, time, random
import uc
t0 = time.time()
# non-vacuity of the self-test: how many bad signings were compared
rnd = random.Random(1); tot = 0; cases = 0
for trial in range(60):
    n = rnd.choice([35, 55, 77, 175, 245, 385, 275, 65, 91, 25, 49, 125])
    m = rnd.choice([8, 10, 11, 12])
    ds = uc.divisors(n)
    A = sorted(rnd.choice([rnd.randrange(n), rnd.choice(ds) * rnd.randrange(n) % n]) for _ in range(m))
    bs = uc.bad_sets(A, n)
    k = sum(len(v) for v in bs.values())
    tot += k; cases += (k > 0)
print("self-test multisets with at least one bad signing outside sum 0:", cases, "; bad (signing, divisor) pairs compared:", tot)
lines = [l for l in open(sys.argv[1]) if ": A = [" in l]
bad = 0
for l in lines:
    name = l.split(": A = [")[0]
    A = ast.literal_eval("[" + l.split(": A = [")[1].split("]")[0] + "]")
    n = int(re.search(r"on Z_(\d+):", l).group(1))
    g = re.search(r"\|N'\| = (\d+), \|Exc\| = (\d+), \|A\(A\)\| = (\d+), bad at a power of 5: (\d+), at a power of 7: (\d+), list at 5: (.*)$", l.strip())
    want = tuple(int(g.group(i)) for i in range(1, 6))
    s = uc.summary(A, n)
    got = (s["nprime"], s["exc"], s["aA"], s["p5"], s["p7"])
    ok = (got == want) and (str(s["list5"]) == g.group(6))
    bad += (not ok)
    print(("EQUAL " if ok else "DIFFERENT ") + name + " | mine: |N'| = %d, |Exc| = %d, |A(A)| = %d, P5 = %d, P7 = %d, list %s, level %s | pairs (minimal divisors, |sum|): %s | largest |M| %d" % (got + (s["list5"], s["level5"], sorted(s["pairs"].items()), s["maxmin"])))
print("named multisets counted:", len(lines), "; different from the author's line:", bad, "; %.0f s" % (time.time() - t0))
