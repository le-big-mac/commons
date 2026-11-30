"""Role O21.  A directed search inside the one structure that Theorem O leaves between 245720 and 245760: 3-split
(19,1,1), heavy at 5, the classes (13,3,1^5) modulo 7.  Start: the candidate of cand21.py with 245720 (the brief's
multiset with two elements of K put into the class of a single element of 7).  Moves: the residue of one element
modulo 11, 13, 17 or 19 copied from another element, drawn at random, or exchanged; at times the same modulo 7 or 5
or 3, refused unless the three structures stay as they are (3: (19,1,1); 5: (17,1^4); 7: (13,3,1^5)).  EXACT counts
(lib19) on Z_4849845; annealing.   usage: srch133.py SEED SECONDS TEMP"""
import sys, time, math, random
import lib19, setm19
SEED, SECS, TEMP = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]); rng = random.Random(SEED); t0 = time.time()
L = 4849845
START = [166335, 553770, 1708245, 2066064, 2294580, 2321550, 2325750, 2339337, 2545725, 2589795, 2605845, 2722720, 2802660, 2858856, 3061065, 3174930, 3403400, 3585945, 3682680, 4117113, 4500435]
def setres(B, n, i, q, r):
    m2 = n // q; B[i] = lib19.crt([r % q, B[i] % m2], [q, m2])
def ok(B):
    return lib19.sizes(B, 3) == (19, 1, 1) and lib19.sizes(B, 5) == (17, 1, 1, 1, 1) and lib19.sizes(B, 7) == (13, 3, 1, 1, 1, 1, 1)
assert ok(START)
B = START[:]; cur = lib19.count(B, L); assert cur == 245720; best = (cur, B[:]); evals = 1; seen = {cur: 1}; above = []
while time.time() - t0 < SECS:
    C = B[:]; q = rng.choice([11, 13, 17, 19, 11, 13, 17, 19, 11, 13, 7, 5, 3]); i = rng.randrange(21); r = rng.random()
    if r < 0.45: setres(C, L, i, q, C[rng.randrange(21)] % q)
    elif r < 0.6: setres(C, L, i, q, rng.randrange(q))
    else:
        j = rng.randrange(21); a, b = C[i] % q, C[j] % q; setres(C, L, i, q, b); setres(C, L, j, q, a)
    if sorted(C) == sorted(B) or not ok(C): continue
    c = lib19.count(C, L); evals += 1; seen[c] = seen.get(c, 0) + 1
    if c > 245720: above.append((c, sorted(C))); print('%d s: ABOVE 245720: %d: %s' % (time.time() - t0, c, sorted(C)), flush=True)
    assert c <= 245760, ('Theorem O', C, c)
    if c >= cur or rng.random() < math.exp((c - cur) / TEMP):
        B, cur = C, c
        if cur > best[0]: best = (cur, B[:])
print('seed %d: exact counts %d in %d s, all with 3-split (19,1,1), (17,1^4) modulo 5 and (13,3,1^5) modulo 7 on Z_%d; asserted in each: count <= 245760' % (SEED, evals, time.time() - t0, L))
print('the largest count met: %d; counts above 245720: %d; the twelve largest counts met (count: times): %s' % (best[0], len(above), sorted(seen.items(), key=lambda kv: -kv[0])[:12]))
