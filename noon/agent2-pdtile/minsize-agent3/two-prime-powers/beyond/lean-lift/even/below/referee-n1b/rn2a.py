# Second look, referee n1b: every number that the revision added or changed, by my own program (exact fractions; roots up).
import sys, json, re, time
from fractions import Fraction as F
from math import comb
import rn1lib as L
import rn1sb as S

t0 = time.time()
D = 30
ONE = 10 ** D
c = L.cfrac
rows = json.load(open("rn1p2-rows.json"))


def val(x):
    return int(x) if isinstance(x, str) else x


def fl(fr, nd=10):
    return "%.*f" % (nd, float(fr))


# ---------------- (A) the three-prime sum of sa's Theorem A, formed whole
# sa's words: "Σ over the patterns d* with three primes or more, all ≥ 5, N(d*) ≤ min(33, m), G ≤ ⌊(m − P)/2⌋ + 1, of 2^(−E_min(G)−1)",
# E_min(k) := (k − 1) + Σ_(p | d)(p − 2).
pats = S.patterns_upto(33)
three = [x for x in pats if len(x) >= 3]


def s3(m):
    tot = F(0)
    n = 0
    for pat in three:
        g, phi, s, G, P = S.data(pat)
        if G + P - 1 <= min(33, m) and G <= (m - P) // 2 + 1:
            tot += F(1, 2 ** ((G - 1) + s + 1))
            n += 1
    return tot, n


S3, n3 = s3(200)
S3b, n3b = s3(10 ** 6)
print("(A) patterns without 3 with N <= 33: %d ; with three primes or more: %d ; in sa's sum at m = 200: %d, at m = 10^6: %d" % (len(pats), len(three), n3, n3b))
print("    three-prime sum at 200: %s ; the same at 10^6: %s ; exactly %s" % (fl(S3, 12), S3 == S3b, S3))
sizes_from = min(m for m in range(10, 400, 2) if s3(m) == (S3, n3))
print("    the sum is whole (all %d patterns) from m = %d on" % (n3, sizes_from))
tail = F(287, 10 ** 7)
for nm, two in (("sa's two-digit 0.0000055", F(55, 10 ** 7) + tail), ("the sum formed whole", S3 + tail)):
    print("    quotients (three-prime term + 0.0000287)/c_m with %s: %s" % (nm, ", ".join(
        "%d: %.6f" % (m, float(two / c(m))) for m in (200, 1000, 10000, 40000, 250000))))

# ---------------- (B) the sizes at which sa's sums would pass 0.02 with the other terms held at their shares at 200
sa = {}
with open("../sa/np-star.tsv") as f:
    head = f.readline().rstrip("\n").split("\t")
    i_np, i_np0 = head.index("NP*(m)"), head.index("NP° (without Lemma J, J′)")
    for line in f:
        x = line.rstrip("\n").split("\t")
        sa[int(x[0])] = (int(x[i_np]), int(x[i_np0]))
C200 = comb(200, 100)
NPs, NP0 = F(sa[200][0], C200), F(sa[200][1], C200)
print("(B) sa's NP*(200)/C = %s, NP0(200)/C = %s" % (fl(NPs, 12), fl(NP0, 12)))


def first_even(two, rest):
    """first even m > 200 with rest + two/c_m > 0.02"""
    target = F(2, 100) - rest
    lo, hi = 200, 400
    while two / c(hi) <= target:
        lo, hi = hi, hi * 2
    while hi - lo > 2:
        mid = (lo + hi) // 4 * 2
        if two / c(mid) > target:
            hi = mid
        else:
            lo = mid
    return hi


for nm, X5, Xex in (("with the transfer (NP*)", F(1169, 10 ** 5), NPs), ("without the transfer (NP0)", F(16384, 10 ** 6), NP0)):
    for nm2, two in (("two-digit constants", F(55, 10 ** 7) + tail), ("three-prime sum whole", S3 + tail)):
        for nm3, X in (("the rounded share at 200", X5), ("the exact share NP/C at 200", Xex)):
            for nm4, sub in (("the same constants taken off at 200", two), ("the two-digit constants taken off at 200", F(55, 10 ** 7) + tail)):
                if nm2 == "two-digit constants" and nm4.startswith("the two-digit"):
                    continue
                rest = X - sub / c(200)
                print("    %-28s %-22s %-30s %-42s first even m: %d" % (nm, nm2, nm3, nm4, first_even(two, rest)))

