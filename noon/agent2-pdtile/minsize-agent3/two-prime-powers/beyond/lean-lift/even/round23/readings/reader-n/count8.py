# exact count, from the definition (rncount), of a lift of the box's multiset to Z_(8L), L = 4849845
# usage: count8.py CHI TAU UPS   (each a comma list of element indices of the box's list, 0-based)
import re, sys
import rncount as rc
SEC = "/home/agent3/pq2/rule-drafts/round-sec38/section-38.as-built.md.txt"
txt = open(SEC).read()
Ls = [[int(x) for x in m.group(1).split(",")] for m in re.finditer(r"\[([0-9, ]+)\]", txt)]
box = [l for l in Ls if len(l) == 23 and max(l) > 19399380][0]
L = 4849845
sets = [set(int(x) for x in a.split(",")) if a != "-" else set() for a in sys.argv[1:4]]
B8 = []
for j, b in enumerate(box):
    r8 = (j in sets[0]) + 2 * (j in sets[1]) + 4 * (j in sets[2])
    x = b % L
    while x % 8 != r8:
        x += L
    B8.append(x)
print("box element j, residue modulo 8:", [x % 8 for x in B8])
print("the multiset on Z_%d, sorted: %s" % (8 * L, sorted(B8)))
assert sorted(x % L for x in B8) == sorted(b % L for b in box)
for mod in (8 * L, 4 * L, 2 * L, L):
    total, by_least, by_d, least, _ = rc.count([x % mod for x in B8], mod)
    print(f"on Z_{mod} = {rc.factorize(mod)}: {total} bad signings of {1 << len(B8)}")
    print("   by least divisor:", ", ".join(f"{v} at {d}" for d, v in sorted(by_least.items())), "; sum", sum(by_least.values()))
