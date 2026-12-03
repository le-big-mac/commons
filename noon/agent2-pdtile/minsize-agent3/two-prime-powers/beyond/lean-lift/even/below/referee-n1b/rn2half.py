# Second look, referee n1b: (1) is any counted list above the bound of Lemma N3 with Q_o/2 in the place of Q_o?
# (every list of the first look's family with two to four cells, every signing, counter 1)
# (2) how many entries of the author's table file stand below the bound that they round (nine decimals, to the nearest)?
import sys, json, time
from fractions import Fraction as F
src = open("rn2cnt.py").read()
exec(src[:src.index("LIMIT = 600.0")])          # the functions of rn2cnt.py only
import rn1lib as L
TAB = {p: L.load(p) for p in (5, 7)}
t0 = time.time()
n = above = 0
worst = {}
for p, d, sizes in ((5, 25, (10, 12, 14, 16, 18, 20)), (7, 49, (14, 16, 18, 20))):
    t = TAB[p]
    w = t["w"]
    for m in sizes:
        for k in (2, 3, 4):
            M = m - 2 * (k - 1)
            for cells in lists_k(p, m, k):
                nd, nb1, nb = count1(d, classes_of(p, d, cells, list(range(k))))
                n += 1
                # (bound' 2^m)^w 2^w = 2^(w(k-1)) max(2^w Qe, Qo / 2^w)   [Q_o/2: its w-th power is Q_o^w / 2^w]
                bw = F(max(t["Qe"][M][0] << w, F(t["Qo"][M][0], 2 ** w))) * 2 ** (w * (k - 1))
                lhs = (nd ** w) << w
                if lhs > bw:
                    above += 1
                    print("ABOVE the halved bound:", p, m, k, cells, nd)
                r = L.root_up(F(lhs) / bw, w, 12) / 10 ** 12 if bw else 0.0
                if r > worst.get((p, k), (0,))[0]:
                    worst[(p, k)] = (r, m, cells, nd)
print("(1) lists with two to four cells counted: %d ; above 2^m 2^-(k-1) max(Q_e(M), Q_o(M)/2): %d ; seconds %.1f" % (n, above, time.time() - t0))
for key in sorted(worst):
    print("    p = %d, k = %d: largest n_d over that number %.6f at m = %d, %s (n_d = %d)" % (key[0], key[1], worst[key][0], worst[key][1], worst[key][2], worst[key][3]))
rows = json.load(open("rn1p2-rows.json"))
tot = below = 0
mx = 0.0
with open("../n1/n1-table-150-1000.tsv") as f:
    f.readline()
    for line in f:
        x = line.rstrip("\n").split("\t")
        m = int(x[0])
        if m < 202:
            continue
        for col, key in ((1, "nu0"), (2, "nus")):
            v = F(int(rows[str(m)][key]), 10 ** 30)
            tot += 1
            if F(x[col]) < v - F(40, 10 ** 30):
                below += 1
                mx = max(mx, float(v - F(x[col])))
print("(2) the table file, columns nu0(m) and nu*(m), even m from 202 to 1000: %d entries, %d below the bound that they round, by at most %.1e" % (tot, below, mx))
