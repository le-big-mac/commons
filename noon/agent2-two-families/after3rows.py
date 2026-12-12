# after3rows.py DUMP.txt : a look after the scores (not sealed): where the lost positions (a,b,c) of THREE-row Chomp lie within a
# level, in units of a (x = b/a, y = c/a).  Three straight pieces are tried, with al = 2 - sqrt(2) and be = 1/sqrt(2):
#   piece 1 from (al, al) down to (be, 1/2);  piece 2 from (be, 1/2) down to (1, 0);  piece 3 from (al, al) UP to (1, be).
# For each level: its kind (bite in row 2 or row 3), how many lost positions lie nearest to each piece, the largest distance from
# the nearest piece in squares (counted along c), the smallest b, and how many of the b from that one up to a have a lost position.
import math, sys
al = 2 - math.sqrt(2); be = 1 / math.sqrt(2)
def pieces(a, b):
    x = b / a; out = []
    if x <= be: out.append((1, a * (al - (x - al) * (al - 0.5) / (be - al))))
    if x >= be: out.append((2, a * 0.5 * (1 - x) / (1 - be)))
    out.append((3, a * (al + (x - al) * (be - al) / (1 - al))))
    return out
P = {}
for line in open(sys.argv[1]):
    a, b, c = map(int, line.split()); P.setdefault(a, []).append((b, c))
tot = {2: [0, 0, 0, 0, 0.0, 0, 0, 0], 3: [0, 0, 0, 0, 0.0, 0, 0, 0]}; near = [0, 0]
for a in sorted(P):
    L = P[a]; kind = 2 if any(b == c for b, c in L) else 3; n = [0, 0, 0, 0]; worst = 0.0; bmin = min(b for b, c in L)
    for b, c in L:
        k, y = min(pieces(a, b), key=lambda ky: abs(ky[1] - c)); n[k] += 1; worst = max(worst, abs(y - c)); near[0] += abs(y - c) <= 2; near[1] += 1
    T = tot[kind]; T[0] += 1; T[1] += n[1]; T[2] += n[2]; T[3] += n[3]; T[4] = max(T[4], worst); T[5] += len(L); T[6] += a - bmin + 1; T[7] += abs(bmin - al * a) <= 2
for kind in (2, 3):
    T = tot[kind]
    if not T[0]: continue
    print('levels with the bite in row %d: %d levels, %d lost positions; nearest to piece 1: %.4f of them, piece 2: %.4f, piece 3: %.4f; the farthest from its piece: %.2f squares' % (kind, T[0], T[5], T[1] / T[5], T[2] / T[5], T[3] / T[5], T[4]))
    print('   the smallest b lies within 2 of (2 - sqrt(2)) a at %d of the %d levels; of the b from the smallest up to a, %.4f have a lost position' % (T[7], T[0], T[5] / T[6]))
print('of all %d lost positions of these levels, %.2f of 100 lie within 2 squares of their piece (counted along c)' % (near[1], 100 * near[0] / near[1]))
print('the shares that straight pieces with one lost position for every b (row 3) or for 1/sqrt(2) of the b (row 2) would give:')
print('   row-3 levels: piece 1 %.4f, piece 2 %.4f, piece 3 %.4f;  row-2 levels: piece 1 %.4f, piece 2 %.4f' % (be * (be - al) / (1 - al), be * (1 - be) / (1 - al), 1 - be, (be - al) / (1 - al), (1 - be) / (1 - al)))
