# Task B: my part's clauses on moduli divisible by 3.  usage: mod3.py SEED MAXSECONDS
# (i) every set of my part (N', D, M, Exc, A(A), T(A,i), the signings of Fact T'') is defined by divisors prime to 3, and
#     badness at such a d depends on the residues modulo d only: so the clauses AS DEFINED cannot change when 3 or 9 is
#     put into the modulus.  Confirmed here: fam2.check (all its assertions) on the multiset with 3, and its numbers
#     equal to those of the multiset without 3.
# (ii) the WIDE readings (a divisor divisible by 3 let in) counted with all divisors.
import sys, time, random
from dlib import *
import fam3, firstk
seed = int(sys.argv[1]); maxsec = float(sys.argv[2]); rnd = random.Random(seed); t0 = time.time()
ST = {}
def bump(k, v=1): ST[k] = ST.get(k, 0) + v
def top(k, v): ST[k] = max(ST.get(k, 0), v)
shown = set()

def three_residues(res, q3):
    """residues modulo 3 or 9, laid to make signings bad at divisors divisible by 3"""
    q5 = [q for q in res if q % 5 == 0][0]
    cls5 = {}
    for j in range(22): cls5.setdefault(res[q5][j] % 5, []).append(j)
    u = rnd.random()
    r = [0] * 22
    if u < 0.2:      # classes (18,2,2), (8,8,6), (20,1,1) at random places
        r = by_sizes(rnd.choice([(18, 2, 2), (8, 8, 6), (20, 1, 1), (10, 6, 6), (12, 8, 2)]), rnd, rperm(rnd))
    elif u < 0.4:    # the same along the classes of 5
        order = [j for c in sorted(cls5.values(), key=len) for j in c]
        r = by_sizes(rnd.choice([(2, 2, 18), (2, 18, 2), (6, 8, 8), (1, 1, 20)]), rnd, order)
    elif u < 0.7:    # in every class of 5: two elements at residues 0, 1, the rest in pairs of equal residues;
                     # in one class of at least four elements: 0, 1, 2, 2 and pairs (a signing bad at 15 and not at 5)
        alt = rnd.choice([c for c in cls5.values() if len(c) >= 4])
        for c in cls5.values():
            head = [0, 1, 2, 2] if c is alt else [0, 1]
            for t, j in enumerate(c):
                r[j] = head[t] if t < len(head) else ((t - len(head)) // 2) % 3
    elif u < 0.85:   # every class of 5 in pairs of equal residues, the largest with 0, 1, 2, 0, 1, 2 first
        big = max(cls5.values(), key=len)
        for c in cls5.values():
            head = [0, 1, 2, 0, 1, 2] if c is big else []
            for t, j in enumerate(c):
                r[j] = head[t] if t < len(head) else ((t - len(head)) // 2) % 3
    else:
        r = [rnd.randrange(3) for _ in range(22)]
    if q3 == 9: r = [x + 3 * rnd.randrange(3) for x in r]
    return r

def wide(A, n, s, tag):
    lst, i = s["list5"], s["level5"]
    if lst not in F.LISTS: return
    bs = uc.bad_sets(A, n, only_prime_to_3=False)
    pure = set(bs[5 ** i].tolist())
    p5all = set()
    for d, arr in bs.items():
        if set(uc.factor(d)) == {5}: p5all |= set(arr.tolist())
    # W1: Fact T'' with e'' prime to 5 only
    w1 = set()
    for d, arr in bs.items():
        if F.v5(d) == i and d != 5 ** i and d % 3 == 0: w1 |= set(arr.tolist())
    w1 -= pure
    if w1:
        bump("W1 multisets with signings outside sum 0 bad at 5^i e'' (3 | e'') and not at 5^i, under %s" % (lst,))
        top("W1 most such signings (all signs) under %s" % (lst,), 2 * len(w1))
        if lst not in ((12, 4, 2, 2, 2), (14, 2, 2, 2, 2)) and ("W1", lst) not in shown:
            shown.add(("W1", lst))
            x = min(w1); print("W1 example under %s: A = %s on Z_%d; %d such signings; one of them: mask %d, sum %d, bad at %s" % (lst, A, n, 2 * len(w1), x, uc.sum_of(x, 22), [d for d, arr in bs.items() if x in set(arr.tolist())]))
    # W2: part 3's sentence: bad at some d with a higher power of 5 than 5^i (3 | d let in) and at no power of 5
    if lst[0] in (10, 12):
        w2 = set()
        for d, arr in bs.items():
            if F.v5(d) > i and d % 3 == 0: w2 |= set(arr.tolist())
        w2 -= p5all
        badsum = [x for x in w2 if abs(uc.sum_of(x, 22)) not in ((2,) if lst[0] == 10 else (2, 12))]
        if badsum:
            bump("W2 multisets with a signing bad at a d divisible by 3 with a higher power of 5, at no power of 5, and another |sum|, under %s" % (lst,))
            if ("W2", lst) not in shown:
                shown.add(("W2", lst)); x = min(badsum)
                print("W2 example under %s: A = %s on Z_%d; mask %d, sum %d, bad at %s" % (lst, A, n, x, uc.sum_of(x, 22), [d for d, arr in bs.items() if x in set(arr.tolist())]))
    # W3: N' taken over all divisors
    allbad = set()
    for d, arr in bs.items(): allbad |= set(arr.tolist())
    top("W3 most signings outside sum 0 bad at some divisor > 1 (3 let in) under %s" % (lst,), 2 * len(allbad))

def one(res, tag):
    q3 = rnd.choice([3, 3, 9])
    A0, n0 = F.crt(res)
    s0 = uc.summary(A0, n0)
    res3 = dict(res); res3[q3] = three_residues(res, q3)
    A, n = F.crt(res3)
    s = F.check(A, n)                       # every assertion of my first look, on the modulus with 3
    assert (s["nprime"], s["exc"], s["aA"], s["p5"], s["list5"], s["level5"]) == (s0["nprime"], s0["exc"], s0["aA"], s0["p5"], s0["list5"], s0["level5"]), (A, n)
    assert sorted(s["pairs"].items()) == sorted(s0["pairs"].items())
    bump("multisets on a modulus divisible by 3, fam2.check passed and numbers equal to those without 3")
    bump("... " + tag)
    if s["list5"] in F.LISTS: bump("... with the list %s" % (s["list5"],))
    if s["exc"]: bump("... with Exc not empty")
    wide(A, n, s, tag)

bases = [(r, "second or first kind built (first look's bases)") for nm, r, e in F.all_bases(random.Random(7)) if 17 not in r or rnd.random() < 0.25]
bases += [(r, "list at level 2, 49, Fact T'' placed (first look's bases)") for nm, r, e in fam3.new_bases(random.Random(8)) if 17 not in r]
for lst in ((10, 4, 4, 2, 2), (10, 6, 2, 2, 2), (12, 4, 2, 2, 2), (14, 2, 2, 2, 2)):
    bases.append((firstk.build(lst, rnd), "first kind at a higher power of 5"))
for A, n in (([1078, 3500, 4004, 4851, 4851, 5075, 6650, 7777, 7777, 8225, 8360, 8503, 9800, 14795, 15225, 16800, 17655, 18375, 19950, 20229, 21525, 24090], 25025),
             ([5551, 67977, 71435, 95480, 129220, 130403, 168630, 173355, 187005, 192829, 200655, 201025, 238425, 268576, 271502, 274428, 275825, 277354, 313040, 313225, 350625, 388025], 425425)):
    bases.append((to_res(A, n), "(14,2,2,2,2): kind (beta), and the two kinds together"))
# plain lists on Z_15, Z_75 (for the wide readings)
for lst in ((10, 4, 4, 2, 2), (10, 6, 2, 2, 2), (12, 4, 2, 2, 2), (14, 2, 2, 2, 2), (6, 6, 4, 4, 2)):
    bases.append(({5: by_sizes(lst, rnd)}, "the bare list at 5"))
    bases.append(({25: by_sizes(lst, rnd)}, "the bare list at 5"))
print("bases: %d" % len(bases)); sys.stdout.flush()
k = 0
while time.time() - t0 < maxsec:
    res, tag = bases[k % len(bases)]; k += 1
    if k > len(bases) and rnd.random() < 0.3: res = F.perturb(res, rnd, 1)
    one(res, tag)
print("MODE mod3 seed %d: %.0f s; no assertion failed" % (seed, time.time() - t0))
for kk in sorted(ST): print("  %s: %s" % (kk, ST[kk]))
