# Referee n1b, point 1: numbers of Lemma N4 and Proposition N5 by my own program.
import sys, time
from fractions import Fraction as F
import rn1lib as L

t0 = time.time()
for p in (5, 7):
    t = L.load(p)
    w = t["w"]
    print("=== p = %d, w = %d ===" % (p, w))
    # largest S_e, S_o on the table; bound beyond
    Se = {n: L.Se(t, n) for n in t["Ie"]}
    So = {n: L.So(t, n) for n in t["Io"]}
    ne = max(Se, key=lambda n: Se[n])
    no = max(So, key=lambda n: So[n])
    print("largest S_e on even n <= 860: n = %d, value %s ; S_e(2) = %s" % (ne, Se[ne], Se[2]))
    print("largest S_o on odd n <= 859: n = %d, value %s" % (no, So[no]))
    assert ne == 4 and no == 1
    bnd = L.cfrac(860) ** (w - 2) * L.cfrac(1720)
    print("c_860^(w-2) c_1720 < S_e(4):", bnd < Se[4], " and < S_o(1):", bnd < So[1], float(bnd), float(Se[4]))
    assert bnd < Se[4] and bnd < So[1]
    # Lemma N2 (iv) on the table
    for n in Se:
        assert Se[n] <= L.cfrac(n) ** (w - 2) * L.cfrac(2 * n)
    for n in So:
        assert So[n] <= L.cfrac(n) ** (w - 2) * L.cfrac(2 * n) and So[n] <= So[1]
    print("Lemma N2 (iv) asserted at every even n <= 860 and every odd n <= 859")
    # He, Ho, Hoo at their first values
    for s in (2 * w, 2 * w + 2, 2 * w + 4, 2 * w + 8, 100, 200, 400, 860):
        v, lst = t["The"][s]
        print("He(%d) = %s  list %s" % (s, L.show_root(F(v, 2 ** (w * s)), w), sorted(lst)))
    print("He(%d)^w exactly: %s ; S_e(4)^w = %s" % (4 * w, F(t["The"][4 * w][0], 2 ** (w * 4 * w)), Se[4] ** w))
    for s in (w, w + 2, w + 4, 100, 430, 860):
        v, lst = t["Tho"][s]
        print("Ho(%d) = %s  list %s" % (s, L.show_root(F(v, 2 ** (w * s)), w), sorted(lst)))
    for S in (2 * w, 2 * w + 2, 2 * w + 4, 100, 860):
        v, lst = t["Thoo"][S]
        print("Hoo(%d) = %s  split %s" % (S, L.show_root(F(v, 2 ** (w * S)), w), lst))
    # Lemma N4
    main_e, tail_e, main_o, tail_o = L.lemmaN4(t)
    print("Lemma N4: K_e main part %s at s = %d ; part s > 860: %s ; tail below main: %s"
          % (L.show_root(main_e[0], w), main_e[1], L.show_root(tail_e, w), tail_e < main_e[0]))
    print("Lemma N4: K_o main part %s at S = %d ; part S > 860: %s ; tail below main: %s"
          % (L.show_root(main_o[0], w), main_o[1], L.show_root(tail_o, w), tail_o < main_o[0]))
    he, h, Ke, Ko = L.qhats(t)
    print("K_e = %s  K_o = %s" % (L.show_root(Ke, w), L.show_root(Ko, w)))
    # where q_e, q_o rise
    ev = range(2 * p - 2, 1001, 2)
    rise_e = [M for M in ev if M - 2 >= 2 * p - 2 and L.qe_w(t, M) > L.qe_w(t, M - 2)]
    rise_o = [M for M in ev if M - 2 >= 2 * p - 2 and L.qo_w(t, M) > L.qo_w(t, M - 2)]
    print("q_e rises (above its value two sizes earlier) at M =", rise_e)
    print("q_o rises at M =", rise_o)
    for M in (2 * p - 2, 2 * p, 100, 102, 200, 202, 400, 1000):
        print("M = %4d: q_e = %s (s = %s)  q_o = %s (S = %s)" % (
            M, L.show_root(L.qe_w(t, M), w), t["Qe"][M][1], L.show_root(L.qo_w(t, M), w), t["Qo"][M][1]))
    arg_e = sorted(set(t["Qe"][M][1] for M in range(202, 1001, 2)))
    arg_o = sorted(set(t["Qo"][M][1] for M in range(200, 1001, 2)))
    print("the s that gives Q_e(M) on M = 202..1000:", arg_e, "; the S that gives Q_o(M) on 200..1000:", arg_o)
    print("qhat(2p-2) = %s  qhat(102) = %s  qhat_e(102) = %s" % (
        L.show_root(h[2 * p - 2], w), L.show_root(h[102], w), L.show_root(he[102], w)))
    Gs = {5: (1, 5, 9, 13), 7: (1, 7)}[p]
    for m0 in (202, 400, 1002):
        for G in Gs:
            c = L.KpG(t, G, m0, he, h)
            i = max(range(4), key=lambda j: c[j])
            names = ["k=1", "k=2", "k>=3,M>=102", "M<=100"]
            print("K_%d(G=%2d; m0=%4d) = %s  from %-12s | candidates: %s" % (
                p, G, m0, L.show_root(c[i], w), names[i],
                "  ".join("%s=%s" % (names[j], L.show_root(c[j], w, 15)) for j in range(4))))
    sys.stdout.flush()
print("seconds: %.1f" % (time.time() - t0))
