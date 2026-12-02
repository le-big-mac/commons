# Statement 6 (c), (e), (f) against exact counts.  usage: s6cef.py SEED MAXSECONDS
import sys, time, random
from dlib import *
seed = int(sys.argv[1]); maxsec = float(sys.argv[2]); rnd = random.Random(seed); t0 = time.time()
ST = {}
def bump(k, v=1): ST[k] = ST.get(k, 0) + v
def top(k, v): ST[k] = max(ST.get(k, 0), v)

def check_c(A, n, s, tag):
    lst, i = s["list5"], s["level5"]
    if lst not in F.LISTS: return
    cl = [c for c in uc.classes(A, 5 ** i).values() if len(c) == 2]
    for x in s["excl"]:
        opp = sum(1 for c in cl if sign(x, c[0]) != sign(x, c[1]))
        if lst in FIVE:
            bump("(c) signings of Exc (first sign +) under the five lists, each held against 'equal signs on every class of two'")
            assert opp == 0, ("(c)", lst, A, n)
        elif cl:
            bump("NOT in (c): signings of Exc (first sign +) under %s" % (lst,))
            if opp: bump("NOT in (c): of them with OPPOSITE signs on some class of two, under %s" % (lst,))
            top("NOT in (c): largest number of classes of two with opposite signs in one signing of Exc under %s" % (lst,), opp)

def check_e(A, n, s, tag):
    lst = s["list5"]
    if lst not in SIX: return
    p = F.PS[lst]
    bump("(e) multisets with one of the six lists, identity asserted")
    assert s["nprime"] == p + s["aA"] - s["exc"], ("(e) identity", lst, A, n)
    assert (s["nprime"] == p + 514) == (s["aA"] == 514), ("(e) exactly if", lst, A, n)
    if s["aA"] == 514:
        bump("(e) multisets with |A(A)| = 514 under %s" % (lst,))
        assert s["exc"] == 0 and s["nprime"] == p + 514, ("(e) Exc empty", lst, A, n)
        # the structure of 7: one full group (4,4,4,4,2,2,2) at a level of 7
        ok = False
        for l in live_levels(A, n, 7):
            c = uc.classes(A, 7 ** l)
            if len(uc.classes(A, 7 ** (l - 1))) == 1 and sorted(len(v) for v in c.values()) == [2, 2, 2, 4, 4, 4, 4]: ok = True
        assert ok, ("(e) structure of 7", lst, A, n)
    else:
        top("(e) largest |A(A)| below 514 met", s["aA"])

def check_f(A, n, s, tag):
    lst = s["list5"]
    if lst != (6, 4, 4, 4, 4): return
    bump("(f) multisets with the list (6,4,4,4,4)")
    if not s["excl"]: return
    bump("(f) of them with Exc not empty")
    top("(f) largest |Exc| under (6,4,4,4,4)", s["exc"])
    best = 0
    for a in range(22):
        for b in range(a + 1, 22):
            c = 2 * sum(1 for x in s["excl"] if sign(x, a) != sign(x, b))
            best = max(best, c)
    assert best <= 6, ("(f)", A, n, best)
    bump("(f) multisets by the largest number of signings of Exc with opposite signs on one pair P: %d" % best)
    top("(f) largest number of signings of Exc with opposite signs on one pair of elements", best)
    if best == 6 and "six" not in ST:
        ST["six"] = 1
        print("(f) SIX is met: A = %s on Z_%d, |Exc| = %d" % (sorted(A), n, s["exc"]))

def run(res, tag):
    A, n = F.crt(res)
    s = uc.summary(A, n)
    bump("multisets counted"); bump("multisets counted, " + tag)
    check_c(A, n, s, tag); check_e(A, n, s, tag); check_f(A, n, s, tag)
    return s

# ---- (e): the last clause of Lemma A22 beside each of the six lists
def e_build(lst, variant):
    res = {5: by_sizes(lst, rnd, rperm(rnd)), 7: by_sizes((4, 4, 4, 4, 2, 2, 2), rnd, rperm(rnd))}
    if variant == "alpha (2^11)":
        res[11] = by_sizes((2,) * 11, rnd, rperm(rnd))
    elif variant == "alpha (1^11),(1^11)":
        p = rperm(rnd); r = [0] * 22
        for t, j in enumerate(p): r[j] = (t // 11) + 11 * (t % 11)
        res[121] = r
    else:
        p = rperm(rnd); r13 = [0] * 22; r11 = [0] * 22
        for t, j in enumerate(p[:12]): r13[j] = t + 1
        for t, j in enumerate(p[12:]): r11[j] = t + 1
        res[13] = r13; res[11] = r11
    return res
ebases = []
for lst in SIX:
    for variant in ("alpha (2^11)", "alpha (1^11),(1^11)", "beta"):
        for rep in range(4):
            res = e_build(lst, variant); ebases.append(res)
            s = run(res, "(e) built: (4,4,4,4,2,2,2) at 7 with (alpha) or (beta)")
            assert s["list5"] == lst and s["aA"] == 514 and s["nprime"] == F.PS[lst] + 514 and s["exc"] == 0, (lst, variant, s["nprime"], s["aA"], s["exc"])
            bump("(e) built and asserted |N'| = p(s) + 514, Exc empty: %s" % variant)
# ---- (c): the kind 17 beside each of the five lists (and (6,4,4,4,4) for (f))
cbases = []
for lst in SIX:
    for rep in range(4):
        res = kind17(lst, rnd); cbases.append(res)
        s = run(res, "kind 17 beside five equal sums, built")
        assert s["exc"] == 2, (lst, s["exc"])
        if rep < 2:
            for q, sizes in ((11, (12,) + (1,) * 10), (13, (10,) + (1,) * 12), (11, (2,) * 11)):
                res2 = dict(res); res2[q] = by_sizes(sizes, rnd, rperm(rnd)); cbases.append(res2)
                run(res2, "kind 17 with a structure of 11 or 13 laid over at random")
# ---- (f): the named multisets with (6,4,4,4,4)
fbases = []
for name, A, n in named():
    if "(6,4,4,4,4)" in name or "(6, 4, 4, 4, 4)" in name or "(4,4,4,4,4)" in name:
        res = to_res(A, n); fbases.append(res)
        s = run(res, "named multisets of the author with (6,4,4,4,4)")
        print("named: %s: |N'| = %d, |Exc| = %d, list %s" % (name, s["nprime"], s["exc"], s["list5"]))
# ---- not in (c): the lists with a class of ten or more (second kind; first kind at a higher power of 5)
import firstk
for name, res, eta in F.all_bases(random.Random(5))[::3]:
    run(res, "lists with a class of ten or twelve (my bases of the first look)")
for lst in ((10, 4, 4, 2, 2), (10, 6, 2, 2, 2), (12, 4, 2, 2, 2), (14, 2, 2, 2, 2)):
    run(firstk.build(lst, rnd), "the first kind at a higher power of 5")
print("built multisets done: %.0f s" % (time.time() - t0)); sys.stdout.flush()
# ---- noise
while time.time() - t0 < maxsec:
    u = rnd.random()
    if u < 0.3: res, tag = rnd.choice(ebases), "(e) built, residues changed"
    elif u < 0.65: res, tag = rnd.choice(cbases), "kind 17, residues changed"
    else: res, tag = rnd.choice(fbases), "named (6,4,4,4,4), residues changed"
    run(F.perturb(res, rnd, rnd.choice([1, 1, 2])), tag)
print("MODE s6cef seed %d: %.0f s; no assertion failed" % (seed, time.time() - t0))
for k in sorted(ST): print("  %s: %s" % (k, ST[k]))
