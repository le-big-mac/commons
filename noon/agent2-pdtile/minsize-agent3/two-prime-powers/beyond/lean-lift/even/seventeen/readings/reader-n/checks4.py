# Reader's checks for the paragraph on moduli divisible by 4.
# (1) T17's nine conditions for the reduction modulo 255255 of the multiset on Z_1021020, read off the residues.
# (2) The criterion "bad at 4e, e odd, iff, with the elements that are 2 or 3 modulo 4 taking the opposite sign, the even
#     elements vanish at e and the odd elements vanish at e, separately": the set of signings bad at 4e from the
#     definition (gramcount's Gram test at the divisor 4e) against the set that the criterion gives (Gram tests at e of
#     the even elements and of the odd elements), for every odd e, for the multiset and for random multisets.
# (3) Where the 1848 come from: the signings that are bad AND whose twist by the parities is bad, modulo 255255, at
#     the SAME divisor e (even part and odd part vanish separately at e), turned by the opposite signs of (2).
import sys
from collections import Counter
import numpy as np
from gramcount import gram, divisors, signings

B4 = [51045, 76860, 85080, 125125, 132132, 221220, 442440, 443940, 624624, 663660, 667590, 730800, 811020, 884880, 888888, 906906, 922460]
L = 255255


def conditions(B):
    out = []
    cl = {p: Counter(b % p for b in B) for p in (3, 5, 7, 11, 13, 17)}
    sizes = {p: tuple(sorted(cl[p].values(), reverse=True)) for p in cl}
    out.append(('classes modulo 3, 5, 7, 11, 13, 17', sizes))
    single = {p: [j for j, b in enumerate(B) if cl[p][b % p] == 1] for p in cl}
    big = {p: [j for j, b in enumerate(B) if cl[p][b % p] > 1] for p in cl}
    u = single[3]
    out.append(('(i)', sizes[3] == (15, 1, 1)))
    out.append(('(ii)', sizes[5] == (13, 1, 1, 1, 1)))
    out.append(('(iii)', sizes[7] == (11,) + (1,) * 6))
    out.append(('(iv)', sizes[11] == (7,) + (1,) * 10))
    out.append(('(v)', sizes[13] == (5,) + (1,) * 12))
    out.append(('(vi)', sizes[17] == (1,) * 17))
    out.append(('(vii) twelve different', len(set(u) | set(single[5]) | set(single[7])) == 12))
    out.append(('(viii) sixteen different', len(set(u) | set(single[5]) | set(single[11])) == 16))
    out.append(('(ix) not both of u in the class of five of 13', not all(j in big[13] for j in u)))
    out.append(('positions: u, S5, S7, class of seven of 11, class of five of 13', (u, single[5], single[7], big[11], big[13])))
    return out


def bad_at(B, d, S):
    if not B:
        return np.ones(len(S), dtype=bool)
    G = gram(B, d).astype(np.float64)
    return ~np.any(S @ G, axis=1)


def criterion_test(B, n, label, quiet=False):
    m = len(B)
    S = signings(m, 0, 1 << m)
    rho = np.array([-1.0 if b % 4 in (2, 3) else 1.0 for b in B])
    ev = [j for j, b in enumerate(B) if b % 2 == 0]
    od = [j for j, b in enumerate(B) if b % 2 == 1]
    S2 = S * rho
    odd = n
    while odd % 2 == 0:
        odd //= 2
    ndiff = 0
    tot = 0
    for e in divisors(odd):
        from_def = bad_at(B, 4 * e, S)
        Ge = gram([B[j] for j in ev], e).astype(np.float64) if ev else None
        Go = gram([B[j] for j in od], e).astype(np.float64) if od else None
        crit = np.ones(1 << m, dtype=bool)
        if ev:
            crit &= ~np.any(S2[:, ev] @ Ge, axis=1)
        if od:
            crit &= ~np.any(S2[:, od] @ Go, axis=1)
        if not np.array_equal(from_def, crit):
            ndiff += 1
        tot += int(from_def.sum())
    if not quiet:
        print(f"{label}: criterion at 4e against the definition for {len(divisors(odd))} odd e: divisors where the two sets differ: {ndiff}; signings bad at 4e, summed over e: {tot}")
    return ndiff, tot


if __name__ == '__main__':
    red = [b % L for b in B4]
    print("reduction modulo 255255:", sorted(red))
    for name, val in conditions(red):
        print("  ", name, ":", val)
    print("modulo 4:", [b % 4 for b in B4])
    criterion_test(B4, 4 * L, "the multiset on Z_1021020")
    # (3)
    m = 17
    S = signings(m, 0, 1 << m)
    pi = np.array([-1.0 if b % 2 else 1.0 for b in B4])
    rho = np.array([-1.0 if b % 4 in (2, 3) else 1.0 for b in B4])
    w = (1 << np.arange(m)).astype(np.int64)
    badL = np.zeros(1 << m, dtype=bool)
    same = np.zeros(1 << m, dtype=bool)     # bad at e and the twist bad at the same e
    Spi = S * pi
    for e in divisors(L):
        G = gram(red, e).astype(np.float64)
        a = ~np.any(S @ G, axis=1)
        b = ~np.any(Spi @ G, axis=1)
        badL |= a
        same |= a & b
    def code(X):
        return ((X < 0).astype(np.int64) @ w)
    badset = set(code(S[badL]).tolist())
    tw = set(code(Spi[badL]).tolist())
    overlap = badset & tw
    sameset = set(code(S[same]).tolist())
    back = set(code(S[same] * rho).tolist())
    four = np.zeros(1 << m, dtype=bool)
    for e in divisors(L):
        four |= bad_at(B4, 4 * e, S)
    fourset = set(code(S[four]).tolist())
    print(f"bad modulo 255255: {len(badset)}; overlap with the twist by the parities: {len(overlap)}; of these bad at the SAME divisor as their twist: {len(sameset & overlap)} (signings bad at one divisor with their twist: {len(sameset)})")
    print(f"signings bad at some 4e: {len(fourset)}; equal to the same-divisor overlap turned by the opposite signs on 2, 3 mod 4: {fourset == back}; of them already bad at a divisor of 510510: {len(fourset & (badset | tw))}")
    # random multisets on small moduli divisible by 4
    rng = np.random.default_rng(2026)
    bad = 0
    trials = 0
    nonempty = 0
    for n in (12, 20, 60, 36, 180, 420, 100):
        for _ in range(30):
            mm = int(rng.integers(4, 11))
            B = [int(x) for x in rng.integers(0, n, size=mm)]
            trials += 1
            nd, tot = criterion_test(B, n, '', quiet=True)
            bad += 1 if nd else 0
            nonempty += 1 if tot else 0
    print(f"random multisets (4 to 10 elements on Z_12, Z_20, Z_36, Z_60, Z_100, Z_180, Z_420): {trials} multisets, of which {nonempty} have a signing bad at some 4e; with a difference between criterion and definition at some 4e: {bad}")
