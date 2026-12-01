"""Role O23.  A directed search inside the structure of Lemma C23 (b): 3-split (21,1,1), (19,1^4) modulo 5,
(15,3,1^5) modulo 7 (O21's srch133.py for twenty-three, on a reduced modulus).  Start: the best candidate of
cand23.py reduced modulo 15015 = 3*5*7*11*13.  Moves: modulo 11 or 13 the residue of one element is copied from
another, drawn at random, or two are exchanged; modulo 3, 5 or 7 two residues are exchanged (the class sizes stay).
Exact counts (lib19) on Z_15015; at the end the best multiset is lifted to Z_111546435 with the candidate's residues
modulo 17, 19, 23 and counted there.  ASSERTS in each multiset counted on Z_15015: count <= BOUND, the number of
Theorem O23 (O3) for this structure on that modulus (the primes 17, 19, 23 taken out).
usage: srch153.py SEED SECONDS TEMP"""
import sys, time, math, random
import lib19, setm19, tab23
SEED, SECS, TEMP = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]); rng = random.Random(SEED); t0 = time.time(); M = 23
CAND = [6933990, 16166150, 16418535, 19702155, 21609000, 34575015, 42687480, 48939345, 51765714, 60920860, 61056996, 67301325, 72645573, 72722925, 76271580, 88174800, 93525432, 95708250, 97899360, 108263265, 109108545, 109783800, 109793970]
LBIG = 111546435; L = 15015
# on Z_15015: X + 184756 + 38610 + (3466 + 932) + (2772 + 330 + 92)
BOUND = tab23.X23 + tab23.MAX5 + tab23.PURE7_153 + tab23.MAX11 + tab23.MAX13 + 2772 + tab23.D11 + tab23.D13
def setres(B, n, i, q, r):
    m2 = n // q; B[i] = lib19.crt([r % q, B[i] % m2], [q, m2])
def ok(B):
    return lib19.sizes(B, 3) == (21, 1, 1) and lib19.sizes(B, 5) == (19, 1, 1, 1, 1) and lib19.sizes(B, 7) == (15, 3, 1, 1, 1, 1, 1)
B = [b % L for b in CAND]; assert ok(B); cur = lib19.count(B, L); first = cur; best = (cur, B[:]); evals = 1; met = {cur: 1}
print('start (the candidate reduced modulo %d): %d; the bound of (O3) on this modulus: %d' % (L, cur, BOUND), flush=True)
while time.time() - t0 < SECS:
    C = B[:]; q = rng.choice([11, 13, 11, 13, 11, 3, 5, 7]); i = rng.randrange(M); r = rng.random()
    if q in (3, 5, 7) or r > 0.75:
        j = rng.randrange(M); a, b = C[i] % q, C[j] % q; setres(C, L, i, q, b); setres(C, L, j, q, a)
    elif r < 0.5: setres(C, L, i, q, C[rng.randrange(M)] % q)
    else: setres(C, L, i, q, rng.randrange(q))
    if sorted(C) == sorted(B) or not ok(C): continue
    c = lib19.count(C, L); evals += 1; met[c] = met.get(c, 0) + 1
    assert c <= BOUND, (C, c)
    if c >= cur or rng.random() < math.exp((c - cur) / TEMP):
        B, cur = C, c
        if cur > best[0]: best = (cur, B[:]); print('%d s: %d on Z_%d: %s' % (time.time() - t0, cur, L, sorted(B)), flush=True)
print('seed %d: exact counts %d in %d s, all with 3-split (21,1,1), (19,1^4) modulo 5 and (15,3,1^5) modulo 7 on Z_%d; asserted in each: count <= %d' % (SEED, evals, time.time() - t0, L, BOUND))
print('the largest count met: %d (start %d); the twelve largest counts met (count: times): %s' % (best[0], first, sorted(met.items(), reverse=True)[:12]))
# lift: the best multiset with the candidate's residues modulo 17, 19, 23, element by element in the order of the start
order0 = [b % L for b in CAND]
if best[0] > first:
    # match the elements of the best multiset to the candidate's by their residues modulo 3, 5, 7 where possible is not needed:
    # the moves keep the positions, so position t of best[1] is position t of the candidate
    big = [lib19.crt([best[1][t], CAND[t] % (LBIG // L)], [L, LBIG // L]) for t in range(M)]
    tot, byd = lib19.count(big, LBIG, detail=True)
    print('lifted to Z_%d: %d bad signings: %s; by least divisor: %s' % (LBIG, tot, sorted(big), byd))
    assert tot <= tab23.CASE_O3_153
else: print('nothing above the start: no lift')
