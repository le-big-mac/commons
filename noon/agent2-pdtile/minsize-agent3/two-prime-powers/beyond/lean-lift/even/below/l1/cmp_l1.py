# cmp_l1.py : (1) U(r) for odd r = 5..45 once more, from a plain listing of the patterns and R's definition with
# fractions and the floor (not from the integer terms of u_l1.py); (2) my numbers against the planner's ulimit.out.
import re
from fractions import Fraction as Fr
from math import comb, floor
from pat_l1 import tally_listing

U = {}
with open("u_l1-10001.tsv") as f:
    next(f)
    for line in f:
        p = line.split("\t")
        U[int(p[0])] = (int(p[2]), p[3])

talL, n = tally_listing(44)          # every pattern with kappa <= 44; need <= r implies kappa <= r - 1
def cstar(i):
    return Fr(comb(i, i // 2), 2 ** i) if i >= 1 else Fr(1, 2)
bad = 0
for r in range(5, 46, 2):
    tot = Fr(0)
    for (k, need), c in talL.items():
        if need <= r:
            tot += c * Fr(2, 2 ** k) * cstar(r - 2 * k + 2)
    val = floor(2 ** r * tot)
    if val != U[r][0] or (2 ** r * tot).denominator != 1:
        bad += 1
print("(1) U(r), r = 5, 7, ..., 45, from the plain listing (%d patterns) with fractions and the floor: %d differences from u_l1-10001.tsv; U(41), U(43), U(45) = %d, %d, %d"
      % (n, bad, U[41][0], U[43][0], U[45][0]))

txt = open("/home/agent3/lean/lift-check/even/below/plan-tail/ulimit.out").read().split("\n")
rows = 0; diff = 0; rowsw = 0; diffw = 0
for line in txt:
    p = line.split()
    if len(p) == 3 and p[0].isdigit():
        r = int(p[0])
        if p[1] != "(weights)":
            rows += 1
            if r in U and "%.7f" % float(Fr(U[r][0], comb(r, r // 2))) != p[1]:
                diff += 1
        if r in U and r >= 101:
            rowsw += 1
            if "%.7f" % float(Fr(U[r][0], comb(r, r // 2))) != p[2]:
                diffw += 1
print("(2) planner's ulimit.out: its exact column (7 places) against mine: %d rows, %d differ; its column by the weights against my exact U(r)/M(r), rows from 101 to 10001: %d rows, %d differ"
      % (rows, diff, rowsw, diffw))
first = [l for l in txt if l.startswith("patterns prime to 3 by kappa+")][0]
pl = [(int(a), int(b)) for a, b in re.findall(r"\((\d+), (\d+)\)", first)]
tal = {}
for (k, need), c in talL.items():
    tal[k] = tal.get(k, 0) + c
mine = [(k, tal[k]) for k in sorted(tal) if k <= max(a for a, b in pl)]
print("    its first weights (kappa+, number): %s; mine up to the same kappa+: %s; equal: %s" % (pl, mine, pl == mine))
