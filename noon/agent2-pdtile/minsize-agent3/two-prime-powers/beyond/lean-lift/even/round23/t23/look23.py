"""Role T23.  A look (not a search) around the brief's multiset, outside the kind: the multiset reduced modulo
15015 = 3.5.7.11.13 and lifted to 45045 (9), 75075 (25) or 105105 (49); one or two elements are moved modulo one prime
power (to the residue of another element, or to a random residue), the count is exact (lib23, all divisors), a move is
kept when the count does not fall by more than SLACK.  usage: look23.py SEED SECONDS SLACK.  It reports every count
above 947004, the largest count that the description gives on a modulus built from 3, 5, 7, 11, 13 (942240 + 4764)."""
import sys, time, random
import lib23, desc23
B0 = [60920860, 16166150, 61056996, 93525432, 72645573, 51765714, 95708250, 72722925, 16418535, 42687480, 19702155, 108263265, 18639810, 67301325, 48939345, 76271580, 109783800, 21609000, 109108545, 6933990, 109793970, 81964155, 88174800]
rng = random.Random(int(sys.argv[1])); SECS = float(sys.argv[2]); SLACK = int(sys.argv[3]); t0 = time.time()
def crt2(r, q, rest, n):
    m2 = n // q
    return (r * m2 * pow(m2, -1, q) + rest * q * pow(q, -1, m2)) % n
seen = []; outside = 0; best_out = 0; above = []
while time.time() - t0 < SECS:
    k = rng.choice([1, 3, 5, 7]); n = 15015 * k
    # lift: the residues modulo 15015 of the brief's multiset, the new digit modulo k random or 0
    B = [b % 15015 + 15015 * (rng.randrange(k) if rng.random() < 0.5 else 0) for b in B0]
    cur = lib23.count(B, n); seen.append((cur, n, 'start'))
    pps = [p ** e for p, e in lib23.factor(n).items()]
    for step in range(12):
        if time.time() - t0 > SECS: break
        q = rng.choice(pps); B2 = list(B)
        for _ in range(rng.choice([1, 1, 2])):
            i = rng.randrange(23); j = rng.randrange(23)
            r = B[j] % q if rng.random() < 0.6 else rng.randrange(q)
            B2[i] = crt2(r, q, B2[i] % (n // q), n)
        if B2 == B: continue
        c = lib23.count(B2, n); pr = desc23.predict(B2, n) is not None
        seen.append((c, n, 'in the setting M' if pr else 'outside the setting M'))
        if not pr: outside += 1; best_out = max(best_out, c)
        if c > 947004: above.append((c, n, pr, B2)); print('ABOVE 947004:', c, n, pr, B2, flush=True)
        if c >= cur - SLACK: B, cur = B2, c
print('counts: %d (starts included); of multisets outside the setting M: %d, their largest count %d; counts above 947004: %d; the largest count %s; seconds %.0f' % (len(seen), outside, best_out, len(above), max(seen), time.time() - t0))
print('all counts:', sorted(seen, reverse=True))
