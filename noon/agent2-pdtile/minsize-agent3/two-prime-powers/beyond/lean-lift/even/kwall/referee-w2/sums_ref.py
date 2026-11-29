# Referee's sums, written from the definitions in root/one section 4 (patterns, G, N, the count) and kconst/one
# section 6 (base weights), and from W2's statement 4 (W) / e1's Lemma 3 (ii).  Not from the author's programs.
from fractions import Fraction as Fr
from collections import Counter

PR = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61]
NMAX = 33


def G_of(pat):
    return max(1 + (j - 1) * (p - 1) for p, j in pat.items())


def all_patterns(nmax):
    out = []
    ps = [p for p in PR if p <= nmax]

    def rec(i, cur):
        if i == len(ps):
            if cur:
                G = G_of(cur)
                N = G + max(cur) - 1
                if N <= nmax:
                    out.append((tuple(sorted(cur.items())), G, N))
            return
        p = ps[i]
        rec(i + 1, cur)
        j = 1
        while 1 + (j - 1) * (p - 1) + p - 1 <= nmax:
            cur[p] = j
            rec(i + 1, cur)
            j += 1
        cur.pop(p, None)

    rec(0, {})
    return out


def base(pat, G):
    pat = dict(pat)
    if len(pat) == 1:
        (p, j), = pat.items()
        if p == 3 and j == 1:
            return Fr(17, 128)
        if p == 5 and j == 1:
            return Fr(257, 32768)
        return Fr(1, 2 ** (G - 1)) * Fr(1, 4 ** (p - 2))
    w = Fr(1, 2 ** (G - 1))
    for p in pat:
        w *= Fr(1, 2 ** (p - 2))
    return w


def H(q):
    return Fr(1025, 524288) / 4 ** (q - 5)


def w_from_cases(q, G, p4=False, kmax_extra=12):
    """the weight of statement (W) computed as the maximum over k >= G of the bounds (N) and (C)."""
    best = Fr(0)
    for k in range(G, G + kmax_extra):
        lam = Fr(1, 2 ** (k - 1)) * Fr(1, 4 ** (q - 1))
        e0 = min(lam, Fr(257, 131072)) if q == 5 else lam
        c = e0 + H(q) * Fr(1, 2 ** (k - 1))
        if p4 and q == 5 and k == 1:
            c = Fr(1281, 524288)
        best = max(best, c)
        if k >= 2:
            best = max(best, Fr(1, 2 ** (k - 1)) * Fr(1, 4 ** (q - 2)) / 2)
    return best


def w_closed(q, G):
    if q == 5:
        return Fr(2053, 524288) if G == 1 else Fr(1, 2 ** (G - 1)) / 128
    if G == 1:
        return Fr(3073, 2048) / 4 ** (q - 1)
    return 2 * Fr(1, 2 ** (G - 1)) / 4 ** (q - 1)


def e1_weight(q, G):
    if q == 5 and G == 1:
        return Fr(257, 131072)
    return Fr(1, 2 ** (G - 1)) / 4 ** (q - 1)


pats = all_patterns(NMAX)
print('patterns with N <= 33:', len(pats))
cntN = Counter(N for _, _, N in pats)
print('cnt(N), N = 3..21:', [cntN[N] for N in range(3, 23, 2)])


# the count by the product formula of root/one section 4, for the tail 35 <= N <= 61
def J(q, g):
    return 1 + (g - 1) // (q - 1)


def upto(P, g):
    if g < 1:
        return 0
    x = J(P, g)
    for q in PR:
        if q < P:
            x *= 1 + J(q, g)
    return x


def cnt_formula(N):
    tot = 0
    for P in PR:
        g = N - P + 1
        if g >= 1:
            tot += upto(P, g) - upto(P, g - 1)
    return tot


