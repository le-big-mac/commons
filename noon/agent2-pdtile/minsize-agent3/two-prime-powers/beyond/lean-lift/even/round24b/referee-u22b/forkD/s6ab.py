# Statement 6 (a), (b) against exact counts.  usage: s6ab.py SEED MAXSECONDS
import sys, time, random
from dlib import *
seed = int(sys.argv[1]); maxsec = float(sys.argv[2]); rnd = random.Random(seed); t0 = time.time()
ST = {}
def bump(k, v=1): ST[k] = ST.get(k, 0) + v
def top(k, v): ST[k] = max(ST.get(k, 0), v)

S13 = [(10,) + (1,) * 12, (8, 3) + (1,) * 11, (6, 5) + (1,) * 11, (9, 2) + (1,) * 11, (7, 3, 2) + (1,) * 10, (4, 4, 4) + (1,) * 10, (5, 5, 2) + (1,) * 10, (7, 4) + (1,) * 11, (2,) * 11]
S17 = [(6,) + (1,) * 16, (4, 3) + (1,) * 15, (5, 2) + (1,) * 15, (3, 3, 2) + (1,) * 14, (3, 2, 2, 2) + (1,) * 13, (11, 11)]
S19 = [(4,) + (1,) * 18, (3, 2) + (1,) * 17, (2, 2, 2) + (1,) * 16, (18, 4), (11, 11)]
S7 = [(16,) + (1,) * 6, (4, 4, 4, 4, 2, 2, 2), (10,) + (2,) * 6, (22,), (12, 10), (8, 3, 3, 2, 2, 2, 2), (13, 4, 1, 1, 1, 1, 1), (11, 11), (6, 6, 6, 4)]
S11 = [(12,) + (1,) * 10, (2,) * 11, (22,), (11, 11), (6, 3, 3, 3) + (1,) * 7, (10, 3) + (1,) * 9, (8, 8, 6)]
S5 = [(6, 4, 4, 4, 4), (18, 1, 1, 1, 1), (22,), (10, 4, 4, 2, 2), (14, 2, 2, 2, 2), (11, 11)]
S3 = [(18, 2, 2), (8, 8, 6), (20, 1, 1), (22,), (11, 11)]
def lay(sizes):
    u = rnd.random()
    p = list(range(22))
    if u < 0.35: pass
    elif u < 0.5: p.reverse()
    elif u < 0.7:
        k = rnd.randrange(22); p = p[k:] + p[:k]
    else: rnd.shuffle(p)
    return by_sizes(sizes, rnd, p)

def only(d, ps):
    return all(p in ps for p in uc.factor(d))

def check_b(res, tag):
    A, n = F.crt(res)
    bs = uc.bad_sets(A, n, only_prime_to_3=False)
    bump("(b) multisets counted"); bump("(b) multisets counted, " + tag)
    nd = 0
    for d, arr in bs.items():
        if only(d, (13, 17, 19)):
            nd += 1
            assert len(arr) == 0, ("(b)", A, n, d)
        elif d % 3 and d % 5 and d % 7 and d % 11:
            raise AssertionError("divisor kind")
    bump("(b) divisors prime to 3.5.7.11 tested, each with no bad signing outside sum 0", nd)
    # second sentence: neither 7 nor 11 live => A(A) empty
    if not live_levels(A, n, 7) and not live_levels(A, n, 11):
        k = sum(len(arr) for d, arr in bs.items() if d % 3 and d % 5)
        bump("(b) multisets where neither 7 nor 11 has a live level (A(A) asserted empty)")
        if n % 7 == 0 or n % 11 == 0: bump("(b) of them on a modulus with 7 or 11")
        assert k == 0, ("(b) second sentence", A, n)
    else:
        k = sum(len(arr) for d, arr in bs.items() if d % 3 and d % 5)
        if k: bump("(b) multisets with 7 or 11 live and A(A) not empty (the count is not blind)")

