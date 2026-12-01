# (1) the box of section 37 (twenty-one elements): signings bad at two divisors, by my counter.
# (2) the box of section 38: for a pattern chi with X = 8, the eight signings of A meet chi.A that are not bad at one divisor with their twist.
import re
import numpy as np
import rncount as rc
NOTE = "/home/agent3/pq2/rule/beyond-up-sets.md"
lines = open(NOTE).read().split("\n")
l37 = [l for l in lines if l.startswith("> **Twenty-one elements (roles T21, K21, O21).**")]
assert len(l37) == 1
B21 = [int(x) for x in re.search(r"\[([0-9, ]+)\] on Z_4849845", l37[0]).group(1).split(",")]
assert len(B21) == 21
total, by_least, by_d, least, _ = rc.count(B21, 4849845)
print(f"section 37's box: {len(B21)} elements on Z_4849845: {total} bad signings; sum over the divisors of the signings bad at each: {sum(by_d.values())}; so signings bad at two divisors or more: {sum(by_d.values()) - total} (0 means none)")
print("   bad at d:", by_d)
SEC = "/home/agent3/pq2/rule-drafts/round-sec38/section-38.as-built.md.txt"
txt = open(SEC).read()
Ls = [[int(x) for x in m.group(1).split(",")] for m in re.finditer(r"\[([0-9, ]+)\]", txt)]
box = [l for l in Ls if len(l) == 23 and max(l) > 19399380][0]
L = 4849845
B = [b % L for b in box]
N = 1 << 23
lab = {}
sets = {}
for d in rc.divisors(L):
    s = rc.bad_at(B, d)
    if len(s):
        sets[d] = set(int(x) for x in s)
def D(e):
    return sorted(d for d, s in sets.items() if e in s)
role = {}
for p, name in ((3, "S3"), (5, "S5"), (7, "S7")):
    cl = {}
    for j, b in enumerate(B):
        cl.setdefault(b % p, []).append(j)
    for v in cl.values():
        if len(v) == 1:
            role[v[0]] = name
cl = {}
for j, b in enumerate(B):
    cl.setdefault(b % 11, []).append(j)
for v in cl.values():
    if len(v) == 1:
        role[v[0]] = "R"
yy = [j for j in range(23) if j not in role]
role[yy[0]] = "y"
print("roles of the box's elements:", [role[j] for j in range(23)])
c = (1 << 0) | (1 << 6)
Aall = set().union(*sets.values())
out = []
for e in Aall:
    p = e ^ c
    if p in Aall and not (set(D(e)) & set(D(p))):
        out.append(e)
print(f"chi moves elements 0 ({role[0]}) and 6 ({role[6]}): signings of A meet chi.A without a common divisor: {len(out)}")
def show(e):
    return "".join("-" if (e >> j) & 1 else "+" for j in range(23))
for e in sorted(out):
    print("  ", show(e), "bad at", D(e), "| twist", show(e ^ c), "bad at", D(e ^ c), "| sum", sum(-1 if (e >> j) & 1 else 1 for j in range(23)))
