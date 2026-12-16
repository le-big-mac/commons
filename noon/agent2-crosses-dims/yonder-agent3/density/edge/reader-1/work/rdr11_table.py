# Reader, eleventh look, section 1: every entry of the table recounted; the sentences that compare Theorem 11 with
# Theorems 8 and 9; the constant; the figures of section 3; the test boxes as points that fix a polynomial.
# usage: python -I -B rdr11_table.py NOTE MY-POLY.json FIXED-Q-3.poly.json
import sys, re, io, json, itertools
from fractions import Fraction as Fr
note = io.open(sys.argv[1], encoding="utf-8").read()
P = json.load(open(sys.argv[2])); co = {tuple(int(ch) for ch in k): Fr(v) for k, v in P["coefficients"].items()}
c0 = co[()]
assert co[(0, 1, 2)] == Fr(1, 7) and all(co[k] == 0 for k in co if 1 <= len(k) <= 2)
fl = lambda q: q.numerator // q.denominator
cut = lambda q, k: "%d.%0*d" % (fl(q), k, (q.numerator * 10 ** k // q.denominator) % 10 ** k)
up4 = Fr(-((-c0 * 10000).numerator // (c0 * 10000).denominator), 10000)
print("the constant: %s...; rounded up to four places: %s; numerator of %d digits, denominator of %d digits" % (cut(c0, 12), cut(up4, 4), len(str(c0.numerator)), len(str(c0.denominator))))
Q = json.load(open(sys.argv[3])); q3 = {tuple(int(ch) for ch in k): Fr(v) for k, v in Q["coefficients"].items()}
def thm9(m):
    n = m - 10; return sum(v * n ** len(k) for k, v in q3.items())
def thm11(box): return Fr(box[0] * box[1] * box[2], 7) + c0
def tiling(m):
    cnt = [sum(1 for x in range(m) if x % 7 == r) for r in range(7)]
    return max(sum(cnt[rx] * cnt[ry] * cnt[(5 * ((s - rx - 2 * ry) % 7)) % 7] for rx in range(7) for ry in range(7)) for s in range(7))
for m in range(4, 15):
    assert tiling(m) == max(sum(1 for c in itertools.product(range(m), repeat=3) if (c[0] + 2 * c[1] + 3 * c[2]) % 7 == s) for s in range(7))
rows = [l for l in note.splitlines() if re.match(r"\| \d+ \| \d+\.\d\d \|", l)]
bad = 0; n = 0
for l in rows:
    c = [x.strip().strip("*") for x in l.strip().strip("|").split("|")]
    m = int(c[0])
    want = ["%d" % m, "%.2f" % (m ** 3 / 7), "%d" % tiling(m), ("%d" % fl(thm9(m))) if m >= 11 else "-", "%d" % fl(Fr(m ** 3, 7) + 268), "%d" % fl(thm11((m, m, m)))]
    marks = ["column %d: the note has %s, the reader %s" % (j + 1, a, b) for j, (a, b) in enumerate(zip(c, want)) if a != b]
    n += len(want); bad += len(marks)
    print("side %3d: %s   %s" % (m, " | ".join(want), "the same in every column" if not marks else "; ".join(marks)))
print("entries held against the reader's: %d; different: %d" % (n, bad))
print("Theorem 9 at the side 10, by the remark after Lemma 2 of the sixth addendum (not in the table): %d" % fl(thm9(10)))
# the sentences on cubes
d = {m: fl(thm9(m)) - fl(thm11((m, m, m))) for m in range(11, 5001)}
print("Theorem 9's whole number less Theorem 11's, sides 11 to 20: %s" % [d[m] for m in range(11, 21)])
print("    smaller by 1 at 11 to 14: %s; the same at 15 to 17: %s; Theorem 11 the smaller at every side from 18 to 5000: %s; the least side from which Theorem 9's fraction is above Theorem 11's by 1 or more: %d" % (
    all(d[m] == -1 for m in range(11, 15)), all(d[m] == 0 for m in range(15, 18)), all(d[m] > 0 for m in range(18, 5001)), min(m for m in range(11, 5001) if thm9(m) - thm11((m, m, m)) >= 1)))
print("    Theorem 8's whole number less Theorem 11's: %s at every side from 10 to 5000" % sorted(set(fl(Fr(m ** 3, 7) + 268) - fl(thm11((m, m, m))) for m in range(10, 5001))))
# section 3's three sums
for box in ((10, 10, 10), (10, 11, 13), (12, 14, 11)):
    v = thm11(box); print("box %s: the polynomial's value %s; to the nearest at six places %.6f; so at most %d" % ("x".join(map(str, box)), cut(v, 9), float(v), fl(v)))
# the reader's test boxes as points
pts = [(10, 10, 10), (10, 11, 13), (12, 14, 11), (10, 10, 24), (13, 10, 11), (11, 23, 10), (16, 12, 13), (11, 11, 11), (10, 14, 10), (15, 10, 12), (12, 10, 10), (10, 12, 16), (14, 14, 14)]
keys = [(0, 1, 2), (0, 1), (0, 2), (1, 2), (0,), (1,), (2,), ()]
Mx = [[Fr(1) * (b[0] if 0 in k else 1) * (b[1] if 1 in k else 1) * (b[2] if 2 in k else 1) for k in keys] for b in pts]
rank = 0; rowsM = [r[:] for r in Mx]
for col in range(8):
    piv = next((r for r in range(rank, len(rowsM)) if rowsM[r][col] != 0), None)
    if piv is None: continue
    rowsM[rank], rowsM[piv] = rowsM[piv], rowsM[rank]
    for r in range(len(rowsM)):
        if r != rank and rowsM[r][col] != 0:
            f = rowsM[r][col] / rowsM[rank][col]; rowsM[r] = [x - f * y for x, y in zip(rowsM[r], rowsM[rank])]
    rank += 1
print("the reader's %d test boxes: the rank of the eight products of sides at these points is %d of 8" % (len(pts), rank))
def rk(P_):
    rr = [r[:] for r in [[Fr(1) * (b[0] if 0 in k else 1) * (b[1] if 1 in k else 1) * (b[2] if 2 in k else 1) for k in keys] for b in P_]]; rank_ = 0
    for col in range(8):
        piv = next((r for r in range(rank_, len(rr)) if rr[r][col] != 0), None)
        if piv is None: continue
        rr[rank_], rr[piv] = rr[piv], rr[rank_]
        for r in range(len(rr)):
            if r != rank_ and rr[r][col] != 0:
                f = rr[r][col] / rr[rank_][col]; rr[r] = [x - f * y for x, y in zip(rr[r], rr[rank_])]
        rank_ += 1
    return rank_
print("the author's three test boxes for the theorem's file: rank %d of 8" % rk([(10, 10, 10), (10, 11, 13), (12, 14, 11)]))
