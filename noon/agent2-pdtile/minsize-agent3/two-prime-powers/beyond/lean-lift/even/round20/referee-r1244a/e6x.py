# Referee: as e6.py, but EXHAUSTIVE in the residues modulo 7 over one shape: C = 3 * T12's twelve on Z_945, Y = two pairs and
# Z = two pairs in the four classes of two of C modulo 5 (B is (4,4,4,4,4) at 5), and B one full group (4,4,4,2,2,2,2) at 7:
# all partitions of the ten units (six pairs of C, two of Y, two of Z) into three blocks of two units and four single units.
# ASSERTED: |O*(C)| = 146; III outside F_0 and N' <= 5216; |S'| <= 224; |N'| <= 2178; out <= 33952.
# usage: e6x.py A B   (A, B: the two elements of T12's twelve whose classes modulo 5 take the pairs of Y)
import sys, time, itertools
import rf_lib as L
import row20
T12D = [5, 22, 26, 27, 29, 38]
twos = [5, 26, 29, 38]
placeY = [int(sys.argv[1]), int(sys.argv[2])]
placeZ = [x for x in twos if x not in placeY]
qs = [27, 5, 7]
def build(r7):
    C = []
    for t, x in enumerate(T12D):
        c = L.crt([(3 * x) % 27, (3 * x) % 5, r7[t]], qs)
        C += [c, c]
    Y = []
    for t, x in enumerate(placeY):
        y = L.crt([1, (3 * x) % 5, r7[6 + t]], qs)
        Y += [y, y]
    Z = []
    for t, x in enumerate(placeZ):
        z = L.crt([2, (3 * x) % 5, r7[8 + t]], qs)
        Z += [z, z]
    return C, Y, Z
def partitions():
    # three unordered blocks of two units among ten, the rest single
    units = list(range(10))
    for a in itertools.combinations(units, 2):
        rest = [u for u in units if u not in a]
        for b in itertools.combinations(rest, 2):
            if b[0] < a[0]:
                continue
            rest2 = [u for u in rest if u not in b]
            for c in itertools.combinations(rest2, 2):
                if c[0] < b[0]:
                    continue
                r7 = [None] * 10
                for lab, blk in enumerate((a, b, c)):
                    for u in blk:
                        r7[u] = lab
                lab = 3
                for u in units:
                    if r7[u] is None:
                        r7[u] = lab
                        lab += 1
                yield r7
t0 = time.time()
cnt = 0
hist = {}
best = None
mx = {'IIIr': 0, 'S': 0, 'N': 0, 'SuN': 0}
for r7 in partitions():
    C, Y, Z = build(r7)
    r = row20.analyse(C, Y, Z, 945)
    B = C + Y + Z
    assert r['ok'] and sorted(sum(1 for b in B if b % 5 == t) for t in range(5)) == [4] * 5
    assert sorted(sum(1 for b in B if b % 7 == t) for t in range(7)) == [2, 2, 2, 2, 4, 4, 4]
    assert r['O'] == 146 and r['IIIr'] <= 5216 and r['S'] <= 224 and r['N'] <= 2178 and r['out'] <= 33952, (B, r)
    cnt += 1
    hist[r['out']] = hist.get(r['out'], 0) + 1
    for k in mx:
        mx[k] = max(mx[k], r[k])
    if best is None or r['out'] > best[0]['out']:
        best = (r, sorted(B))
print("Y in the classes modulo 5 of the pairs 3 *", placeY, ", Z in those of 3 *", placeZ, ": all", cnt, "partitions of shape (4,4,4,2,2,2,2) at 7, seconds", round(time.time() - t0),
      "; no assertion failed; largest values met:", mx)
print("multisets by the number of bad signings outside F_0 (the six largest values):", dict(sorted(hist.items(), reverse=True)[:6]))
r = best[0]
print("largest out:", r['out'], "on Z_945", best[1], {k: r[k] for k in ['E', 'N', 'S', 'SuN', 'III', 'IIIr', 'O']})
