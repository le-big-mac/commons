# one-off edit: g9_row.py = m_row3.py (my row test of the first look) with, for the second look:
# O*(C) from the definition; under (4,4,4,4,4): Lemma III44 (5216; 5184 if |O*(C)| <= 144; the signings whose part on C
# is +-c_0 at most 32) and Theorem R44 (33888; 33856 if |O*(C)| <= 144); a family "c146" with a class of twelve of 146
# under (4,4,4,4,4); the multisets that the revised text names.
s = open("g9_row.py").read()
def rep(a, b, cnt=1):
    global s
    assert s.count(a) == cnt, (a, s.count(a))
    s = s.replace(a, b)
rep("    stats[\"all\"] = stats.get(\"all\", 0) + 1\n", '''    nO, omask, c0 = ostar(C, n)
    if is44:
        chk(nIII <= 5216, "III44: > 5216", nIII, nO)
        if nO <= 144: chk(nIII <= 5184, "III44: > 5184 with |O*| <= 144", nIII, nO)
        chk(nO in (146,) or nO <= 144, "|O*| is 145", nO)
        chk(out <= 33888, "R44: MORE THAN 33888 under (4,4,4,4,4)", out)
        if nO <= 144: chk(out <= 33856, "R44: more than 33856 with |O*| <= 144", out)
        rec("out under (4,4,4,4,4)", out, B, n, (nO, nS, nN, nIII))
        rec("III outside F_0 and N' under (4,4,4,4,4)", nIII, B, n, (nO,))
        if nO == 146:
            stats["44 with |O*(C)| = 146"] = stats.get("44 with |O*(C)| = 146", 0) + 1
            rec("out under (4,4,4,4,4) with |O*(C)| = 146", out, B, n, (nS, nN, nIII))
            i5 = g5[0]
            vC = tuple(sorted((sum(1 for x in C if x % 5 ** i5 == r) for r in g5[1]), reverse=True))
            chk(vC in ((4, 2, 2, 2, 2), (3, 3, 2, 2, 2)), "III44: vector of C", vC)
            chk(c0 is not None and bool(omask[c0]) and bool(omask[c0 ^ 0xFFF]), "III44: +-c_0 not in O*(C)")
            gC = G[IIIo] & 0xFFF
            n0 = int(((gC == c0) | (gC == (c0 ^ 0xFFF))).sum()) if c0 is not None else -1
            chk(0 <= n0 <= 32, "III44: more than 32 signings of III outside N' with part +-c_0 on C", n0)
            chk(nIII - n0 <= 5184, "III44: the other parts", nIII - n0)
            rec("signings of III outside N' with part +-c_0 on C", n0, B, n)
            for M, nm in ((Y, "Y"), (Z, "Z")):
                chk(len({x % 5 ** i5 for x in M}) >= 2, "III44: " + nm + " in one class of 5")
    stats["all"] = stats.get("all", 0) + 1
''')
rep("def W_of(NA):", '''def ostar(C, n):
    """O*(C): signings of the twelve elements C (in this order) outside F_0(C), bad at some d with 3^(j_C) | d;
       and the index of c_0 (+ on the class of eight, - on the two pairs) if the 3-split of C is (8,2,2)"""
    jC, cl = split3(C, n)
    S6 = signs(6)
    tot = (S6.sum(1)[:, None] + S6.sum(1)[None, :])
    acc = np.zeros((64, 64), dtype=bool)
    if jC is not None:
        for d in divisors(n):
            if d % 3 ** jC == 0: acc |= bad_at(C, d, 6)
    acc &= tot != 0
    flat = acc.T.reshape(-1)             # index i + 64 j, bit t = element t has sign -1
    c0 = None
    if jC is not None and [len(c) for c in cl] == [8, 2, 2]:
        small = cl[1] + cl[2]
        # positions of the four elements of the pairs in C (as multiset: the residues modulo 3^jC decide)
        r8 = cl[0][0] % 3 ** jC
        c0 = sum(1 << t for t, x in enumerate(C) if x % 3 ** jC != r8)
    return int(flat.sum()), flat, c0

def W_of(NA):''')
rep(''' ("referee: N_5(A) empty, (10,1^6) at 7 and (12,1,1,1,1) at 5 in A", 105, [0, 0, 15, 30, 45, 60, 75, 90, 21, 42, 63, 84, 70, 70, 70, 70, 35, 35, 35, 35]),
''', ''' ("referee: N_5(A) empty, (10,1^6) at 7 and (12,1,1,1,1) at 5 in A", 105, [0, 0, 15, 30, 45, 60, 75, 90, 21, 42, 63, 84, 70, 70, 70, 70, 35, 35, 35, 35]),
 ("first report E4 (33736 = 26334 + 5216 + 2186)", 945, [81, 81, 150, 150, 348, 348, 380, 380, 384, 384, 471, 471, 568, 568, 784, 784, 812, 812, 897, 897]),
 ("the author's 33824 under (4,4,4,4,4)", 2835, [164, 366, 417, 684, 730, 973, 1176, 1401, 1632, 1680, 1703, 1899, 2085, 2211, 2350, 2513, 2593, 2594, 2682, 2682]),
 ("the author's 33744 with a class of 146", 945, [28, 28, 213, 213, 285, 285, 434, 434, 519, 519, 595, 595, 627, 627, 741, 741, 812, 812, 891, 891]),
 ("Remark E: 9 x T12 on Z_405, Y = 1 four times, Z = 2 four times", 405, [9 * x for x in [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38]] + [1] * 4 + [2] * 4),
 ("Remark E: 3 x T12 on Z_135, Y = 1 four times, Z = 2 four times", 135, [3 * x for x in [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38]] + [1] * 4 + [2] * 4),
''')
rep('    info = {"S0":', '    stats["last III outside F_0"] = int((III & ~F0).sum())\n    info = {"Ostar": nO, "III_F0": int((III & ~F0).sum()), "S0":')
rep('elif mode in ("built", "b44"):\n', '''elif mode == "c146":
    T12A = [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38]; T12B = [2, 5, 5, 13, 18, 22, 26, 26, 27, 29, 29, 38]
    while time.time() - t0 < secs:
        T = rng.choice([T12A, T12A, T12B]); a = rng.choice([3, 3, 4]); seven = rng.choice([1, 7, 7]); P3 = 3 ** a
        u = rng.choice([1, 2, 4, 5, 7, 8]); w = rng.choice([1, 2, 3, 4]); sh = rng.randrange(5)
        hi = {x: (rng.randrange(P3 // 27) if (a == 4 and rng.random() < 0.3) else 0) for x in set(T)}
        units = []                                    # (residue mod 3^a, residue mod 5, key of the unit)
        for x in T: units.append(((3 * ((u * x) % 9) + 27 * hi[x]) % P3, (w * x + sh) % 5, ("C", x)))
        free = []
        for r in range(5): free += [r] * (4 - sum(1 for q in units if q[1] == r))
        if rng.random() < 0.6 and sorted(free.count(r) for r in range(5)) == [0, 2, 2, 2, 2]:
            cs = [r for r in range(5) if free.count(r) == 2]; rng.shuffle(cs); free = [cs[0], cs[0], cs[1], cs[1], cs[2], cs[2], cs[3], cs[3]]
        else: rng.shuffle(free)
        for k, (c3, nm) in enumerate(((1, "Y"), (2, "Z"))):
            mode3 = rng.random()
            base = rng.randrange(P3 // 3)
            for t in range(4):
                r5 = free[4 * k + t]
                dig = base if mode3 < 0.6 else (base + (0 if r5 == free[4 * k] else 1 + rng.randrange(2))) % (P3 // 3) if mode3 < 0.85 else rng.randrange(P3 // 3)
                units.append((c3 + 3 * dig, r5, (nm, r5, dig)))
        mods = [P3, 5]; n = P3 * 5
        if seven == 7:
            keys = sorted(set(q[2] for q in units), key=str); rng.shuffle(keys)
            if rng.random() < 0.7 and len(keys) == 10:
                pat = [0, 0, 1, 1, 2, 2, 3, 4, 5, 6]; rng.shuffle(pat); r7 = dict(zip(keys, pat))
            else: r7 = {k: rng.randrange(7) for k in keys}
            mods.append(7); n *= 7
        B = sorted(crt([q[0], q[1]] + ([r7[q[2]]] if seven == 7 else []), mods) for q in units)
        if analyse(B, n) is not None: count += 1
elif mode in ("built", "b44"):
''')
open("g9_row.py", "w").write(s)
print("edited g9_row.py")
