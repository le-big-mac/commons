# totals over my runs; two small numbers for the report
import re, ast
from math import comb
from fractions import Fraction as Fr
tot = {}
def add(d):
    for k, v in d.items():
        tot[k] = tot.get(k, 0) + v
for f in ("count-even.out", "count-18.out", "count-odd.out", "count-second.out"):
    t = open(f).read()
    part = t.split("--- tallies")[1].split("--- largest")[0]
    d = {k: int(v) for k, v in re.findall(r"^\s+(\S+)\s+(\d+)\s*$", part, re.M)}
    mt = re.search(r"total (\d+), with N' nonempty (\d+)", t)
    d["multisets"] = int(mt.group(1)); d["with_Np"] = int(mt.group(2))
    add(d)
t = open("cut.out").read()
d = ast.literal_eval(re.search(r"tallies: (\{.*\})", t).group(1))
fam = ast.literal_eval(re.search(r"families: (\{.*\})", t).group(1))
d["multisets"] = sum(v[0] for v in fam.values()); d["with_Np"] = sum(v[1] for v in fam.values())
print("cut.out:", d["multisets"], d["with_Np"])
add(d)
print("TOTAL over count-even, count-18, count-odd, count-second, cut:")
for k in tot: print("  ", k, tot[k])
hs = [h for h in range(1, 25) if 28872 * 10**6 < 9271 * Fr(comb(h, h // 2), 2**h) * 2**24]
print("largest h with 28872 < 0.009271 c_h 2^24:", max(hs))
for m in range(26, 39, 2):
    fl = 46355 * 2**m // 10**7
    ev = fl - (fl % 2)
    assert ev == 2 * (46355 * 2**(m - 1) // 10**7)
    print(m, fl, "largest even number below the bound:", ev, " share of C(m,m/2): %.5f" % (ev / comb(m, m // 2)))
print("0.9*0.009271 =", 0.9 * 0.009271, " 0.008301/0.009271 = %.4f" % (0.008301 / 0.009271), " 0.0083312988/0.009271 = %.4f" % (0.0083312988 / 0.009271), "36881/4194304/0.009271 = %.4f" % (36881 / 4194304 / 0.009271))
print("1.0088354247-1 over 0.009271 = %.4f" % (0.0088354247 / 0.009271))
print("0.79/0.8 below 1:", 0.79 / 0.8, " 0.1640625 against 0.9*0.182174603146 =", 0.9 * 0.182174603146, "; 0.1652832031/0.182174603146 = %.4f" % (0.1652832031 / 0.182174603146))
