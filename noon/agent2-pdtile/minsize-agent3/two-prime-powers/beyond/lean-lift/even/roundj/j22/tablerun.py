# Check (h): the joined table as a whole against exact counts.  Multisets of twenty-two elements built at random in every row
# (pairs and single elements, few classes modulo 5 and 7), counted over all signings by cnt22.py; each count is held against
# the number of its own row: T22's table for the 46 closed rows, the six row theorems for the others.  Stops loudly on a count
# above its row's number.  This tests the JOIN (row found from the definition, then the row's number), not the proofs.
import re, sys, random, time
import cnt22

EVEN = "/home/agent3/lean/lift-check/even/"
lines = open(EVEN + "round22/t22/result.final.md", encoding="utf-8").read().split("\n")
start = next(i for i, l in enumerate(lines) if l.startswith("**12. Theorem A22 (the table).**"))
bound = {}
for l in lines[start:]:
    if l.startswith("| ("):
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        sp = tuple(int(x) for x in c[0].strip("()").split(","))
        bound[sp] = int(re.findall(r"\d+", c[5].replace("†", ""))[-1])
    elif bound and l.startswith("So **every multiset"):
        break
assert len(bound) == 52
OPEN = {(18, 2, 2): 131498, (14, 4, 4): 131450, (12, 6, 4): 130880, (10, 8, 4): 131154, (10, 6, 6): 131388, (8, 8, 6): 130704}
for sp, v in OPEN.items():
    assert bound[sp] > 131498
    bound[sp] = v
assert max(bound.values()) == 131498

random.seed(2212)
MODS = [945, 2835, 3465, 1215, 1485]
rows = sorted(bound)
seen = {}
t0 = time.time()
n_count = 0
worst = None
limit = float(sys.argv[1]) if len(sys.argv) > 1 else 240.0
k = 0
while time.time() - t0 < limit:
    sp = rows[k % len(rows)]
    k += 1
    n = random.choice(MODS)
    a = 0
    while n % 3 ** (a + 1) == 0:
        a += 1
    if len(sp) == 1:
        j0 = None
    else:
        j0 = random.randint(1, min(2, a))
    m3 = 3 ** a
    rest = n // m3
    primes = [p for p in (5, 7, 11) if rest % p == 0]
    B = []
    base3 = random.randrange(m3)
    def crt(r3, rs):
        for x in range(r3, n, m3):
            if all(x % p == r for p, r in zip(primes, rs)):
                return x
        raise ValueError
    pools = {p: random.sample(range(p), random.choice([1, 2, 3, min(p, 5)])) for p in primes}
    for t, size in enumerate(sp):
        cls = []
        while len(cls) < size:
            if j0 is None:
                r3 = base3
            else:
                low = base3 % 3 ** (j0 - 1)
                digit = (base3 // 3 ** (j0 - 1) + t) % 3
                high = random.choice([0, 1, 2, 4]) if a > j0 else 0
                r3 = (low + digit * 3 ** (j0 - 1) + high * 3 ** j0) % m3
            x = crt(r3, [random.choice(pools[p]) for p in primes])
            cls.append(x)
            if len(cls) < size and random.random() < 0.7:
                cls.append(x)
        B += cls
    fs, lev = cnt22.first_split(B, n)
    assert fs == sp, (fs, sp, B, n)
    r = cnt22.count(B, n)
    n_count += 1
    margin = bound[sp] - r["outside"]
    seen.setdefault(sp, []).append(margin)
    if worst is None or margin < worst[0]:
        worst = (margin, sp, n, sorted(B), r["bad"])
    if margin < 0:
        print("ABOVE ITS ROW'S NUMBER:", sp, n, sorted(B), r["bad"], r["outside"], bound[sp])
        sys.exit(1)
print("multisets counted: %d in %.0f seconds, on the moduli %s; rows met: %d of 52; no count above the number of its row" % (n_count, time.time() - t0, MODS, len(seen)))
print("the least margin met (row's number less the count outside sum 0): %d, in the row %s on Z_%d: %s with %d bad signings" % worst)
print("least margin by row (the six open rows first):")
for sp in list(OPEN) + [s for s in rows if s not in OPEN]:
    if sp in seen:
        print("   %-12s %3d multisets, least margin %6d (the row's number: %d)" % (sp, len(seen[sp]), min(seen[sp]), bound[sp]))
print("tablerun.py: done")
