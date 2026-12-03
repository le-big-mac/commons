# adds the clause-by-clause checks of Statement 3 ((i), (ii), (iii)) to analyze, and a family 'two' (unions of cosets of
# the subgroups of prime order: bad signings at fully live divisors with two primes). The earlier checks are not touched.
s = open('rbcount.py').read()
a = "    st.eq('(T) Bad = N u II u III', np.array_equal(Bad, Nset | II | III), info)\n"
assert s.count(a) == 1
s = s.replace(a, a + "    live_checks(n, B, bad, st, info, Nset, F0)\n")
b = "_ue = {}\n"
assert s.count(b) == 1
s = s.replace(b, '''def prime_factors(d):
    out = []
    p = 2
    while d > 1:
        if d % p == 0:
            out.append(p)
            while d % p == 0:
                d //= p
        p += 1
    return out


def vp(d, p):
    v = 0
    while d % p == 0:
        d //= p
        v += 1
    return v


def live_checks(n, B, bad, st, info, Nset, F0):
    """Statement 3 from its definitions (part 1 of the text, from Q2 and R3): cells, p-full, fully live, live levels,
    rank, pattern; (i), (ii), (iii)."""
    m = len(B)
    live = {}
    for p in prime_factors(n):
        lv = []
        for i in range(1, vp(n, p) + 1):
            cl = {}
            for b in B:
                cl.setdefault(b % p ** (i - 1), set()).add(b % p ** i)
            if any(len(v) == p for v in cl.values()):
                lv.append(i)
        live[p] = lv
    fl = []
    pats = {}
    for d in bad:
        if d == 1:
            continue
        ps = prime_factors(d)
        g = 1
        for p in ps:
            g *= p
        d0 = d // g
        cells = {}
        for b in B:
            c = b % d0
            cells.setdefault(c, []).append(((b - c) // d0) % g)
        full = all(any(len({k % p for k in ks}) == p for ks in cells.values()) for p in ps)
        if not full:
            continue
        fl.append(d)
        ok = all(vp(d, p) in live[p] for p in ps)
        st.eq('St.3 (ii): for a fully live d the level v_p(d) is live for every prime of d', ok, info)
        if not ok:
            continue
        pat = tuple((p, live[p].index(vp(d, p)) + 1) for p in ps)
        pats[d] = pat
        q = max(p for p, j in pat)
        sv = max((j - 1) * (p - 1) for p, j in pat)
        need = q + 2 * sv
        if len(pat) >= 2 and sv == 0:
            need = q + 1
        kap = sv + q - 1 + (1 if len(pat) >= 2 else 0)
        T3 = Fraction(2, 2 ** kap) * cstar(m - 2 * kap + 2)
        nb = cnt(bad[d])
        kind = ('prime to 3' if d % 3 else 'divisible by 3') + (', one prime' if len(pat) == 1 else ', two or more primes')
        st.rec('St.3 (iii): signings bad at a fully live d against 2^m T3, ' + kind, nb, 2 ** m * T3 if m >= need else 0, info)
        if m < need:
            st.rec('St.3 (iii): m < need(e): signings bad at d (must be 0), ' + kind, nb, 0, info)
    st.eq('St.3 (ii): different fully live divisors have different patterns', len(set(pats.values())) == len(pats), info)
    cover = np.zeros(1 << m, dtype=bool)
    for d in fl:
        if d % 3:
            cover |= bad[d]
    target = Nset if m % 2 else (Nset & ~F0)
    st.eq("St.3 (i): every signing of N(B) (odd m; of N'(B), even m) is bad at a fully live d prime to 3, " + ('odd m' if m % 2 else 'even m'),
          not (target & ~cover).any(), info)
    st.rec("St.3 (i): number of signings of N(B) resp. N'(B) (cases with one), " + ('odd m' if m % 2 else 'even m'), cnt(target), 2 ** m, info)


_ue = {}
''')
c = "    elif tag.startswith('o7'):\n"
assert s.count(c) == 1
s = s.replace(c, '''    elif tag.startswith('two'):
        while time.time() - T0 < tlimit and done < quota:
            n = rnd.choice([35, 35, 55, 77, 385, 105, 175, 245, 25, 125, 49])
            ps = [p for p in (5, 7, 11) if n % p == 0]
            B = []
            for _ in range(rnd.choice([1, 2, 2, 3])):
                p = rnd.choice(ps)
                a0 = rnd.randrange(n)
                B += [(a0 + (n // p) * k) % n for k in range(p)]
            for _ in range(rnd.choice([0, 0, 1, 2, 3])):
                B.append(rnd.choice(B) if rnd.random() < 0.5 else rnd.randrange(n))
            mm = len(B)
            if not (mlo <= mm <= mhi):
                continue
            analyze(n, B, st, 'two n=%d' % n)
            done += 1
            bym[mm] = bym.get(mm, 0) + 1
''' + c)
open('rbcount.py', 'w').write(s)
print('patched 4')
