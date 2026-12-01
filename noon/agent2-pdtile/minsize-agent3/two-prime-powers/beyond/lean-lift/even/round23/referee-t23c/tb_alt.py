# Referee copy B: the rule "(a,b,c), one odd (c): the smaller of nu(a+c)*2^b and nu(b+c)*2^a": both alternatives, row by row
from math import comb
NU = dict(zip(range(1, 22, 2), [0, 0, 2, 8, 26, 92, 330, 1204, 4448, 16668, 62838]))
B = dict(zip(range(1, 22), [0, 2, 2, 6, 8, 22, 28, 78, 96, 292, 344, 1078, 1260, 4046, 4654, 15218, 17394, 57604, 65526, 219190, 248462]))
rows = []
for a in range(21, 1, -1):
    for b in range(min(a, 21 - a), 1, -1):
        c = 23 - a - b
        if c < 2 or c > b:
            continue
        s = (a, b, c)
        odd = [t for t in s if t % 2]
        if len(odd) != 1:
            continue
        cc = odd[0]
        e1, e2 = [t for t in s if t % 2 == 0]
        alt1 = NU[e1 + cc] * 2 ** e2
        alt2 = NU[e2 + cc] * 2 ** e1
        III = B[a] * B[b] * B[c]
        rows.append((s, (e1 + cc, e2, alt1), (e2 + cc, e1, alt2), III, 240278 + min(alt1, alt2) + III, 240278 + max(alt1, alt2) + III))
print("rows with one odd size and all sizes at least 2:", len(rows))
for r in rows:
    print(r[0], " nu(%d)*2^%d = %d" % r[1], " nu(%d)*2^%d = %d" % r[2], " III", r[3], " total with the smaller", r[4], " with the larger", r[5],
          " EXCEEDS 947100 with the larger" if r[5] > 947100 else "")
print("largest total with the smaller:", max(r[4] for r in rows), "; rows where the two alternatives are equal:", [r[0] for r in rows if r[1][2] == r[2][2]])
