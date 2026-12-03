# Referee n1b, points 2 and 4: Theorem N's sums, single sizes, against sa's table, sb's 0.03281, the search's counts.
import sys, json, time
from fractions import Fraction as F
from math import comb
import rn1lib as L
import rn1sb as S

D = 30
ONE = 10 ** D
t0 = time.time()


def up(fr, w):
    return L.root_up(fr, w, D)


def s12(r):
    return L.dec(r, D, 12)


# ---- sb's terms, grouped by E so that only the third number depends on M0
def groups(pat, withW):
    g, phi, s, G, P = S.data(pat)
    grp = {}
    k = G
    best_ab = F(0)
    while True:
        om = S.omega(pat, k)
        if k > G + 1 and k * g * om * om < low_floor[0]:
            break
        wk = S.W(pat, k) if withW else None
        for N in range(k - 1 + P, k * g + 1):
            ex = -((-N * phi) // g)
            a = N * om * om
            b = N * F(1, 4 ** (ex - 1))
            cand = [(a, "I"), (b, "II")]
            if withW:
                cand.append((N * wk * wk, "W"))
            v, wh = min(cand)
            E = max(ex, k + s)
            if E not in grp or v > grp[E][0]:
                grp[E] = (v, k, N, wh)
        k += 1
        if k > 400:
            raise SystemExit("no stop")
    return grp


def u_from(grp, pat, M0):
    g, phi, s, G, P = S.data(pat)
    best = (F(0), None, None, None)
    for E, (v, k, N, wh) in grp.items():
        den = F(phi * M0, g) - 2 * (E - 1)
        if den >= 1:
            c = F(1, 4 ** (E - 1)) * F(M0 + 1) / (den + F(1, 2))
            if c < v:
                v, wh = c, "III"
        if v > best[0]:
            best = (v, k, N, wh)
    return best


# a floor for the stop in k: the value of u^2 at M0 = 10^9 by the direct program (u does not increase with M0),
# so that every k left out has its first number below every u formed here.  Direct program: S.u_sq (its own stop).
GR, GRW = {}, {}
low_floor = [F(0)]
for pat in S.LIST:
    low_floor[0] = S.u_sq(pat, 10 ** 9, False)[0]
    GR[pat] = groups(pat, False)
    if len(pat) == 2:
        low_floor[0] = S.u_sq(pat, 10 ** 9, True)[0]
        GRW[pat] = groups(pat, True)
print("groups formed, seconds %.1f" % (time.time() - t0))
sys.stdout.flush()

# check of the grouped form against the direct form at a few M0
for pat in S.LIST:
    for M0 in (26, 202):
        assert u_from(GR[pat], pat, M0)[0] == S.u_sq(pat, M0, False)[0], (pat, M0)
        if len(pat) == 2:
            assert u_from(GRW[pat], pat, M0)[0] == S.u_sq(pat, M0, True)[0], (pat, M0)
print("grouped form = direct form of u and u^W at M0 = 26, 202 for every listed pattern (asserted)")

# ---- sb's own sums again
n_all, n_out, s1, npat, s2, s3, T, q = S.other_sums(D)
print("patterns without 3 with N <= 33: %d ; outside the list: %d" % (n_all, n_out))
print("sum over the unlisted with N <= 33: upper %s" % s12(s1))
print("35 <= N <= 61: %d patterns by the formula ; upper %s" % (npat, s12(s2)))
print("N >= 63: T below %s, q below %s ; T/(1-q) upper %s" % (
    L.dec(-((-T.numerator * ONE) // T.denominator), D, 15), L.dec(-((-q.numerator * ONE) // q.denominator), D, 8), s12(s3)))
lam_mine = s1 + s2 + s3
lam_text = 398897 * 10 ** (D - 9)
print("lambda formed here (upper): %s ; the text's lambda: 0.000398897 ; mine <= the text's: %s" % (s12(lam_mine), lam_mine <= lam_text))
for M0 in (100, 400, 2000):
    tot = sum(up(u_from(GR[pat], pat, M0)[0], 2) for pat in S.LIST)
    print("sb's eighteen listed terms at M0 = %d: upper %s ; with the three sums: nu(%d) upper %s" % (M0, s12(tot), M0, L.dec(tot + lam_mine, D, 15)))

# ---- my tables for 5 and 7
TAB = {p: L.load(p) for p in (5, 7)}
HAT = {p: L.qhats(TAB[p]) for p in (5, 7)}


def Kup(pat, m0):
    (p, j), = pat
    G = 1 + (j - 1) * (p - 1)
    t = TAB[p]
    he, h, Ke, Ko = HAT[p]
    return up(max(L.KpG(t, G, m0, he, h)), t["w"])


def Dsingle_w(pat, m):
    """D_p(G, m)^w as a Fraction, and the k that gives it"""
    (p, j), = pat
    G = 1 + (j - 1) * (p - 1)
    t = TAB[p]
    w = t["w"]
    best = (0, None)
    k = G
    while True:
        M = m - 2 * (k - 1)
        if M < 2 * p - 2:
            break
        a = t["Qe"][M][0] << w
        if k >= 2:
            b = t["Qo"][M][0]
            if b > a:
                a = b
        a <<= w * (k - 1)
        if a > best[0]:
            best = (a, k)
        k += 1
    return F(best[0], t["cw"][m] << w), best[1]


print()
print("the terms at m0 = 202, 400, 1002 (upper, twelve decimals); for the six powers: sb-type u, mine K")
RES = {}
for m0 in (202, 400, 1002):
    print("--- m0 = %d" % m0)
    usum = 0
    rows = {}
    for pat in S.LIST:
        v, k, N, wh = u_from(GR[pat], pat, m0)
        r = up(v, 2)
        rows[pat] = r
        line = "%-10s u = %s at (k, N, which) = (%s, %s, %s)" % (S.name(pat), s12(r), k, N, wh)
        if pat in S.POWERS:
            line += "   K = %s" % s12(Kup(pat, m0))
        if len(pat) == 2:
            vw, kw, Nw, whw = u_from(GRW[pat], pat, m0)
            rows[("W", pat)] = up(vw, 2)
            assert vw <= v
            line += "   u^W = %s at (%s, %s, %s)" % (s12(rows[("W", pat)]), kw, Nw, whw)
        print(line)
    Ks = {pat: Kup(pat, m0) for pat in S.POWERS}
    for lam, nm in ((lam_text, "the text's lambda"), (lam_mine, "lambda formed here")):
        nu0 = sum(Ks.values()) + sum(rows[pat] for pat in S.LIST if pat not in S.POWERS) + lam
        nus = lam
        for pat in S.POWERS:
            a = sum(rows[x] for x in S.ATT[pat])
            b = Ks[pat] + sum(rows[("W", x)] for x in S.ATT[pat])
            nus += max(a, b)
        nus += rows[((11, 1),)] + rows[((13, 1),)] + rows[((5, 1), (7, 1), (11, 1))]
        print("nu0(%d) upper %s   nu*(%d) upper %s   (%s)" % (m0, s12(nu0), m0, s12(nus), nm))
        RES[(m0, nm)] = (nu0, nus)
for (m0, a, b) in ((202, 16281, 11654), (400, 15891, 11465), (1002, 15667, 11351)):
    nu0, nus = RES[(m0, "the text's lambda")]
    print("nu0(%d) < 0.%06d: %s ; nu*(%d) < 0.%06d: %s" % (m0, a, nu0 < a * 10 ** (D - 6), m0, b, nus < b * 10 ** (D - 6)))
    assert nu0 < a * 10 ** (D - 6) and nus < b * 10 ** (D - 6)
sys.stdout.flush()

# ---- single sizes
print()
print("single sizes (Theorem N (c)); lambda = the text's 0.000398897; upper values")
ROW = {}
for m in range(26, 1001, 2):
    us = {pat: up(u_from(GR[pat], pat, m)[0], 2) for pat in S.LIST}
    uw = {pat: up(u_from(GRW[pat], pat, m)[0], 2) for pat in S.LIST if len(pat) == 2}
    Ds, Dk, mine_smaller = {}, {}, True
    for pat in S.POWERS:
        fr, k = Dsingle_w(pat, m)
        Ds[pat] = up(fr, TAB[pat[0][0]]["w"])
        Dk[pat] = k
        if Ds[pat] > us[pat]:
            mine_smaller = False
    term = {pat: min(Ds[pat], us[pat]) for pat in S.POWERS}
    nu0 = sum(term.values()) + sum(us[pat] for pat in S.LIST if pat not in S.POWERS) + lam_text
    nus = lam_text + us[((11, 1),)] + us[((13, 1),)] + us[((5, 1), (7, 1), (11, 1))]
    for pat in S.POWERS:
        nus += max(sum(us[x] for x in S.ATT[pat]), term[pat] + sum(uw[x] for x in S.ATT[pat]))
    ROW[m] = dict(nu0=nu0, nus=nus, D5=Ds[((5, 1),)], D25=Ds[((5, 2),)], D7=Ds[((7, 1),)], D125=Ds[((5, 3),)], D625=Ds[((5, 4),)],
                  D49=Ds[((7, 2),)], k5=Dk[((5, 1),)], k25=Dk[((5, 2),)], k7=Dk[((7, 1),)],
                  u57=us[((5, 1), (7, 1))], uw57=uw[((5, 1), (7, 1))], mine_smaller=mine_smaller, usum=sum(us.values()) + lam_text)
print("single sizes formed, seconds %.1f" % (time.time() - t0))
cols = ["nu0", "nus", "D5", "D25", "D7", "u57", "uw57"]
print("m      " + "  ".join("%-10s" % c for c in cols) + "  k of 5, 25, 7   mine smaller than sb's for all six")
for m in (26, 40, 60, 100, 150, 160, 170, 180, 190, 200, 202, 250, 300, 400, 500, 600, 800, 1000):
    r = ROW[m]
    print("%-6d " % m + "  ".join(L.dec(r[c], D, 6) + "  " for c in cols) + "  %s %s %s   %s" % (r["k5"], r["k25"], r["k7"], r["mine_smaller"]))
for m in (202, 1000):
    print("m = %d: nu0 upper %s, nu* upper %s" % (m, s12(ROW[m]["nu0"]), s12(ROW[m]["nus"])))
for lo in (150, 202):
    bad = {c: [m for m in range(lo + 2, 1001, 2) if ROW[m][c] > ROW[m - 2][c]] for c in cols + ["D125", "D625", "D49"]}
    print("from %d to 1000: sizes where a column is above its value two sizes earlier:" % lo, {c: v[:8] for c, v in bad.items() if v} or "none in any of the columns")
print("mine smaller than sb's term for each of the six powers at every even m from 202 to 1000:", all(ROW[m]["mine_smaller"] for m in range(202, 1001, 2)),
      "; from 26:", [m for m in range(26, 202, 2) if not ROW[m]["mine_smaller"]][:10])
print("nu0(m) <= nu0(202) uniform, nu*(m) <= nu*(202) uniform, at every even m from 202 to 1000:",
      all(ROW[m]["nu0"] <= RES[(202, "the text's lambda")][0] and ROW[m]["nus"] <= RES[(202, "the text's lambda")][1] for m in range(202, 1001, 2)))
print("the terms of 5, 25, 125, 625, 7, 49 at single m <= K(.; 202) at every even m from 202 to 1000:",
      all(ROW[m][c] <= Kup(pat, 202) for m in range(202, 1001, 2) for c, pat in (("D5", ((5, 1),)), ("D25", ((5, 2),)), ("D125", ((5, 3),)), ("D625", ((5, 4),)), ("D7", ((7, 1),)), ("D49", ((7, 2),)))))
print("same against K(.; 400) from 400 and K(.; 1002) at 1000 (K(1002) is for m >= 1002; shown only):",
      all(ROW[m][c] <= Kup(pat, 400) for m in range(400, 1001, 2) for c, pat in (("D5", ((5, 1),)), ("D25", ((5, 2),)), ("D7", ((7, 1),)))))
print("nu0(m) < 0.03281 at every even m from 150 to 1000:", all(ROW[m]["nu0"] < 3281 * 10 ** (D - 5) for m in range(150, 1001, 2)),
      "; from 100:", all(ROW[m]["nu0"] < 3281 * 10 ** (D - 5) for m in range(100, 1001, 2)))
print("sb-type sum of all eighteen + lambda at single m (my copy of sb's nu(m)): 100: %s  150: %s  202: %s" % (
    s12(ROW[100]["usum"]), s12(ROW[150]["usum"]), s12(ROW[202]["usum"])))

# ---- against sa's table
print()
print("against sa's table np-star.tsv (NP* = column 2, NP0 = column 19), 150 to 200")
sa = {}
with open("../sa/np-star.tsv") as f:
    head = f.readline().rstrip("\n").split("\t")
    i_np, i_np0, i_dir = head.index("NP*(m)"), head.index("NP° (without Lemma J, J′)"), head.index("Direct(5,1)")
    for line in f:
        x = line.rstrip("\n").split("\t")
        sa[int(x[0])] = (int(x[i_np]), int(x[i_np0]), x[i_dir])
r0, rs = [], []
for m in range(150, 201, 2):
    C = comb(m, m // 2)
    a0 = F(ROW[m]["nu0"], ONE) / F(sa[m][1], C)
    a1 = F(ROW[m]["nus"], ONE) / F(sa[m][0], C)
    r0.append((a0, m))
    rs.append((a1, m))
    if m % 10 == 0:
        print("m = %d: sa NP0/C = %.6f  mine nu0 = %.6f  ratio %.6f | sa NP*/C = %.6f  mine nu* = %.6f  ratio %.6f | sa Direct(5,1)/c_m (six decimals of 2^m in the table) = %.6f  my term of 5 = %.6f" % (
            m, sa[m][1] / C, ROW[m]["nu0"] / ONE, float(a0), sa[m][0] / C, ROW[m]["nus"] / ONE, float(a1),
            float(sa[m][2]) / float(L.cfrac(m)), ROW[m]["D5"] / ONE))
print("nu0(m) over sa's NP0(m)/C: least %.6f at %d, largest %.6f at %d ; sizes with mine below sa's: %d of %d" % (
    float(min(r0)[0]), min(r0)[1], float(max(r0)[0]), max(r0)[1], sum(1 for a, m in r0 if a < 1), len(r0)))
print("nu*(m) over sa's NP*(m)/C: least %.6f at %d, largest %.6f at %d ; sizes with mine below sa's: %d of %d" % (
    float(min(rs)[0]), min(rs)[1], float(max(rs)[0]), max(rs)[1], sum(1 for a, m in rs if a < 1), len(rs)))

# ---- against the search's counts
print()
print("against the counts of the search (search/best.json), single sizes")
best = json.load(open("../search/best.json"))
okall = True
for key in sorted(best, key=lambda s: (best[s]["m"], s)):
    b = best[key]
    m = b["m"]
    if m not in ROW:
        print("%-5s m = %d: count %d ; no number of mine at this size" % (key, m, b["count"]))
        continue
    C = comb(m, m // 2)
    sh = F(b["count"], C)
    ok0 = sh <= F(ROW[m]["nu0"], ONE)
    ok1 = sh <= F(ROW[m]["nus"], ONE)
    okall = okall and ok0 and ok1
    print("%-5s m = %d: count %d = %.6f of C ; nu0(m) = %.6f, nu*(m) = %.6f ; count/nu* = %.4f ; not above: %s %s" % (
        key, m, b["count"], float(sh), ROW[m]["nu0"] / ONE, ROW[m]["nus"] / ONE, float(sh) / (ROW[m]["nus"] / ONE), ok0, ok1))
print("no count above nu0(m) or nu*(m):", okall)
json.dump({str(m): {k: (str(v) if isinstance(v, int) and v > 10 ** 6 else v) for k, v in r.items()} for m, r in ROW.items()}, open("rn1p2-rows.json", "w"))
print("seconds: %.1f" % (time.time() - t0))
