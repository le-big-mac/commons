# Referee, for the item "under (4,4,4,4,4) at 5 a multiset of the row with |O*(C)| = 146 has at most 33952":
# C = 3 * T12's twelve (classes modulo 5 of sizes 4,2,2,2,2), Y = two pairs, Z = two pairs, laid into the four classes of
# two of C, so that B is (4,4,4,4,4) at 5; Y is 1 and Z is 2 modulo 27.  (1) Z_135: the 6 placements.  (2) Z_945: the same
# with residues modulo 7: random partitions of the ten units (six pairs of C, two of Y, two of Z), SECONDS seconds, and
# the shape (4,4,4,2,2,2,2) at 7 in all its placements that keep ... (random among them).
# ASSERTED: B is (4,4,4,4,4) modulo 5; |O*(C)| = 146; III outside F_0 and N' <= 5216; |S'| <= 224; |N'| <= 2178; out <= 33952.
import sys, time, random, itertools
import rf_lib as L
import row20
T12D = [5, 22, 26, 27, 29, 38]
secs = float(sys.argv[1])
rng = random.Random(7)
twos = [x for x in T12D if sum(1 for z in T12D if (3 * z) % 5 == (3 * x) % 5) == 1]   # the pairs alone in their class modulo 5
assert len(twos) == 4
def build(n, placeY, r7=None):
    qs = [27, 5] + ([7] if r7 else [])
    C = []
    for t, x in enumerate(T12D):
        c = L.crt([(3 * x) % 27, (3 * x) % 5] + ([r7[t]] if r7 else []), qs)
        C += [c, c]
    placeZ = [x for x in twos if x not in placeY]
    Y = []
    for t, x in enumerate(placeY):
        y = L.crt([1, (3 * x) % 5] + ([r7[6 + t]] if r7 else []), qs)
        Y += [y, y]
    Z = []
    for t, x in enumerate(placeZ):
        z = L.crt([2, (3 * x) % 5] + ([r7[8 + t]] if r7 else []), qs)
        Z += [z, z]
    return C, Y, Z
def run(n, C, Y, Z):
    r = row20.analyse(C, Y, Z, n)
    B = C + Y + Z
    assert r['ok'] and sorted(sum(1 for b in B if b % 5 == t) for t in range(5)) == [4] * 5
    assert r['O'] == 146 and r['IIIr'] <= 5216 and r['S'] <= 224 and r['N'] <= 2178 and r['out'] <= 33952, (n, B, r)
    return r
print("Z_135, the 6 placements: (the two pairs of C whose classes take Y) : out, III outside F_0 and N', |S'|, |N'|, |S' u N'|")
for placeY in itertools.combinations(twos, 2):
    C, Y, Z = build(135, list(placeY))
    r = run(135, C, Y, Z)
    print("  ", placeY, ":", r['out'], r['IIIr'], r['S'], r['N'], r['SuN'])
t0 = time.time()
cnt = 0
best = None
mx = {'IIIr': 0, 'S': 0, 'N': 0, 'SuN': 0}
while time.time() - t0 < secs:
    placeY = rng.sample(twos, 2)
    if rng.random() < 0.6:
        # (4,4,4,2,2,2,2) at 7: three blocks of two units and four single units
        units = list(range(10))
        rng.shuffle(units)
        r7 = [0] * 10
        lab = [0, 0, 1, 1, 2, 2, 3, 4, 5, 6]
        for u, l in zip(units, lab):
            r7[u] = l
    else:
        r7 = [rng.randrange(7) for _ in range(10)]
    C, Y, Z = build(945, placeY, r7)
    r = run(945, C, Y, Z)
    cnt += 1
    for k in mx:
        mx[k] = max(mx[k], r[k])
    if best is None or r['out'] > best[0]['out']:
        best = (r, sorted(C + Y + Z))
print("Z_945:", cnt, "multisets in", round(time.time() - t0), "seconds; no assertion failed; largest values met:", mx)
r = best[0]
print("largest out:", r['out'], "on Z_945", best[1], {k: r[k] for k in ['E', 'N', 'S', 'SuN', 'III', 'IIIr', 'O']})
