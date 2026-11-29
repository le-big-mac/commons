# (1) Proposition 1 (i), (ii) with n_2 even and n_1 ODD (the statement says "n_1 arbitrary"), all signings, r <= 14;
#     and how often E_1 is not empty there with n_1 + n_2 <= 8 (statement (iii) as worded).
# (2) Theorem 3 end to end: u_A(D) = sum over d | L, 9 not | d, d != 1, 3 of P(v_d new at d, v_d = r mod 2), against
#     U_2 and (for n_1 + n_2 <= 8) U_1*, on decorations with even layers, both classes occupied.
# usage: t_odd.py SEED SECONDS
import sys, time
src = open(__file__.replace('t_odd.py', 't_run.py')).read().split("plan = PLANS[mode]")[0]
argv = sys.argv
sys.argv = ['t_run.py', 'two', argv[1], argv[2]]
exec(src)
budget = float(argv[2])
U2 = Fr(23789661603374729212873888111098347955200631, 1088903574147003083082798743781658276659200000)
U1 = Fr(183225, 10 ** 7)
st = Counter()
bad = []
seen = set()
plans = [(15, 5, [('e0',), ('cand',), ('rand',), ('oddW',), ('oddB',)]),
         (75, 5, [('e0', 'pairs'), ('oddW', 'pairs'), ('oddW', 'oddW', 'oddW'), ('e0', 'e0'), ('oddW',), ('rand', 'rand')]),
         (21, 7, [('e0',), ('oddW',)]), (147, 7, [('oddW', 'pairs'), ('oddW',)])]
while time.time() - t0 < budget * 0.5:
    d, q, kts = rng.choice(plans)
    kt = rng.choice(kts)
    m = d // 3
    m0 = m // q
    cs = [0] + rng.sample(range(1, m0), len(kt) - 1) if m0 > 1 else [0]
    spec = {c: CELLK[kd](q) for c, kd in zip(cs, kt)}
    D = build(d, q, spec)
    if rng.random() < 0.5 and D:
        i = rng.randrange(len(D))
        D[i] = crt3(1, D[i] % m, m)
    n = [sum(1 for b in D if b % 3 == t) for t in range(3)]
    if n[2] % 2 or n[1] % 2 == 0 or len(D) > 14 or (d, tuple(sorted(D))) in seen:
        continue
    seen.add((d, tuple(sorted(D))))
    r = len(D)
    tot, e0, e1 = direct(D, d)
    F = [b % m for b in D if b % 3 != 2]
    cells = set([0] + [b % m0 for b in D])
    k = len(cells)
    e = k - len(set([0] + [b % m0 for b in F]))
    rhs = Fr(1, 4) * Fr(1, 2 ** e) * Fr(pnew_direct(F, m), 2 ** len(F))
    p0 = Fr(e0, 2 ** r)
    lam = Fr(1, 2 ** (k - 1)) * Fr(1, 4 ** (q - 1))
    bii = min(lam, Fr(257, 131072)) if q == 5 else lam
    st[('n_1 odd: decorations', d)] += 1
    st[('n_1 odd: E0>0', d)] += e0 > 0
    st[('n_1 odd: E1>0', d)] += e1 > 0
    st[('n_1 odd: E1>0 with n_1+n_2<=8', d)] += (e1 > 0 and n[1] + n[2] <= 8)
    st[('n_1 odd: equality in (i), positive', d)] += (p0 == rhs and p0 > 0)
    if p0 > rhs:
        bad.append(('P1(i), n_1 odd', D, d, str(p0), str(rhs)))
    if p0 > bii:
        bad.append(('P1(ii), n_1 odd', D, d, str(p0), str(bii)))
print('part 1:', {str(k): v for k, v in sorted(st.items(), key=str)})
print('FAILURES part 1:', len(bad), bad[:5])
sys.stdout.flush()

# part 2
st = Counter()
bad2 = []
best = (Fr(0), None)
seen = set()
fixed = [([1, 1, 2, 2, 3, 3, 6, 6, 9, 9, 12, 12], 15), ([1, 1, 4, 4, 5, 5, 7, 7, 13, 13], 15),
         ([5, 6, 10, 15, 21, 35, 36, 45, 51, 55, 66], 75), ([1, 10, 16, 20, 31, 40, 45, 46, 50, 55, 61], 75),
         ([7, 10, 25, 28, 35, 35, 40, 49, 55, 85, 91, 100], 105)]
Ls = [15, 75, 105, 45, 225, 315, 525, 165, 21, 147]
while time.time() - t0 < budget:
    if fixed:
        D, L = fixed.pop()
    else:
        L = rng.choice(Ls)
        base, Lb = rng.choice([([1, 1, 2, 2, 3, 3, 6, 6, 9, 9, 12, 12], 15), ([1, 1, 4, 4, 5, 5, 7, 7, 13, 13], 15),
                               ([1, 2, 3, 4, 6, 7, 8, 9, 10, 10, 11, 12, 13, 14], 15), ([3, 3, 4, 4, 6, 6, 12, 12, 14, 14], 15)])
        D = []
        if L % 15 == 0 and rng.random() < 0.7:
            D = [(b * (L // 15)) % L if rng.random() < 0.5 else (b + 15 * rng.randrange(L // 15)) % L for b in base]
            # keep the classes modulo 3 and 5 of the planted decoration in the second branch; in the first, multiples
            D = [b for b in D]
        while len(D) < 6 or (rng.random() < 0.5 and len(D) < 13):
            b = rng.randrange(L)
            D.append(b)
            if rng.random() < 0.6:
                D.append(b)
        D = D[:13]
    n = [sum(1 for b in D if b % 3 == t) for t in range(3)]
    if n[1] % 2 or n[2] % 2 or n[1] == 0 or n[2] == 0 or (L, tuple(sorted(D))) in seen:
        continue
    seen.add((L, tuple(sorted(D))))
    r = len(D)
    uA = Fr(0)
    for dd in range(5, L + 1):
        if L % dd == 0 and dd % 9 != 0:
            uA += Fr(pnew_direct(D, dd), 2 ** r)
    st[('u_A: decorations', L)] += 1
    st[('u_A > 0', L)] += uA > 0
    small = n[1] + n[2] <= 8
    st['n_1+n_2<=8'] += small
    st['layer of six or more'] += max(n[1], n[2]) >= 6
    if uA >= U2 or (small and uA >= U1):
        bad2.append((D, L, str(uA)))
    if uA > best[0]:
        best = (uA, (sorted(D), L, n))
print('part 2:', {str(k): v for k, v in sorted(st.items(), key=str)})
print('largest u_A:', best[0], float(best[0]), best[1], ' U_2 =', float(U2))
print('FAILURES part 2:', len(bad2), bad2[:5])
