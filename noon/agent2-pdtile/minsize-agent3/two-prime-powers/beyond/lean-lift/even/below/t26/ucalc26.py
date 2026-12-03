# ucalc26.py : U(m) of R's Statement 3, formed from the formulas of R's part 1 and Statement 3 (exact fractions).
#   pattern e : a nonempty set of odd primes other than 3, each with a rank j_p >= 1; q its largest prime
#   s(e) = max_p (j_p - 1)(p - 1);  kappa(e) = s(e) + q - 1;  kappa+(e) = kappa(e) for one prime, kappa(e) + 1 for more
#   need(e) = q + 2 s(e), and q + 1 if e has two or more primes and s(e) = 0
#   T3(e, m) = 2^(1 - kappa+) * cstar(m - 2 kappa+ + 2),  cstar(r) = C(r, floor(r/2))/2^r for r >= 1, 1/2 for r <= 0
#   U(m) = floor(2^m * sum over the patterns prime to 3 with need(e) <= m of T3(e, m))
from fractions import Fraction
from math import comb


def odd_primes_not3(n):
    return [p for p in range(5, n + 1, 2) if all(p % d for d in range(3, int(p ** 0.5) + 1, 2)) and p % 3]


def cstar(r):
    return Fraction(comb(r, r // 2), 2 ** r) if r >= 1 else Fraction(1, 2)


def patterns(m):
    """all patterns prime to 3 with need(e) <= m, as tuples of (p, j_p)"""
    ps = odd_primes_not3(m)
    out = []
    for iq, q in enumerate(ps):
        smax = (m - q) // 2
        if smax < 0:
            continue
        below = ps[:iq]

        def rec(i, chosen):
            if i == len(below):
                for jq in range(1, 2 + smax // (q - 1)):
                    e = chosen + [(q, jq)]
                    s = max((j - 1) * (p - 1) for p, j in e)
                    need = q + 2 * s
                    if len(e) >= 2 and s == 0:
                        need = q + 1
                    if need <= m:
                        out.append(tuple(e))
                return
            p = below[i]
            rec(i + 1, chosen)
            for j in range(1, 2 + smax // (p - 1)):
                rec(i + 1, chosen + [(p, j)])
        rec(0, [])
    return out


def U(m, frac=False):
    tot = Fraction(0)
    pats = patterns(m)
    for e in pats:
        q = max(p for p, j in e)
        s = max((j - 1) * (p - 1) for p, j in e)
        kap = s + q - 1
        kp = kap if len(e) == 1 else kap + 1
        tot += Fraction(1, 2 ** (kp - 1)) * cstar(m - 2 * kp + 2) if kp >= 1 else 0
    v = 2 ** m * tot
    if frac:
        return v
    return v.numerator // v.denominator, len(pats)


if __name__ == '__main__':
    import inputs26
    ru, rc = inputs26.r_u_list()
    ok = True
    for m in range(5, 43, 2):
        u, c = U(m)
        tag = ''
        if m in ru:
            same = (u == ru[m] and c == rc[m])
            ok = ok and same
            tag = 'as R prints it' if same else 'DIFFERS from R: %d from %d patterns' % (ru[m], rc[m])
        else:
            tag = 'not printed in R'
        print('U(%d) = %d from %d patterns; even: %s; %s' % (m, u, c, u % 2 == 0, tag))
    print('RESULT ucalc: all 18 printed numbers and pattern counts agree:', ok)
