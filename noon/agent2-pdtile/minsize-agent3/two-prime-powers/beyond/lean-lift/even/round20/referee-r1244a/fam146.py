# Referee: the text's built family (built146.py, by its description), counted by my own programs, EXHAUSTIVELY in the residues
# modulo 7 for one choice modulo 5: C = 3 * (T12's twelve) on Z_945 (six pairs), Y = y four times (1 modulo 27),
# Z = z four times (2 modulo 27); y and z both in the class modulo 5 of one pair of C (the choice with the largest count
# on Z_135).  A count depends on the residues modulo 7 only through the partition of the eight units (six pairs, Y, Z)
# into classes modulo 7 ((F1) at level 1 of 7: all seven slices equal), so all set partitions into at most 7 blocks are taken.
# usage: fam146.py PAIR    (PAIR: the element of T12's twelve whose class modulo 5 takes Y and Z: 5 or 29)
import sys, time
import rf_lib as L
import row20
T12D = [5, 22, 26, 27, 29, 38]
pair = int(sys.argv[1])
y5 = (3 * pair) % 5
n = 945
t0 = time.time()
viol = []
hist = {}
best = None
cnt = 0
def rgs(k, mx, cur):
    if len(cur) == k:
        yield list(cur)
        return
    top = max(cur) if cur else -1
    for v in range(min(top + 1, mx - 1) + 1):
        cur.append(v)
        yield from rgs(k, mx, cur)
        cur.pop()
for part in rgs(8, 7, []):
    C = []
    for t, x in enumerate(T12D):
        c = L.crt([(3 * x) % 27, (3 * x) % 5, part[t]], [27, 5, 7])
        C += [c, c]
    Y = [L.crt([1, y5, part[6]], [27, 5, 7])] * 4
    Z = [L.crt([2, y5, part[7]], [27, 5, 7])] * 4
    r = row20.analyse(C, Y, Z, n)
    assert r['ok'] and r['O'] == 146 and r['IIIr'] == 5256, (C, Y, Z, r)
    row20.check(r, 'fam146', n, sorted(C + Y + Z), viol)
    cnt += 1
    hist[r['out']] = hist.get(r['out'], 0) + 1
    if best is None or r['out'] > best[0]['out']:
        best = (r, sorted(C + Y + Z), list(part))
print("Y and Z in the class modulo 5 of the pair 3 *", pair, ": all", cnt, "partitions of the eight units modulo 7 (at most 7 blocks), seconds", round(time.time() - t0),
      "; violations:", len(viol), "; |O*(C)| = 146 and III outside F_0 and N' = 5256 in every one (asserted)")
print("multisets by the number of bad signings outside F_0 (the eight largest values):", dict(sorted(hist.items(), reverse=True)[:8]))
r = best[0]
print("largest:", r['out'], "on Z_945", best[1], "partition", best[2], {k: r[k] for k in ['E', 'N', 'S', 'SuN', 'III', 'IIIr', 'O']})
