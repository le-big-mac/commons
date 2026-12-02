# Referee (second look): the steps of Statement 1R (refcase2.steps) on built pairs of sub-case (iii) with (6,2,2) twice.
import time
from refcase2 import steps
from refbuilt_tools import crt
t0 = time.time(); st = {}
P = {"b10": (1215, [0,0,810,810,405,405,730,730,245,245], [0,0,981,981,747,747,3,3,249,249]),
     "b11": (1215, [0,0,810,810,405,405,730,730,245,245], [0,0,495,495,990,990,975,975,735,735]),
     "b12": (1215, [0,0,810,810,405,891,730,1,245,731], [0,0,981,981,747,747,3,3,249,249]),
     "b5": (405, [0,0,165,165,330,330,325,325,245,245], [0,0,171,171,342,342,3,3,249,249]),
     "the coordinator's two classes": (8505, [54,54,3429,3429,4620,4620,6318,6318,6567,6567], [1468,1468,1540,1540,3322,3322,4636,4636,4861,4861])}
X243 = [0,0,81,81,162,162,1,1,2,2]; Y243 = [0,0,9,9,18,18,3,3,6,6]; Y5 = [0,0,1,1,2,2,3,3,4,4]; Z0 = [0]*10
def xres(single, swap):
    r = [0]*6; r[single] = 1
    return r + [0, 1] + ([1, 0] if swap else [0, 1])
plan = [(7, 5, False), (11, 0, True), (13, 4, False), (17, 1, True), (19, 3, False), (23, 2, True), (29, 2, False), (31, 3, True)]
for k in (1, 2, 4, 8):
    pl = plan[:k]; mods = [243, 5] + [p for p, _, _ in pl]; n = 1
    for m in mods: n *= m
    P[f"r{k}"] = (n, [crt([c[i] for c in [X243, Z0] + [xres(s, sw) for _, s, sw in pl]], mods) for i in range(10)],
                  [crt([c[i] for c in [Y243, Y5] + [Z0 for _ in pl]], mods) for i in range(10)])
# the two classes of ten of the multiset with 3185244 on Z_467775
B = [x for x in [101090, 103600, 112029, 122526, 141185, 186627, 193428, 207280, 382645, 404605, 411175, 466101] for _ in (0, 1)]
cl = {}
for b in B: cl.setdefault(b % 3, []).append(b)
big = [c for c in cl.values() if len(c) == 10]
P["the two classes of ten of the multiset with 3185244"] = (467775, big[0], big[1])
for name, (n, X, Y) in P.items():
    before = dict(st); r = steps(X, Y, n, st)
    which = [k for k in st if "largest" not in k and st[k] != before.get(k, 0)]
    print(f"{name}: Z_{n}: |Pi| = {r['tot']}; case {r['case']}; sub-case of (R3): {which}; partners of each signing of N'(Y) in step (b): {r.get('partners_b')}; every assertion of the steps held [{time.time()-t0:.0f} s]", flush=True)
