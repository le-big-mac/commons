# Referee's recomputation of the sums of par. 6 from the text's definitions of the weights.
# Method (mine, not the first text's N-table): the "C-form" weight of a pattern is  2^-(G-1) * prod_p 2^-(p-2).
# Sum of C-form weights over a family given by allowed ranks: with  Cg(g) = prod_p (1 + J(p,g) 2^-(p-2)) - 1
# (patterns with G <= g; J = number of allowed ranks j with 1+(j-1)(p-1) <= g),
#   total = sum over odd g of  Cg(g) * (3/4) * 2^-(g-1)      (Abel summation of 2^-(g-1) (Cg(g) - Cg(g-2))).
# Rigorous upper bound: primes > PMAX enter through a factor exp((1+g/PMAX) (4/3) 2^-PMAX); the terms g > GMAX are
# below the last term (consecutive terms have quotient < 1.94/4).  Lower bound: the truncated sum.
# Then every pattern with C-form weight >= 2^-E is listed one by one with the text's weight in each shape, and the
# patterns not listed are bounded by (rigorous total of the family) - (C-form weights listed).
import sys
from fractions import Fraction as Fr
from math import exp

PMAX = 97
GMAX = 301
E = int(sys.argv[1]) if len(sys.argv) > 1 else 44
PR = [p for p in range(3, PMAX + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]


def J(p, g, cap=None):
    j = 1 + (g - 1) // (p - 1)
    if cap is not None and p in cap:
        j = min(j, cap[p])
    return j


def family_total(cap=None, squarefree=False):
    """(lower, upper) for the sum of C-form weights over the patterns with rank of p at most cap[p] (0 = absent)"""
    lo = Fr(0)
    up = Fr(0)
    last = None
    for g in range(1, GMAX + 1, 2):
        prod = Fr(1)
        for p in PR:
            j = 1 if squarefree else J(p, g, cap)
            if cap is not None and cap.get(p, 1) == 0:
                j = 0
            prod *= 1 + Fr(j, 2 ** (p - 2))
        tail = Fr(exp((1 + g / PMAX) * (4 / 3) * 2.0 ** (-PMAX)) + 1e-15).limit_denominator(10 ** 18) + Fr(1, 10 ** 17)
        # tail >= true factor of the primes > PMAX (float exp rounded up generously)
        term_lo = (prod - 1) * Fr(3, 4) / 2 ** (g - 1)
        term_up = (prod * tail - 1) * Fr(3, 4) / 2 ** (g - 1)
        if squarefree:
            # G = 1 only: the sum is Cg(1)
            return prod - 1, prod * tail - 1
        lo += term_lo
        up += term_up
        last = term_up
    return lo, up + last


def patterns(E):
    """all patterns with (G-1) + sum(p-2) <= E, as tuples ((p, j), ...)"""
    out = []

    def rec(i, chosen, cost):
        if chosen:
            slack = E - cost
            # ranks
            def rk(k, cur):
                if k == len(chosen):
                    out.append(tuple(cur))
                    return
                p = chosen[k]
                for j in range(1, 2 + slack // (p - 1)):
                    cur.append((p, j))
                    rk(k + 1, cur)
                    cur.pop()
            rk(0, [])
        for t in range(i, len(PR)):
            p = PR[t]
            if cost + p - 2 > E:
                break
            rec(t + 1, chosen + [p], cost + p - 2)

    rec(0, [], 0)
    return out


def G_of(pat):
    return max(1 + (j - 1) * (p - 1) for p, j in pat)


def cform(pat):
    w = Fr(1, 2 ** (G_of(pat) - 1))
    for p, j in pat:
        w /= 2 ** (p - 2)
    return w


def base(pat, five=Fr(257, 32768)):
    if len(pat) == 1:
        p, j = pat[0]
        if (p, j) == (3, 1):
            return Fr(17, 128)
        if (p, j) == (5, 1):
            return five
        return Fr(1, 2 ** (G_of(pat) - 1) * 4 ** (p - 2))
    return cform(pat)


def cc(n):
    from math import comb
    return Fr(comb(n, n // 2), 2 ** n)


def w_1b(pat, sub=None):
    w = base(pat)
    d = dict(pat)
    if pat == ((3, 2),):
        w = Fr(17, 512)
    if len(pat) == 2 and d.get(3) == 1:
        p = [q for q in d if q != 3][0]
        if d[p] == 1:
            w = Fr(5, 4 ** (p - 1))
    if sub == (2, 2):
        if pat == ((3, 1),):
            w = Fr(1, 8)
        if pat == ((3, 1), (5, 1)):
            w = Fr(3, 256)
    elif sub is not None:
        if pat == ((3, 1),) and sub != (4, 4):
            w = Fr(1, 8)
        if len(pat) == 1 and pat[0][0] == 3 and pat[0][1] >= 2:
            w = w * 4 * cc(sub[0]) * cc(sub[1])
    return w


def w_1c(pat):
    d = dict(pat)
    if 3 not in d:
        return base(pat)
    G3 = 1 + 2 * (d[3] - 1)
    G = max(G_of(pat), G3 + 1)
    if len(pat) == 1:
        return Fr(1, 2 ** (G - 1) * 4)
    w = Fr(1, 2 ** (G - 1))
    for p, j in pat:
        w /= 2 ** (p - 2)
    return w


def is_pow3(pat):
    return len(pat) == 1 and pat[0][0] == 3


def main():
    pats = patterns(E)
    print("E = %d: %d patterns listed one by one (C-form weight >= 2^-%d); primes to %d, G to %d" % (E, len(pats), E, PMAX, GMAX))
    tot_all = family_total()
    tot_no3 = family_total(cap={3: 0})
    tot_r1 = family_total(cap={3: 1})
    tot_sf = family_total(squarefree=True)
    print("rigorous totals of C-form weights (lower, upper): all %.12f %.12f; no 3: %.12f %.12f; rank of 3 <= 1: %.12f %.12f; squarefree %.12f %.12f" % (
        float(tot_all[0]), float(tot_all[1]), float(tot_no3[0]), float(tot_no3[1]), float(tot_r1[0]), float(tot_r1[1]),
        float(tot_sf[0]), float(tot_sf[1])))

    def total(weight, member=lambda pat: True, fam=tot_all, fam_member=lambda pat: True):
        """sum over the listed members of weight, plus the bound for the patterns of the family that are not listed
        (those count with their C-form weight if `member` could hold for them: we count them all)."""
        listed = Fr(0)
        cf = Fr(0)
        for pat in pats:
            if fam_member(pat):
                cf += cform(pat)
                if member(pat):
                    listed += weight(pat)
        rest_up = fam[1] - cf
        assert rest_up >= 0
        return listed, listed + rest_up

    def show(name, res, claim=None):
        lo, up = res
        s = "%-66s listed %.9f   rigorous upper bound %.9f" % (name, float(lo), float(up))
        if claim is not None:
            s += "   text: < %s   %s" % (claim, "OK" if up < Fr(claim) else "TEXT'S NUMBER NOT CONFIRMED")
        print(s)

    no3 = lambda pat: 3 not in dict(pat)
    r1 = lambda pat: dict(pat).get(3, 0) <= 1
    sf = lambda pat: all(j == 1 for p, j in pat)
    b64 = lambda pat: base(pat, five=Fr(1, 64))

    print("--- 6a (pattern 5 at 1/64)")
    show("all patterns", total(b64), "0.363642")
    show("prime powers only", total(b64, member=lambda pat: len(pat) == 1), "0.233810")
    show("composites only", total(b64, member=lambda pat: len(pat) >= 2), "0.129779")
    show("all but the pattern 3", total(b64, member=lambda pat: pat != ((3, 1),)), "0.230830")
    show("rank of 3 at most 1", total(b64, fam=tot_r1, fam_member=r1), "0.241409")
    show("without the prime 3", total(b64, fam=tot_no3, fam_member=no3), "0.022450")
    show("squarefree patterns", total(b64, fam=tot_sf, fam_member=sf), "0.235296")

    def sfEE(pat):
        d = dict(pat)
        if len(pat) == 2 and d.get(3) == 1:
            p = [q for q in d if q != 3][0]
            return Fr(5, 4 ** (p - 1))
        return b64(pat)
    show("squarefree, Lemma P' for the patterns 3p", total(sfEE, fam=tot_sf, fam_member=sf), "0.176688")
    show("squarefree without the pattern 3", total(b64, member=lambda pat: pat != ((3, 1),), fam=tot_sf, fam_member=sf), "0.102484")

    print("--- 6b (pattern 5 at 257/32768)")
    show("all, pattern 5 at 257/32768", total(base), "0.355863")
    show("(0) no live level of 3", total(base, fam=tot_no3, fam_member=no3), "0.014671")
    show("(1a) silent: pattern 3 absent", total(base, member=lambda pat: pat != ((3, 1),)), "0.223051")
    show("(1b)", total(w_1b), "0.267958")
    show("(1b) and no second live level (rank of 3 <= 1, base weights)", total(base, fam=tot_r1, fam_member=r1), "0.233630")
    show("(1b) and n1 = n2 = 2", total(lambda pat: w_1b(pat, (2, 2))), "0.252332")
    show("(1b) and (4,4)", total(lambda pat: w_1b(pat, (4, 4))), "0.244316")
    show("(1b) and (4,2)", total(lambda pat: w_1b(pat, (4, 2))), "0.246636")
    show("(1c)", total(w_1c), "0.248953")
    show("(1b) with (M): 15 at 1/256", total(lambda pat: Fr(1, 256) if pat == ((3, 1), (5, 1)) else w_1b(pat)), "0.252334")
    show("(1b), rank of 3 <= 1, WITH the weights of (1b) (not used by the text)", total(w_1b, fam=tot_r1, fam_member=r1))

    print("--- part F(4): powers of 3 apart")
    # exact sums over the powers of 3 (geometric)
    p3 = {}
    p3['base'] = Fr(17, 128) + Fr(1, 16) / (1 - Fr(1, 4))          # 17/128 + 1/16 + 1/64 + ...
    p3['1a'] = Fr(1, 16) / (1 - Fr(1, 4))
    p3['1b'] = Fr(17, 128) + Fr(17, 512) + Fr(1, 64) / (1 - Fr(1, 4))
    p3['1b22'] = Fr(1, 8) + Fr(17, 512) + Fr(1, 64) / (1 - Fr(1, 4))
    p3['1b44'] = Fr(17, 128) + Fr(9, 16) * (Fr(17, 512) + Fr(1, 48))
    p3['1b42'] = Fr(1, 8) + Fr(3, 4) * (Fr(17, 512) + Fr(1, 48))
    p3['1c'] = Fr(1, 8) / (1 - Fr(1, 4))
    for k, v in p3.items():
        print("   powers of 3, weights of %s: %s = %.9f" % (k, v, float(v)))
    # check the geometric sums against the listed patterns
    for key, wf in (('1b', w_1b), ('1c', w_1c), ('base', base)):
        s = sum(wf(pat) for pat in pats if is_pow3(pat))
        print("   listed powers of 3 (%s): %.12f (the closed form minus this: %.3e)" % (key, float(s), float(p3[key] - s)))
    non3 = lambda pat: not is_pow3(pat)
    rows = [
        ("(0)", total(base, fam=tot_no3, fam_member=no3), None),
        ("(1a)", total(base, member=non3), p3['1a']),
        ("(1b)", total(w_1b, member=non3), p3['1b']),
        ("(1b) no second level, text's weights", total(base, member=non3, fam=tot_r1, fam_member=r1), Fr(17, 128)),
        ("(1b) n1=n2=2", total(lambda pat: w_1b(pat, (2, 2)), member=non3), p3['1b22']),
        ("(1b) (4,4)", total(lambda pat: w_1b(pat, (4, 4)), member=non3), p3['1b44']),
        ("(1b) (4,2)", total(lambda pat: w_1b(pat, (4, 2)), member=non3), p3['1b42']),
        ("(1c)", total(w_1c, member=non3), p3['1c']),
    ]
    print("   shape | text's powers of 3 | all other patterns (rigorous upper bound) | text's constant | with (X): 1 + min(1/6, powers of 3) + others")
    for name, res, pw in rows:
        others = res[1]
        if pw is None:
            print("   %-40s  -          others %.9f   text 1 + %.9f   with (X): %.9f" % (name, float(others), float(others), 1 + float(others)))
        else:
            print("   %-40s  %.9f  others %.9f   text 1 + %.9f = %.9f   with (X): %.9f" % (
                name, float(pw), float(others), float(pw + others), 1 + float(pw + others), 1 + float(min(Fr(1, 6), pw) + others)))
    print("   sqrt(pi/2) = 1.2533141373155...")

    print("--- the largest weights in (1b) and (1c)")
    top = sorted(((w_1b(pat), pat) for pat in pats), reverse=True)[:16]
    print("   (1b):", ", ".join("%s:%s" % ("*".join("%d^%d" % pj for pj in pat), w) for w, pat in top))
    top = sorted(((w_1c(pat), pat) for pat in pats), reverse=True)[:16]
    print("   (1c):", ", ".join("%s:%s" % ("*".join("%d^%d" % pj for pj in pat), w) for w, pat in top))

    # N-table of the first text, from the list: cnt(N) for small N, and the sums restricted to N <= 61, N <= 33
    from collections import Counter
    cntN = Counter(G_of(pat) + max(p for p, j in pat) - 1 for pat in pats)
    print("--- cnt(N) from my list (complete for N with 2N-5 <= E roughly):", [(N, cntN[N]) for N in range(3, 23, 2)])
    old = sum(Fr(1, 2 ** (G_of(pat) + max(p for p, j in pat) - 3)) for pat in pats)
    print("   first text's weights 2^-(N-2) over my list: %.9f (first text: Sigma_1 in (1.191896, 1.191951))" % float(old))
    for NM in (19, 33, 61):
        s = sum(b64(pat) for pat in pats if G_of(pat) + max(p for p, j in pat) - 1 <= NM)
        n = sum(1 for pat in pats if G_of(pat) + max(p for p, j in pat) - 1 <= NM)
        print("   base weights (5 at 1/64), N <= %d: %d listed patterns, sum %.12f" % (NM, n, float(s)))


main()
