src = open("fa.py").read()
# the referee's own sharper count: at most one level k > i carries signings, so a class of seven is hosting OR seven
add_fn = r'''
import itertools as _it
from rl import comb_sum as _C
def Lh2(u):
    sevens = [t for t in range(5) if u[t] == 7]
    best = 0
    for asg in _it.product("hs", repeat=len(sevens)):
        role = dict(zip(sevens, asg))
        opts = []
        for t, r in enumerate(u):
            o = []
            if r == 5: o = [("h", 5, 1), ("h", -5, 1)]
            elif r == 7 and role[t] == "h": o = [("h", 5, 3), ("h", -5, 3)]
            elif r == 7: o = [("s", 7, 1), ("s", -7, 1)]
            elif r % 2 == 0: o = [("e", 0, _C(r, 0))]
            opts.append(o)
        tot = 0
        for ch in _it.product(*opts):
            if not any(c[0] == "h" for c in ch): continue
            if sum(c[1] for c in ch) == 0: continue
            p = 1
            for c in ch: p *= c[2]
            tot += p
        best = max(best, tot)
    return best
'''
src = src.replace("six = [(6,4,4,4,4)", add_fn + "\nsix = [(6,4,4,4,4)", 1)
src = src.replace("    # (F.1')\n    for k in range(2, K + 1):\n", "    # (F.1')\n    levels_with = set()\n    for k in range(2, K + 1):\n")
src = src.replace('            cnt("multisets with a signing bad at 5^k m, k > i live")\n', '            cnt("multisets with a signing bad at 5^k m, k > i live")\n            levels_with.add(k)\n')
src = src.replace("    # (F.2)\n", '    if K == 3 and live(U, 5, 2) and live(U, 5, 3): cnt("multisets with two live levels above i")\n    chk("the referee\'s own: at most one level k > i carries a signing", len(levels_with) <= 1, info)\n    # (F.2)\n')
src = src.replace('        if v == bnd and bnd > 0: cnt("(F.4) (ii) Li + Lh MET for %s" % (us,))\n',
 '        if v == bnd and bnd > 0: cnt("(F.4) (ii) Li + Lh MET for %s" % (us,))\n        b2 = Li(us) + Lh2(us)\n        chk("the referee\'s own: |N\' minus E| <= Li + Lh\'", v <= b2, info + (v, b2))\n        if b2 > 0: big("referee\'s own: |N\' minus E| for %s (Li = %d, Lh\' = %d)" % (us, Li(us), Lh2(us)), v)\n        if b2 > 0 and v == Lh2(us): cnt("referee\'s own: Lh\' MET for %s" % (us,))\n')
open("fa.py", "w").write(src)
print("patched", src.count("Lh2"), src.count("levels_with"))
