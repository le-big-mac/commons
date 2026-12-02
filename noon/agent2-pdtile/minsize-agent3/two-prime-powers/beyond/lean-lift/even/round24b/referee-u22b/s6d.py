# Referee u22b, second look: Statement 6 (d) of the revised text, asserted on exact counts:
# for EVERY multiset counted: if some signing has g of primes {7,17} (bad at a divisor prime to 5 whose least such
# divisor is 17^b 7^l), then no signing outside sum 0 is bad at a power of 7 and |A(A)| <= 94;
# under (10,4,4,2,2), (10,6,2,2,2), (12,4,2,2,2): if Exc holds a signing with M = {5^k, 17^b 7^l}, then
# |N'| + |Exc| <= 7102, 6714, 6822.
# usage: s6d.py SEED MAXSECONDS
import sys, time, random
import uc2 as uc
import fam2 as F
import firstk

S17 = {(10, 4, 4, 2, 2): 7102, (10, 6, 2, 2, 2): 6714, (12, 4, 2, 2, 2): 6822}
ST = {}
def bump(k, v=1): ST[k] = ST.get(k, 0) + v
def top(k, v): ST[k] = max(ST.get(k, 0), v)

def check(A, n):
    s = F.check(A, n)                       # the assertions of my first look too
    info = s["info"]
    has17 = False; first_kind = False
    for x, (ds, mins) in info.items():
        g = [d for d in ds if d % 5]
        if g:
            gm = min(g)
            assert all(d % gm == 0 for d in g)
            if set(uc.factor(gm)) == {7, 17}:
                has17 = True
                if len(mins) == 2 and any(set(uc.factor(e)) == {5} for e in mins):
                    first_kind = True
    bump("multisets counted")
    if has17:
        bump("with a signing of g = 17^b 7^l")
        assert s["p7"] == 0 and s["aA"] <= 94, ("6 (d): kind 17", A, n, s["p7"], s["aA"])
        top("largest |A(A)| beside a signing of kind 17", s["aA"])
    if first_kind and s["list5"] in S17:
        bump("with the first kind under %s" % (s["list5"],))
        assert s["nprime"] + s["exc"] <= S17[s["list5"]], ("6 (d): the sums", A, n)
        top("largest |N'| + |Exc| with the first kind under %s" % (s["list5"],), s["nprime"] + s["exc"])
    return s

if __name__ == "__main__":
    seed = int(sys.argv[1]); maxsec = float(sys.argv[2])
    rnd = random.Random(seed); t0 = time.time()
    bases = []
    for lst, kinds in (((10, 4, 4, 2, 2), ("six",)), ((10, 6, 2, 2, 2), ("six",)), ((12, 4, 2, 2, 2), ("G", "H"))):
        for kind in kinds:
            for keep in (True, False):
                bases.append(F.base_first(lst, kind, rnd, keep)[1])
            bases.append(F.base(lst, kind, rnd, "K", "T")[1])
    for lst in ((10, 4, 4, 2, 2), (10, 6, 2, 2, 2), (12, 4, 2, 2, 2), (14, 2, 2, 2, 2)):
        bases.append(firstk.build(lst, rnd))
    # kind 17 beside structures of 11 and 13 that give many signings at divisors prime to 15 (to press 94)
    for res in list(bases[:6]):
        r = dict(res)
        r11 = [0] * 22
        for t in range(22): r11[t] = t % 11
        r[11] = r11
        bases.append(r)
    for res in bases:
        A, n = F.crt(res); check(A, n)
    while time.time() - t0 < maxsec:
        res = F.perturb(rnd.choice(bases), rnd, rnd.choice([1, 1, 2]))
        A, n = F.crt(res); check(A, n)
    print("MODE s6d seed %d: %.0f s; no assertion failed" % (seed, time.time() - t0))
    for k in sorted(ST):
        print("  %s: %d" % (k, ST[k]))
