# u_l1.py RMAX : U(r) of R's Statement 3 for every odd r from 5 to RMAX, in exact integers, and the checks:
#   U(r) = floor(2^r * sum over the patterns e prime to 3 with need(e) <= r of 2^(1-k) c*_(r-2k+2)),  k = kappa+(e),
#   c*_i = M(i)/2^i for i >= 1 and 1/2 for i <= 0.  Each term 2^r * 2^(1-k) * c*_(r-2k+2) is the integer
#   2^(k-1) * M(r-2k+2) (if r-2k+2 >= 1) or 2^(r-k) (if not; k <= r because need >= kappa+1), which the program asserts.
# Output: one line a size (r, number of patterns, U(r), U(r)/M(r), r*(U(r)/M(r) - 0.190110)), and at the end the checks
#   (a) against R's printed U(5..39) and its counts of patterns (read by this program from R's text, line "U(m) for m = 5, 7");
#   (b) ubar(r) = 0.190110 + 0.85/r >= U(r)/M(r) at every odd r from 201 to RMAX, as an inequality of integers;
#   (c) where U(r)/M(r) falls from r-2 to r, and where D(r) = r*(U(r)/M(r) - 0.190110) falls, exactly.
import sys, time, re
from fractions import Fraction as Fr
from pat_l1 import tally_formula, Mlist

t0 = time.time()
RMAX = int(sys.argv[1])
tal, npairs = tally_formula(lambda q, s: q + 2 * s <= RMAX)
t1 = time.time()
M = Mlist(RMAX + 2)
byneed = {}
for (k, need), c in tal.items():
    byneed.setdefault(need, []).append((k, c))
A = {}           # A[k] = number of patterns with kappa+ = k and need <= r
npat = 0
U = {}
NP = {}
needs = sorted(byneed)
ni = 0
out = open("u_l1-%d.tsv" % RMAX, "w")
out.write("r\tpatterns\tU(r)\tU(r)/M(r)\tr*(U/M-0.190110)\n")
for r in range(5, RMAX + 1, 2):
    while ni < len(needs) and needs[ni] <= r:
        for k, c in byneed[needs[ni]]:
            A[k] = A.get(k, 0) + c
            npat += c
        ni += 1
    tot = 0
    for k, c in A.items():
        i = r - 2 * k + 2
        if i >= 1:
            tot += c * (M[i] << (k - 1))
        else:
            assert k <= r
            tot += c << (r - k)
    U[r] = tot
    NP[r] = npat
    sh = Fr(tot, M[r])
    out.write("%d\t%d\t%d\t%.9f\t%.6f\n" % (r, npat, tot, float(sh), float(r * (sh - Fr(190110, 10 ** 6)))))
out.close()
t2 = time.time()
print("RMAX", RMAX, "pairs (q,s) with patterns:", npairs, "patterns with need <= RMAX:", npat)
print("seconds: count of patterns %.1f, sums %.1f" % (t1 - t0, t2 - t1))

# (a) R's printed numbers
txt = open("/home/agent3/lean/lift-check/even/below/r/result.final.md").read()
line = [l for l in txt.split("\n") if l.startswith("U(m) for m = 5, 7")]
assert len(line) == 1
line = line[0]
mm = re.search(r"exact fractions\): ([0-9, ]+) \(from ([0-9, ]+) patterns\)", line)
RU = [int(x) for x in mm.group(1).split(",")]
RN = [int(x) for x in mm.group(2).split(",")]
rs = list(range(5, 41, 2))
assert len(RU) == len(rs) == len(RN) == 18
okU = sum(1 for r, u in zip(rs, RU) if r <= RMAX and U[r] == u)
okN = sum(1 for r, n in zip(rs, RN) if r <= RMAX and NP[r] == n)
print("(a) R's printed U(5..39): equal in %d of %d; its counts of patterns: equal in %d of %d" % (okU, len(rs), okN, len(rs)))

# (b) ubar
bad = []
least = None
for r in range(201, RMAX + 1, 2):
    lhs = U[r] * r * 10 ** 6
    rhs = (190110 * r + 850000) * M[r]
    if lhs > rhs:
        bad.append(r)
    room = Fr(190110 * r + 850000, r * 10 ** 6) - Fr(U[r], M[r])
    if least is None or room < least[0]:
        least = (room, r)
n201 = len(range(201, RMAX + 1, 2))
print("(b) ubar(r) = 0.190110 + 0.85/r >= U(r)/M(r): fails at %d of the %d odd r from 201 to %d %s" % (len(bad), n201, RMAX, bad[:10]))
if least:
    print("    least room ubar(r) - U(r)/M(r): %.3e at r = %d" % (float(least[0]), least[1]))

# (c) monotony, exactly
rise_share = [r for r in range(7, RMAX + 1, 2) if Fr(U[r], M[r]) > Fr(U[r - 2], M[r - 2])]
W10 = Fr(190110, 10 ** 6)
D = {r: r * (Fr(U[r], M[r]) - W10) for r in range(5, RMAX + 1, 2)}
rise_D = [r for r in range(7, RMAX + 1, 2) if D[r] > D[r - 2]]
print("(c) odd r in 7..%d with U(r)/M(r) > U(r-2)/M(r-2): %d %s" % (RMAX, len(rise_share), rise_share[:30]))
print("    odd r in 7..%d with D(r) > D(r-2), D(r) = r*(U(r)/M(r) - 0.190110): %d %s" % (RMAX, len(rise_D), rise_D[:30]))
for a, b in ((25, 199), (201, RMAX), (25, RMAX)):
    if b >= a and b <= RMAX:
        mx = max((D[r], r) for r in range(a, b + 1, 2))
        mn = min((D[r], r) for r in range(a, b + 1, 2))
        print("    D(r) on odd r in %d..%d: largest %.6f at %d, least %.6f at %d" % (a, b, float(mx[0]), mx[1], float(mn[0]), mn[1]))
for r in (5, 7, 9, 11, 13, 25, 39, 99, 199, 201, 399, 401, 601, 801, 1001, 2001, 3001, 4001, 5001):
    if r <= RMAX:
        print("    r = %d: patterns %d, U/M = %.9f, D = %.6f" % (r, NP[r], float(Fr(U[r], M[r])), float(D[r])))
print("total seconds %.1f" % (time.time() - t0))