assert all(cnt_formula(N) == cntN[N] for N in range(3, 35, 2)), 'formula against list'
mid = sum(Fr(cnt_formula(N), 2 ** (N - 2)) for N in range(35, 63, 2))
tail = mid + Fr(55, 10 ** 6)
print('formula agrees with the list for N <= 33; sum over 35 <= N <= 61 of cnt(N) 2^-(N-2) = %.3e; with 5.5e-5: %.7e' % (float(mid), float(tail)))

S_abs = S_w = S_e1 = S_two = S_P = S_wp4 = S_base1 = Fr(0)
n_abs = n_one = n_two = 0
parts = Counter()
for pat, G, N in pats:
    d = dict(pat)
    if list(d) == [3]:
        continue
    b = base(pat, G)
    assert b <= Fr(1, 2 ** (N - 2)), pat
    if 3 not in d:
        S_abs += b
        n_abs += 1
    elif d[3] == 1:
        others = [p for p in d if p != 3]
        if len(others) == 1:
            q = others[0]
            n_one += 1
            w = w_closed(q, G)
            assert w == w_from_cases(q, G), (pat, w, w_from_cases(q, G))
            assert w <= 2 * e1_weight(q, G) and w <= b and e1_weight(q, G) <= w
            S_w += w
            S_wp4 += w_from_cases(q, G, p4=True)
            S_e1 += e1_weight(q, G)
            S_P += Fr(5, 4 ** (q - 1)) if d[q] == 1 else b
            S_base1 += b
            if (q, d[q]) == (5, 1):
                parts['15'] += w - e1_weight(q, G)
            else:
                parts['other 3q^j'] += w - e1_weight(q, G)
        else:
            n_two += 1
            S_two += b
            if d == {3: 1, 5: 1, 7: 1}:
                print('weight of {3,5,7}:', b, ' half:', b / 2)
print('numbers of patterns: 3 absent %d; 3 at rank 1 with one more prime %d; with two or more %d' % (n_abs, n_one, n_two))
f = lambda x: '%.7f' % float(x)
print('3 absent, base weights:', f(S_abs))
print('3 q^j, weights (W):', f(S_w), ' e1 weights:', f(S_e1), ' ratio %.4f' % float(S_w / S_e1))
print('3 at rank 1, two or more primes, base:', f(S_two), ' half:', f(S_two / 2))
U2 = S_abs + S_w + S_two + tail
U1 = S_abs + S_e1 + S_two / 2 + tail
print('U_2 =', f(U2), '(%.10f)' % float(U2), ' U_1* =', f(U1), '(%.12f)' % float(U1))
print('U_2 exact:', U2)
print('U_2 with Proposition 4 (15 at max(1281/524288, 1/256, 3073/1048576)):', f(S_abs + S_wp4 + S_two + tail),
      ' weight of 15 then:', w_from_cases(5, 1, p4=True))
print('with the first text\'s weights for 3 at rank 1 (P\' for 3p, base otherwise):', f(S_abs + S_P + S_two + tail),
      '  sum of those weights:', f(S_P + S_two))
print('U_2 - U_1* =', f(U2 - U1), ' of it: 15:', f(parts['15']), ' two primes or more:', f(S_two / 2), ' other 3 q^j:', f(parts['other 3q^j']))
w15 = Fr(2053, 524288)
print('(h1) 15 at 257/131072:', f(U2 - w15 + Fr(257, 131072)))
print('(h3) half base for two or more:', f(U2 - S_two / 2))
print('(h1)+(h3):', f(U2 - w15 + Fr(257, 131072) - S_two / 2))
print('15 at 3073/1048576:', f(U2 - w15 + Fr(3073, 1048576)))
print('w(5,1) =', w_closed(5, 1), float(w_closed(5, 1)), ' w(7,1) =', w_closed(7, 1), ' Hhat_q/4^-(q-1) =', H(7) * 4 ** 6)
print('1281/524288 =', float(Fr(1281, 524288)), ' 1025/524288 + 1/2048 =', Fr(1025, 524288) + Fr(1, 2048),
      ' 257/131072 + 1025/524288 =', Fr(257, 131072) + Fr(1025, 524288))
