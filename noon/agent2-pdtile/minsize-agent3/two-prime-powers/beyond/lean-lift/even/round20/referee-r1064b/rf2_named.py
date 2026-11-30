# Second look: the multisets named in the revised text, counted with my own counter.
import numpy as np
import rfcount as rc, rfan
fails = []
named = [
 ("first referee, change 1, Z_1215", [0, 0, 245, 245, 245, 245, 297, 297, 325, 325, 504, 504, 730, 730, 738, 738, 756, 756, 1135, 1135], 1215),
 ("first referee, E1, Z_27", [0, 0, 0, 0, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 6, 6, 10, 10, 19, 19], 27),
 ("the multiset of the referee of the text on (8,8,4), Z_14175", [656, 656, 777, 777, 1061, 1061, 7321, 7321, 7503, 7503, 7779, 7779, 8100, 8100, 9076, 9076, 9327, 9327, 9616, 9616], 14175),
]
for name, B, n in named:
    r = rfan.analyse(B, n, (10, 6, 4), fails, name)
    total, bs = rc.count_total(B, n)
    j0 = r["j0"]; s = rc.subset_sum(20, range(20)); III = np.zeros(1 << 20, dtype=bool)
    for d, b in bs.items():
        if rc.v3(d) > j0: III |= b
    print(name, ": total", r["total"], "split", r["split"], "E", r["E"], "III \\ F_0", int((III & (s != 0)).sum()), "III°", r["IIIo"], "S'", r["S"], "N'", r["Np"], "outside F_0", r["out"], "heavy", r["heavy"], flush=True)
# eighteen elements: the brief's multiset without two elements of its class of four (the author's largest for Remark E4)
def iiio(B, n):
    j0, cl = rc.split3(B)
    bs = rc.bad_sets(B, n); N = 1 << len(B)
    s = rc.subset_sum(len(B), range(len(B)))
    III = np.zeros(N, dtype=bool); Nn = np.zeros(N, dtype=bool)
    for d, b in bs.items():
        v = rc.v3(d)
        if v > j0: III |= b
        elif v == 0 and d > 1: Nn |= b
    return int((III & (s != 0) & ~Nn).sum()), tuple(len(c) for c in cl)
B18 = [571, 571, 777, 777, 822, 822, 1061, 1061, 1111, 1111, 1651, 1651, 1833, 1833, 2109, 2109, 2430, 2430]
print("eighteen elements on Z_2835 (Remark E4):", iiio(B18, 2835))
print("FAILS:", fails)