def check_a(res, tag):
    A, n = F.crt(res)
    bs = uc.bad_sets(A, n, only_prime_to_3=False)
    f = uc.factor(n)
    bump("(a) multisets counted"); bump("(a) multisets counted, " + tag)
    for c in live_levels(A, n, 13):
        for l in live_levels(A, n, 7):
            for a in live_levels(A, n, 11):
                d = 13 ** c * 7 ** l * 11 ** a
                bump("(a) divisors 13^c 7^l 11^a with top levels live tested")
                X = set(bs[d].tolist()); Y = set(bs[13 ** c * 7 ** l].tolist())
                bump("(a) signings (first sign +) bad at 13^c 7^l 11^a with top levels live", len(X))
                assert X <= Y, ("(a)", A, n, d)
    # the branch itself, without 'live': bad at 13.7.11 and at 13.11 and not at 13.7
    for c in range(1, f.get(13, 0) + 1):
        for l in range(1, f.get(7, 0) + 1):
            for a in range(1, f.get(11, 0) + 1):
                d = 13 ** c * 7 ** l * 11 ** a
                X = set(bs[d].tolist()) - set(bs[13 ** c * 7 ** l].tolist())
                if X:
                    bump("(a) signings (first sign +) bad at 13^c 7^l 11^a and NOT at 13^c 7^l (some top level then not live)", len(X))
                    lv = (c in live_levels(A, n, 13), l in live_levels(A, n, 7), a in live_levels(A, n, 11))
                    bump("(a) ... by (13 live, 7 live, 11 live): %s" % (lv,), len(X))
                    assert not all(lv)

def branch_base(mod7=7, mod11=11):
    # 13: (10,1^12) with T = places 0..9, b_0 = 10; 11: T and b_0 in eleven classes, the other singles with b_0
    r13 = [0] * 10 + list(range(1, 13)); r11 = list(range(1, 11)) + [0] * 12
    if mod11 == 121: r11 = [t * 11 for t in range(1, 11)] + [0] * 12
    r7 = [0] * 22
    return {13: r13, mod11: r11, mod7: r7}

# (a): the branch and what lies near it
for rep in range(40):
    res = branch_base(rnd.choice([7, 49]), rnd.choice([11, 121]))
    q7 = [q for q in res if q % 7 == 0][0]
    k = rnd.choice([0, 0, 1, 2, 6, 7, 8, 12])
    for j in rnd.sample(range(22), k): res[q7][j] = rnd.randrange(q7)
    if rnd.random() < 0.3: res[q7] = lay(rnd.choice(S7))
    check_a(res, "the branch (10,1^12) at 13 with the eleven as (1^11) at 11, 7 laid in several ways")
print("(a) built: %.0f s" % (time.time() - t0)); sys.stdout.flush()
while time.time() - t0 < maxsec:
    u = rnd.random()
    if u < 0.35:
        res = {13: lay(rnd.choice(S13)), 7: lay(rnd.choice(S7)), 11: lay(rnd.choice(S11))}
        if rnd.random() < 0.3: res = F.perturb(res, rnd, rnd.choice([1, 2]))
        check_a(res, "structures of 13, 7, 11 from lists, laid in order, turned or at random")
    elif u < 0.5:
        res = branch_base(rnd.choice([7, 49]), 11)
        check_a(F.perturb(res, rnd, rnd.choice([1, 2, 3, 6])), "the branch with residues changed")
    else:
        ps = rnd.choice([(13, 17, 19), (13, 17), (13, 19), (17, 19), (13, 17, 19, 5), (13, 17, 7), (13, 19, 11), (13, 17, 19, 3), (13, 7, 11), (17, 5, 7), (13, 17, 3, 5), (169, 17), (13, 17, 19, 7, 11)])
        res = {}
        for p in ps:
            L = {13: S13, 169: S13, 17: S17, 19: S19, 7: S7, 11: S11, 5: S5, 3: S3}[p]
            sizes = rnd.choice(L)
            if p in (7, 11) and rnd.random() < 0.6: sizes = rnd.choice([(22,), (11, 11), (12, 10), (8, 8, 6), (6, 6, 6, 4)])
            res[p] = lay(sizes)
        if rnd.random() < 0.4: res = F.perturb(res, rnd, rnd.choice([1, 2]))
        check_b(res, "moduli with %s" % ("only 13, 17, 19" if all(p in (13, 17, 19, 169) for p in ps) else "13, 17, 19 beside 3, 5, 7 or 11"))
print("MODE s6ab seed %d: %.0f s; no assertion failed" % (seed, time.time() - t0))
for k in sorted(ST): print("  %s: %s" % (k, ST[k]))