# ---------------- (C) c_188/(1024 c_202), the list (4,4,4,4,186) at 202
t5, t7 = L.load(5), L.load(7)
he5, h5, Ke5, Ko5 = L.qhats(t5)
he7, h7, Ke7, Ko7 = L.qhats(t7)
K5_1 = F(L.root_up(max(L.KpG(t5, 1, 202, he5, h5)), 4), ONE)
K5_5 = F(L.root_up(max(L.KpG(t5, 5, 202, he5, h5)), 4), ONE)
x = c(188) / 1024 / c(202)
print("(C) c_188/(1024 c_202) = %s ; K_5(5; 202)/that = %s" % (fl(x, 9), fl(K5_5 / x, 6)))
num = sum(comb(4, (4 + u) // 2) ** 4 * comb(186, (186 + u) // 2) for u in (-4, -2, 2, 4))
v = F(num, comb(202, 101))
print("    the list (4,4,4,4,186) at 202: %s of C(202,101) ; over K_5(1; 202) = %s : %s" % (fl(v, 9), fl(K5_1, 9), fl(v / K5_1, 5)))
assert F(8084587, 10 ** 9) < v < F(8084589, 10 ** 9) and F(98923, 10 ** 5) < v / K5_1 < F(98925, 10 ** 5)

# ---------------- (D) what the lead would give: Q_o/2 in the place of Q_o in the formula of Proposition N5


def qhats_half(t):
    p, w = t["p"], t["w"]
    main_e, tail_e, main_o, tail_o = L.lemmaN4(t)
    Ke = max(main_e[0], tail_e)
    Ko = max(main_o[0], tail_o) / 2 ** w
    he, h = {}, {}
    cur_e, cur = Ke, max(Ke, Ko)
    he[1002], h[1002] = cur_e, cur
    for M in range(L.MMAX, 2 * p - 4, -2):
        a = L.qe_w(t, M)
        b = L.qo_w(t, M) / 2 ** w
        cur_e = max(cur_e, a)
        cur = max(cur, a, b)
        he[M], h[M] = cur_e, cur
    return he, h


print("(D) with Q_o/2 in the place of Q_o in K_p(G; 202):")
fall = 0
Knew = {}
for t, pat, G in ((t5, ((5, 1),), 1), (t5, ((5, 2),), 5), (t5, ((5, 3),), 9), (t5, ((5, 4),), 13), (t7, ((7, 1),), 1), (t7, ((7, 2),), 7)):
    w = t["w"]
    he, h = L.qhats(t)[:2]
    he2, h2 = qhats_half(t)
    old = L.root_up(max(L.KpG(t, G, 202, he, h)), w)
    cand = L.KpG(t, G, 202, he2, h2)
    new = L.root_up(max(cand), w)
    Knew[pat] = (old, new)
    fall += old - new
    print("    %-6s now %s ; would be %s (candidates k=1, k=2, k>=3, M<=100: %s)" % (
        S.name(pat), L.dec(old, D, 9), L.dec(new, D, 9), ", ".join(L.show_root(x, w, 9) for x in cand)))
print("    q^_e(102) = %s ; q^_o(102)/2 = %s (5) ; for 7: %s and %s" % (
    L.show_root(he5[102], 4, 9), L.dec(-(-L.root_up(max(L.qo_w(t5, M) for M in range(102, 1001, 2)), 4) // 2), D, 9),
    L.show_root(he7[102], 6, 9), L.dec(-(-L.root_up(max(L.qo_w(t7, M) for M in range(102, 1001, 2)), 6) // 2), D, 9)))
print("    the six terms together would fall by %s" % L.dec(fall, D, 9))
# the fall of nu0 and nu* at 202 (the groups of nu* formed again)
us = {pat: L.root_up(S.u_sq(pat, 202, False)[0], 2, D) for pat in S.LIST}
uw = {pat: L.root_up(S.u_sq(pat, 202, True)[0], 2, D) for pat in S.LIST if len(pat) == 2}
for which in (0, 1):
    nu0 = sum(Knew[pat][which] for pat in S.POWERS) + sum(us[x] for x in S.LIST if x not in S.POWERS)
    nus = us[((11, 1),)] + us[((13, 1),)] + us[((5, 1), (7, 1), (11, 1))]
    for pat in S.POWERS:
        nus += max(sum(us[x] for x in S.ATT[pat]), Knew[pat][which] + sum(uw[x] for x in S.ATT[pat]))
    if which == 0:
        base = (nu0, nus)
    else:
        print("    nu0(202) would fall by %s and nu*(202) by %s (to %s and %s with the text's lambda)" % (
            L.dec(base[0] - nu0, D, 9), L.dec(base[1] - nus, D, 9), L.dec(nu0 + 398897 * 10 ** (D - 9), D, 9), L.dec(nus + 398897 * 10 ** (D - 9), D, 9)))

# ---------------- (E) Remark N9's function: the larger of the table's value at m and the number from 1002 on
print("(E) Remark N9's function on 202..1000")
con = {}
for key, nm, r6 in (("nu0", "(a)", 15667), ("nus", "(b)", 11351)):
    # the exact constants: my sums at 1002 (upper values at thirty decimals), formed again here
    us2 = {pat: L.root_up(S.u_sq(pat, 1002, False)[0], 2, D) for pat in S.LIST}
    uw2 = {pat: L.root_up(S.u_sq(pat, 1002, True)[0], 2, D) for pat in S.LIST if len(pat) == 2}
    K2 = {}
    for pat in S.POWERS:
        (p, j), = pat
        t = t5 if p == 5 else t7
        he, h = L.qhats(t)[:2]
        K2[pat] = L.root_up(max(L.KpG(t, 1 + (j - 1) * (p - 1), 1002, he, h)), p - 1, D)
    lam = 398897 * 10 ** (D - 9)
    if key == "nu0":
        cst = sum(K2.values()) + sum(us2[x] for x in S.LIST if x not in S.POWERS) + lam
    else:
        cst = lam + us2[((11, 1),)] + us2[((13, 1),)] + us2[((5, 1), (7, 1), (11, 1))]
        for pat in S.POWERS:
            cst += max(sum(us2[x] for x in S.ATT[pat]), K2[pat] + sum(uw2[x] for x in S.ATT[pat]))
    for cn, cv in (("the exact number from 1002 on, %s" % L.dec(cst, D, 12), cst), ("the rounded 0.%06d" % r6, r6 * 10 ** (D - 6))):
        tab = {m: val(rows[str(m)][key]) for m in range(202, 1001, 2)}
        fn = {m: max(tab[m], cv) for m in tab}
        last = max(m for m in tab if tab[m] > cv)
        first = min(m for m in tab if tab[m] <= cv)
        rises = [m for m in range(204, 1001, 2) if fn[m] > fn[m - 2]]
        print("    %s with %s: the table is above the constant up to m = %d, at or below it from %d on ; the function rises at: %s ; at 202: %s ; at %d: %s ; at %d: %s ; at 1000: %s ; from 1002 on: %s ; not above its value at 1000 from 1002 on: %s" % (
            nm, cn, last, first, rises or "nowhere", L.dec(fn[202], D, 9), last, L.dec(fn[last], D, 9), first, L.dec(fn[first], D, 9),
            L.dec(fn[1000], D, 9), L.dec(cv, D, 9), cv <= fn[1000]))
        assert not rises and last + 2 == first

# ---------------- (F) the table of part 4 of the revised text: is every entry an upper value, rounded up at six decimals?
print("(F) the table of part 4 of the revised text")
txt = open("../n1/result.as-at-second-look.md").read().split("\n")
sj = {r["m"]: r for r in json.load(open("../sa/sanum2-10-200.json"))}
tot = below = notleast = 0
totsa = belowsa = 0
ex = []
for line in txt:
    cells = [z.strip() for z in line.split("|")]
    if len(cells) >= 12 and re.fullmatch(r"\d+", cells[1]) and re.fullmatch(r"0\.\d{6}", cells[2]):
        m = int(cells[1])
        for i, key in enumerate(("nu0", "nus", "D5", "D25", "D7", "u57", "uw57")):
            e = F(cells[2 + i])
            vv = F(val(rows[str(m)][key]), ONE)
            tot += 1
            if e < vv - F(40, ONE):
                below += 1
                ex.append((m, key, cells[2 + i]))
            if e - F(1, 10 ** 6) >= vv:
                notleast += 1
                ex.append((m, key, cells[2 + i], "not the least"))
        if cells[9]:
            Cm = comb(m, m // 2)
            for e, vv, nm in ((F(cells[9]), F(sa[m][1], Cm), "NP0/C"), (F(cells[10]), F(sa[m][0], Cm), "NP*/C"),
                              (F(cells[11]), F(sj[m]["g5direct"]) * 2 ** m / Cm, "Direct(5,1)/c")):
                totsa += 1
                if e < vv:
                    belowsa += 1
                    ex.append((m, nm, str(e), fl(vv, 9)))
                if e - F(1, 10 ** 6) >= vv:
                    ex.append((m, nm, str(e), fl(vv, 9), "not the least"))
print("    my seven columns: %d entries, %d below the value, %d not the least six-decimal upper value ; sa's three columns: %d entries, %d below the value ; exceptions: %s" % (
    tot, below, notleast, totsa, belowsa, ex or "none"))

# ---------------- (G) the bound of Lemma N3 attained as a value for k = 2..60
for t in (t5, t7):
    p, w = t["p"], t["w"]
    ok = True
    for k in range(2, 61):
        value_w = F(1, 2 ** (2 * (p - 1) + (k - 2))) ** w
        bound_w = F(1, 2 ** (w * (k - 1))) * F(t["Qo"][2 * p - 2][0], 2 ** (w * (2 * p - 2 + 1)))
        qe = t["Qe"][2 * p - 2][0]
        ok = ok and value_w == bound_w and qe == 0
    print("(G) p = %d: at two cells of p singles and k - 2 cells of one class of two, prod a_c = 2^-(k-1) Q_o(2p-2) exactly for every k from 2 to 60 (and Q_e(2p-2) = 0): %s" % (p, ok))
    assert ok

# ---------------- (H) below sa's at how many of the 26 sizes
ca = cb = n = 0
for m in range(150, 201, 2):
    Cm = comb(m, m // 2)
    n += 1
    ca += F(val(rows[str(m)]["nu0"]), ONE) < F(sa[m][1], Cm)
    cb += F(val(rows[str(m)]["nus"]), ONE) < F(sa[m][0], Cm)
print("(H) even sizes from 150 to 200: %d ; my upper value below sa's NP0/C at %d, below sa's NP*/C at %d" % (n, ca, cb))
print("seconds %.1f" % (time.time() - t0))
