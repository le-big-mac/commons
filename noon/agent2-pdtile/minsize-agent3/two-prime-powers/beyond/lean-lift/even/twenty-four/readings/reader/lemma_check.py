# numbers behind the reader's argument on trees with several classes parting at one level, and a check of the heavier counts
import math, json, re, itertools
from tree_dp import E0, E, Z, C0, splits, best
# (1) E0(a,b,c) <= C0(a+b+c), (3) 3E + Z <= C0, for even parts; (2) two odd classes: E0*E0 <= C0(sum)/2
bad1 = bad3 = n1 = 0
for x in range(2, 41, 2):
    for (a, b, c) in splits(x):
        if a % 2 or b % 2 or c % 2: continue
        n1 += 1
        if E0(a, b, c) > C0(x): bad1 += 1
        if c >= 2 and 3 * E(a, b, c) + Z(a, b, c) > C0(x): bad3 += 1
print(f"LEMMA even splits tried {n1}: E0 > C0 in {bad1}; 3E + Z > C0 in {bad3}")
odd = {}
for y in range(3, 38, 2):
    odd[y] = [E0(*sp) for sp in splits(y) if all(t % 2 for t in sp)]
bad2 = n2 = 0
for y1 in odd:
    for y2 in odd:
        if y1 + y2 > 40: continue
        for e1 in odd[y1]:
            for e2 in odd[y2]:
                n2 += 1
                if 2 * e1 * e2 > C0(y1 + y2): bad2 += 1
print(f"LEMMA pairs of odd classes tried {n2}: 2*E0*E0 > C0(sum) in {bad2}")
# the levels of the powers of 3 of the heavier multisets against the formula
rec = json.load(open("/home/agent3/lean/lift-check/even/twenty-four/final24.json"))
r = rec["32"]; n = r["n"]; P = r["pairs"]; x = 7746624
got = {}
for line in open("heavier-reader.out"):
    m = int(re.search(r"m=(\d+)", line).group(1))
    got[m] = eval(line.split("first: ")[1])
for m in sorted(got):
    el = [b for b in P for _ in (0, 1)] + [x] * (m - 32)
    ok = True; parts = []
    j = 1
    while n % 3 ** j == 0:
        q = 3 ** j; cl = {}
        for b in el: cl.setdefault(b % (q // 3), {}).setdefault(b % q, 0); cl[b % (q // 3)][b % q] += 1
        parting = [c for c in cl.values() if len(c) > 1]
        assert len(parting) <= 1
        val = 0
        if parting:
            sp = sorted(parting[0].values(), reverse=True) + [0] * (3 - len(parting[0]))
            val = E(*sp)
            for c in cl.values():
                if len(c) == 1: val *= C0(sum(c.values()))
        parts.append(val)
        if val != got[m].get(q, 0): ok = False
        j += 1
    print(f"HEAVIERCHECK m={m}: sum 0 is C(m, m/2): {got[m][1] == math.comb(m, m // 2)}; the parts at 3, 9, ..., 2187 by the formula {parts}: equal to the count's: {ok}; their sum {sum(parts)}; the one-at-a-time optimum {best((m,))[0]}")
