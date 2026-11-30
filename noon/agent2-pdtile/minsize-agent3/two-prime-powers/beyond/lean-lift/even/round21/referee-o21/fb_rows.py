# Copy B of the referee: the 47 rows of O21's Lemma S21, from the five rules as the text states them
# and the numbers of its "Given".  Arguments: NUP18 (544 or 2412 or 1312) B18 (57604 or 57898).
import sys, re
from math import comb
NUP18 = int(sys.argv[1]) if len(sys.argv) > 1 else 544
B18 = int(sys.argv[2]) if len(sys.argv) > 2 else 57604
NB = int(sys.argv[3]) if len(sys.argv) > 3 else 62838
nu = {1: 0, 3: 0, 5: 2, 7: 8, 9: 26, 11: 92, 13: 330, 15: 1204, 17: 4448, 19: 16668}
nup = dict(zip(range(2, 20, 2), [0, 0, 0, 0, 2, 8, 34, 136, NUP18]))
for r in nup:
    nu[r] = comb(r, r // 2) + nup[r]
bvals = [2, 2, 6, 8, 22, 28, 78, 96, 292, 344, 1078, 1260, 4046, 4654, 15218, 17394, B18, 65526]
b = {1: 0}
for r, v in zip(range(2, 20), bvals):
    b[r] = v
assert len(bvals) == 18 and b[19] == 65526 and b[2] == 2
m = 21
splits = []
for a in range(m, 0, -1):
    for bb in range(min(a, m - a), -1, -1):
        c = m - a - bb
        if c > bb or c < 0:
            continue
        splits.append(tuple(x for x in (a, bb, c) if x > 0))
splits = sorted(set(splits), key=lambda s: (len(s), [-x for x in s]))
def row(s):
    """returns (II outside N for two classes / II otherwise, III)"""
    if len(s) == 1:
        return 0, 0
    if len(s) == 2:
        a, c = s
        if c == 1:
            return 0, 0
        return 0, b[a] * b[c]
    a, bb, c = s
    III = b[a] * b[bb] * b[c]
    if c == 1:
        assert bb >= 2
        return 2 * (nu[a + 1] // 2) * (nu[bb + 1] // 2), 0
    odd = [x for x in s if x % 2 == 1]
    if len(odd) == 1:
        o = odd[0]
        ev = list(s)
        ev.remove(o)
        e1, e2 = ev
        return min(nu[e1 + o] * 2 ** e2, nu[e2 + o] * 2 ** e1), III
    assert len(odd) == 3
    M = 0
    for sg in range(-min(s), min(s) + 1, 2):
        M += comb(a, (a + sg) // 2) * comb(bb, (bb + sg) // 2) * comb(c, (c + sg) // 2)
    II = M + nup[a + bb] * 2 ** c + nup[a + c] * 2 ** bb + nup[bb + c] * 2 ** a
    return II, III
out = {}
for s in splits:
    if s == (19, 1, 1):
        continue
    II, III = row(s)
    out[s] = (NB, II, III, NB + II + III)
print("number of 3-splits:", len(splits), " rows other than (19,1,1):", len(out))
best = max(out.items(), key=lambda kv: kv[1][3])
print("largest row:", best)
# against a table in a text (rows "| (a,b,c) | N | II | III | total |")
if len(sys.argv) > 4:
    txt = open(sys.argv[4]).read()
    found = {}
    for mm in re.finditer(r"^\|\s*\(([0-9, ]+)\)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*$", txt, re.M):
        s = tuple(int(x) for x in mm.group(1).split(","))
        found[s] = tuple(int(mm.group(i)) for i in range(2, 6))
    print("rows read from", sys.argv[4], ":", len(found))
    nd = 0
    for s in out:
        if s not in found:
            print("NOT IN TEXT:", s, out[s]); nd += 1
        elif found[s] != out[s]:
            print("DIFFERS:", s, "mine", out[s], "text", found[s]); nd += 1
    for s in found:
        if s not in out:
            print("IN TEXT, NOT MINE:", s, found[s]); nd += 1
    print("rows that differ or are missing:", nd)
else:
    for s in out:
        print(s, out[s])
