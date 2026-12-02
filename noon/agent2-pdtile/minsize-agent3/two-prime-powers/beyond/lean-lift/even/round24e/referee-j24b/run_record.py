# cuts the record multiset from the common brief of round24b and counts it with cnt_ram.py
import re, sys, math
import cnt_ram as C
src = "/home/agent3/lean/lift-check/even/round24b/brief-twenty-four-b-COMMON.md"
t = open(src).read()
i = t.index("Twenty-four from below")
seg = t[i:i+900]
m = re.search(r"for the multiset \[([0-9, ]+)\]", seg)
B = [int(x) for x in m.group(1).split(",")]
mm = re.search(r"on Z_(\d+)", seg)
n = int(mm.group(1))
print("cut from:", src)
print("the sentence there:", seg[:seg.index("(section 43")].replace("\n", " "))
print("modulus", n, C.factor(n), "divisors", len(C.divisors(n)), "elements", len(B))
print("multiset", B)
print("first split by the definition:", C.first_split(B, n))
for j in range(1, 6):
    cls = {}
    for b in B:
        cls.setdefault(b % 3**j, []).append(b)
    print("  classes modulo 3^%d:" % j, sorted((len(v) for v in cls.values()), reverse=True))
t0, z, o, perd = C.count(B, n)
print("RESULT record: bad signings %d of %d; with sum 0: %d; outside sum 0: %d" % (t0, 1 << len(B), z, o))
print("bad at d = 1:", perd[0][1], " C(24,12) =", math.comb(24, 12))
