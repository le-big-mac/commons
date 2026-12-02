"""R1266: a walk with SINGLE elements from the row's best structure (second level of 5), exact counts over all 2^24
signings (full24.analyse).  usage: walk24.py SEED MINUTES
Start: the pairs with 492352 on Z_42525.  A step moves ONE element: its second digit modulo 25 (its residue modulo 5
stays), or its residue modulo 7, or both elements of a pair alike; the residues modulo 243 and modulo 5 are never moved, so
the first split, the tree of 3 and the list at 5 stay.  A step is kept if the exact count does not fall."""
import sys, time, random
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round24/plan')
import full24
seed, minutes = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed); t0 = time.time()
N = 42525
def crt2(x, m, r, q): return (x + m * (((r - x) * pow(m, -1, q)) % q)) % (m * q)
START = [6075, 6075, 8025, 8025, 8048, 8048, 13178, 13178, 19929, 19929, 21876, 21876, 23833, 23833, 26004, 26004, 33293, 33293, 33777, 33777, 39853, 39853, 41563, 41563]
def value(B):
    r = full24.analyse(N, B, show=False)
    return r['total'] - r['F0'], (r['T'], r['Sp'], r['W'], r['Np'])
cur = sorted(START); cv, pieces = value(cur); assert cv == 492352, cv
print("walk24, seed %d, Z_%d: start %d outside F_0, pieces (E, S', III outside F_0 and N', N') = %s" % (seed, N, cv, pieces), flush=True)
n_eval = 1; n_kept = 0; best = cv; hist = {}
while time.time() - t0 < minutes * 60:
    B = list(cur); i = rng.randrange(24); x = B[i]; kind = rng.random()
    if kind < 0.45:        # second digit modulo 25
        y = crt2(x % (N // 25), N // 25, (x % 5) + 5 * rng.randrange(5), 25)
    elif kind < 0.9:       # residue modulo 7
        y = crt2(x % (N // 7), N // 7, rng.randrange(7), 7)
    else:                  # both
        y = crt2(x % (N // 25), N // 25, (x % 5) + 5 * rng.randrange(5), 25); y = crt2(y % (N // 7), N // 7, rng.randrange(7), 7)
    if y == x: continue
    assert y % 243 == x % 243 and y % 5 == x % 5
    B[i] = y
    if rng.random() < 0.3:      # move an equal element alike (a pair stays a pair)
        for k in range(24):
            if k != i and cur[k] == x: B[k] = y; break
    v, pc = value(B); n_eval += 1; hist[v] = hist.get(v, 0) + 1
    if v >= cv:
        cur, cv, pieces = sorted(B), v, pc; n_kept += 1
        if v > best:
            best = v; print("   NEW LARGEST %d, pieces %s, at %s" % (v, pc, cur), flush=True)
print("walk24, seed %d: %d exact counts, %d steps kept; largest count %d outside F_0 (the start has 492352); end %s with %d, pieces %s" % (seed, n_eval, n_kept, best, cur, cv, pieces))
print("   counts met (value: how often): " + ", ".join("%d: %d" % kv for kv in sorted(hist.items(), reverse=True)[:12]))
