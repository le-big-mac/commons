# Referee n1b: tables of Lemmas N2 to N4 and Proposition N5, from the words of the text.
# Exact integers and fractions only. Written before the author's programs were opened.
import os, pickle
from fractions import Fraction as F
from math import comb

SMAX = 860
MMAX = 1000
HERE = os.path.dirname(os.path.abspath(__file__))


def cfrac(r):
    return F(comb(r, r // 2), 2 ** r)


def iroot_floor(x, w):
    if x < 2:
        return x
    r = 1 << ((x.bit_length() + w - 1) // w)
    while True:
        nr = ((w - 1) * r + x // r ** (w - 1)) // w
        if nr >= r:
            break
        r = nr
    while r ** w > x:
        r -= 1
    while (r + 1) ** w <= x:
        r += 1
    return r


def root_up(fr, w, D=30):
    """smallest integer r with (r/10^D)^w >= fr (fr a nonnegative Fraction)"""
    fr = F(fr)
    num = fr.numerator * 10 ** (D * w)
    den = fr.denominator
    q = -(-num // den)
    r = iroot_floor(q, w)
    if r ** w < q:
        r += 1
    assert r ** w * den >= num and (r == 0 or (r - 1) ** w * den < num)
    return r


def dec(r, D=30, show=12):
    """decimal string of r/10^D rounded UP at `show` decimals"""
    sc = 10 ** (D - show)
    v = -(-r // sc)
    s = str(v).rjust(show + 1, "0")
    return s[:-show] + "." + s[-show:]


def show_root(fr, w, show=12):
    return dec(root_up(fr, w), 30, show)


def build(p):
    """all tables for the prime p; integers with the denominators named"""
    w = p - 1
    Ie, Io = {}, {}  # Ie[n] = 2^(wn) S_e(n), Io[n] = 2^(wn) S_o(n)
    for n in range(1, SMAX + 1):
        row = [comb(n, j) ** w for j in range(n + 1)]
        tot = sum(row)
        if n % 2 == 0:
            Ie[n] = tot - row[n // 2]
        else:
            Io[n] = tot

    def maxprod(I, lo):
        # T[s] = (largest product of w numbers I[n_y] with sum s, the list); denominator 2^(ws)
        keys = sorted(I)
        T = {n: (I[n], (n,)) for n in keys}
        for j in range(2, w + 1):
            T2 = {}
            for s in range(j * lo, SMAX + 1, 2) if (j * lo) % 2 == 0 or True else ():
                best = None
                for n in keys:
                    r = s - n
                    if r < (j - 1) * lo:
                        break
                    if r not in T:
                        continue
                    v = I[n] * T[r][0]
                    if best is None or v > best[0]:
                        best = (v, T[r][1] + (n,))
                if best is not None:
                    T2[s] = best
            T = T2
        return T

    # even: sums s of w even numbers >= 2 ; odd: sums of w odd numbers >= 1 (even sums, w even)
    The = maxprod(Ie, 2)
    # for the odd table the intermediate sums change parity with j: handle by full range
    keys = sorted(Io)
    T = {n: (Io[n], (n,)) for n in keys}
    for j in range(2, w + 1):
        T2 = {}
        for s in range(j, SMAX + 1):
            if (s - j) % 2:
                continue
            best = None
            for n in keys:
                r = s - n
                if r < j - 1:
                    break
                if r not in T:
                    continue
                v = Io[n] * T[r][0]
                if best is None or v > best[0]:
                    best = (v, T[r][1] + (n,))
            if best is not None:
                T2[s] = best
        T = T2
    Tho = T
    Thoo = {}
    for S in range(2 * w, SMAX + 1, 2):
        best = None
        for s1 in range(w, S // 2 + 1, 2):
            s2 = S - s1
            if s1 in Tho and s2 in Tho:
                v = Tho[s1][0] * Tho[s2][0]
                if best is None or v > best[0]:
                    best = (v, (s1, s2))
        Thoo[S] = best
    cw = {r: comb(r, r // 2) ** w for r in range(0, MMAX + 4, 2)}  # 2^(wr) c_r^w, r even
    # Q_e(M)^w = Qe[M][0] / 2^(wM) ; Q_o(M)^w = Qo[M][0] / 2^(w(M+1))
    Qe, Qo = {}, {}
    for M in range(2, MMAX + 1, 2):
        if M >= 2 * p:
            best = None
            s = 2 * w
            while p * s <= w * M:
                v = The[s][0] * cw[M - s]
                if best is None or v > best[0]:
                    best = (v, s)
                s += 2
            Qe[M] = best
        else:
            Qe[M] = (0, None)
        if M >= 2 * p - 2:
            best = None
            S = 2 * w
            while p * S <= w * (M + 2):
                d = M - S
                assert d >= 0
                if d >= 2:
                    v = Thoo[S][0] * cw[d] * 2 ** w
                else:
                    assert d == 0
                    v = Thoo[S][0]  # c_1^w = 2^(-w)
                if best is None or v > best[0]:
                    best = (v, S)
                S += 2
            Qo[M] = best
        else:
            Qo[M] = (0, None)
    return dict(p=p, w=w, Ie=Ie, Io=Io, The=The, Tho=Tho, Thoo=Thoo, cw=cw, Qe=Qe, Qo=Qo)


def load(p):
    fn = os.path.join(HERE, "rn1tab-%d.pickle" % p)
    if os.path.exists(fn):
        with open(fn, "rb") as f:
            return pickle.load(f)
    t = build(p)
    with open(fn, "wb") as f:
        pickle.dump(t, f)
    return t


def Se(t, n):
    return F(t["Ie"][n], 2 ** (t["w"] * n))


def So(t, n):
    return F(t["Io"][n], 2 ** (t["w"] * n))


def qe_w(t, M):
    """q_e(M)^w as a Fraction"""
    return F(t["Qe"][M][0], t["cw"][M])


def qo_w(t, M):
    return F(t["Qo"][M][0], t["cw"][M] * 2 ** t["w"])


def lemmaN4(t):
    """K_e^w, K_o^w with their parts (Fractions), for M >= 1002"""
    p, w = t["p"], t["w"]
    cw = t["cw"]
    c1002 = cw[1002]
    main_e = max((F(t["The"][s][0] * cw[1002 - s], c1002), s) for s in range(2 * w, SMAX + 1, 2))
    main_o = max((F(t["Thoo"][S][0] * cw[1002 - S], c1002), S) for S in range(2 * w, SMAX + 1, 2))
    ne = {5: 216, 7: 144}[p]
    no = {5: 109, 7: 73}[p]
    # the least sizes from the words: n* >= s/w > 860/w, even ; n* > 430/w, odd
    ne2 = 860 // w + 1
    if ne2 % 2:
        ne2 += 1
    no2 = 430 // w + 1
    if no2 % 2 == 0:
        no2 += 1
    assert (ne, no) == (ne2, no2), (ne, no, ne2, no2)
    tail_e = Se(t, 4) ** (w - 1) * cfrac(ne) ** (w - 2) * cfrac(2 * ne) * F(p * 1001, 1002 - p) ** (w // 2)
    tail_o = So(t, 1) ** (2 * w - 1) * cfrac(no) ** (w - 2) * cfrac(2 * no) * F(p * 1001, 1002 - 2 * w - p) ** (w // 2)
    return main_e, tail_e, main_o, tail_o


def qhats(t):
    """qhat_e^w(M1), qhat^w(M1) for even M1 from 2p-2 (dicts), with K beyond 1000"""
    p, w = t["p"], t["w"]
    main_e, tail_e, main_o, tail_o = lemmaN4(t)
    Ke = max(main_e[0], tail_e)
    Ko = max(main_o[0], tail_o)
    he, h = {}, {}
    cur_e, cur = Ke, max(Ke, Ko)
    he[1002], h[1002] = cur_e, cur
    for M in range(MMAX, 2 * p - 4, -2):
        a = qe_w(t, M)
        b = qo_w(t, M)
        if a > cur_e:
            cur_e = a
        if max(a, b) > cur:
            cur = max(a, b)
        he[M], h[M] = cur_e, cur
    return he, h, Ke, Ko


def KpG(t, G, m0, he, h):
    """the four candidates of K_p(G; m0) as w-th powers (Fractions), and their largest"""
    p, w = t["p"], t["w"]
    c1 = he[min(m0, 1002)] if G == 1 else F(0)
    c2 = F(m0, 2 * m0 - 2) ** w * h[min(m0 - 2, 1002)] if G <= 2 else F(0)
    c3 = F(52, 103) ** (w * (max(G, 3) - 1)) * h[102]
    c4 = F(5, 9) ** (w * ((m0 - 100) // 2)) * h[2 * p - 2]
    return [c1, c2, c3, c4]
