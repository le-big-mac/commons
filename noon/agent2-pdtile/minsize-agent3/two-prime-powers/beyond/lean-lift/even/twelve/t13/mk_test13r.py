"""Makes test13r.py from test13.py (which stays as it was when the text was returned): the assertions and families added
after the two referees' reports.  Every replacement must find its old text exactly once."""
s = open('test13.py').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:70])
    s = s.replace(old, new)
rep('"""Tests for the thirteen-element text.  usage: test13.py MODE SEED SECONDS',
    '"""Tests for the thirteen-element text, extended after the two referees\' reports (made from test13.py by mk_test13r.py):\n'
    'Proposition 3 and Corollary 4 (the first referee\'s), Remark F\' (the second referee\'s), (B11) with its value 4.\n'
    'usage: test13r.py MODE SEED SECONDS')
rep("H5 = ((9, 1, 1, 1, 1), 0); H7 = ((7, 1, 1, 1, 1, 1, 1), 0); H11 = ((3,) + (1,) * 10, 0); H13 = ((1,) * 13, 0)\n",
    "H5 = ((9, 1, 1, 1, 1), 0); H7 = ((7, 1, 1, 1, 1, 1, 1), 0); H11 = ((3,) + (1,) * 10, 0); H13 = ((1,) * 13, 0)\n"
    "# Remark F': the numbers for one level of 5 when the root x has order 3^j\n"
    "T3 = {r: c(r) + E3[r] for r in range(1, 13)}; T3[10] = Fr(145, 512)      # Proposition 3 (third text); its Remark 3.3 for ten elements\n"
    "NOS_SHARP = {((5, 2, 2, 2, 2), 0): Fr(160, 8192), ((4, 3, 2, 2, 2), 0): Fr(352, 8192), ((3, 3, 3, 2, 2), 0): Fr(86, 8192),\n"
    "             ((3, 2, 2, 2, 2), 2): Fr(76, 8192), ((2, 2, 2, 2, 2), 3): Fr(136, 8192), ((4, 2, 2, 2, 2), 1): Fr(0), ((3, 3, 2, 2, 2), 1): Fr(0)}\n"
    "def lam5s(sizes, R):\n"
    "    if R == 1: return Fr(0)\n"
    "    k = sum(1 for r in sizes if r == 1)\n"
    "    if k == 0: return NOS_SHARP[(tuple(sizes), R)]\n"
    "    f = Fr(1, 2 ** (k - 1))\n"
    "    for r in sizes:\n"
    "        if r >= 2: assert T3[r + 1] <= BB[r + 1]; f *= T3[r + 1]\n"
    "    return f * (Fr(1, 2) if R >= 2 else 1)\n")
rep("N5max_nonheavy=0, N7max_nonheavy=0, maxtotal_other=0, III_checked=0, low_checked=0, struct_max={})",
    "N5max_nonheavy=0, N7max_nonheavy=0, maxtotal_other=0, III_checked=0, low_checked=0, struct_max={},\n"
    "             two_live7=0, second5_max=0, N11_is4=0, N11_is6=0, c11_struct=0, live13=0, p3a=0, p3a_max=0, p3b=0, p3b_max=0, p3c=0, p3c_vi=0, p3c_counts={},\n"
    "             n1258=0, n1258_a=0, n1258_b=0, sharp={})")
rep("                if k == 0: assert h <= bound, ('level', q, i, B, n, h, bound)\n                elif k == 1:\n                    stats['two_live5'] += 1\n",
    "                if k == 0:\n"
    "                    assert h <= bound, ('level', q, i, B, n, h, bound)\n"
    "                    sb, ss, sR = min((lam5s(s, R), s, R) for s, R, _ in lv[5][i])\n"
    "                    assert h <= sb * 4096, (\"Remark F'\", B, n, h, sb)\n"
    "                    rec = stats['sharp'].setdefault('%s; %d' % (str(ss).replace(' ', ''), sR), [0, 0, str(sb * 8192)]); rec[0] += 1; rec[1] = max(rec[1], 2 * h)\n"
    "                elif k == 1:\n                    stats['two_live5'] += 1; stats['second5_max'] = max(stats['second5_max'], 2 * h)\n")
rep("                else: assert h == 0, ('second level of 7', B, n)\n",
    "                else:\n                    stats['two_live7'] += 1; assert h == 0, ('second level of 7', B, n)\n")
rep("    assert N11 <= 3 and (N11 == 3) == h11 and N13 <= 1 and (N13 == 1) == h13, ('N_11, N_13', B, n)\n",
    "    c11 = False            # ((1,...,1); 2) at a level i of 11 with the two outside elements congruent modulo 11^i\n"
    "    if 11 in lv:\n"
    "        for i in lv[11]:\n"
    "            for s11, R11, ps11 in lv[11][i]:\n"
    "                if (s11, R11) == ((1,) * 11, 2):\n"
    "                    stats['c11_struct'] += 1\n"
    "                    inside = set(cc[0] for cc in ps11); out = [j for j in range(m) if j not in inside]\n"
    "                    c11 = (B[out[0]] - B[out[1]]) % 11 ** i == 0\n"
    "    assert N11 == (3 if h11 else 2 if c11 else 0) and N13 == (1 if h13 else 0), ('N_11, N_13 exactly', B, n, N11, N13)\n"
    "    stats['N11_is4'] += (N11 == 2); stats['N11_is6'] += (N11 == 3); stats['live13'] += h13\n")
rep("        assert total <= 613, ('Case A', B, n, total)\n",
    "        assert total <= 613, ('Case A', B, n, total)\n        assert total <= 597, (\"Remark F': 1194\", B, n, total)\n")
rep("    stats['eq_cond'] += eq; stats['eq'] += (total == 630)\n",
    "    stats['eq_cond'] += eq; stats['eq'] += (total == 630)\n"
    "    # Proposition 3 and Corollary 4 (the first referee's)\n"
    "    if not heavy5:\n"
    "        assert total <= 613, ('Proposition 3 (a)', B, n, total); stats['p3a'] += 1; stats['p3a_max'] = max(stats['p3a_max'], 2 * total)\n"
    "    if not heavy7:\n"
    "        assert total <= 627, ('Proposition 3 (b)', B, n, total); stats['p3b'] += 1; stats['p3b_max'] = max(stats['p3b_max'], 2 * total)\n"
    "    is1258 = False\n"
    "    if heavy5 and heavy7:\n"
    "        S5x = [set(cc[0] for cc in ps[1:]) for i in lv[5] for s, R, ps in lv[5][i] if (s, R) == H5][0]\n"
    "        S7x = [set(cc[0] for cc in ps[1:]) for i in lv[7] for s, R, ps in lv[7][i] if (s, R) == H7][0]\n"
    "        vi = not (S5x & S7x) and not ({u1, u2} & (S5x | S7x))\n"
    "        assert Y5 == 0 and Y7 == 3 * vi, ('Proposition 3 (c): Y_7 is empty or has six', B, n, Y5, Y7, vi)\n"
    "        assert total == 623 + N11 + N13 + 3 * vi, ('Proposition 3 (c)', B, n, total, N11, N13, vi)\n"
    "        stats['p3c'] += 1; stats['p3c_vi'] += vi; kk = str(2 * total); stats['p3c_counts'][kk] = stats['p3c_counts'].get(kk, 0) + 1\n"
    "        is1258 = vi and ((h11 and not h13) or (h13 and c11))\n"
    "    assert (total == 629) == is1258, ('Corollary 4', B, n, total)\n"
    "    if total == 629: stats['n1258'] += 1; stats['n1258_a'] += (h11 and not h13); stats['n1258_b'] += (h13 and c11)\n")
rep("    if mode == 'nos':\n",
    "    if mode == 'p3':\n"
    "        # built for Proposition 3: (11,1,1); mostly heavy at 5 and at 7 with the single elements apart, at random, or one moved; at 11 the\n"
    "        # structure (3,1,...,1), or (1,...,1) with two outside elements at level 2 (needs 121), or a tree; at 13 thirteen classes or a tree\n"
    "        idx = list(range(m)); rng.shuffle(idx); u = idx[:2]\n"
    "        cols[3] = digits_forced(heavy_parts(3, u), 3, f[3], rng.randint(0, f[3] - 1))\n"
    "        apart = rng.random() < 0.5\n"
    "        s5 = idx[2:6] if apart else rng.sample(range(m), 4)\n"
    "        s7 = idx[6:12] if apart else rng.sample(range(m), 6)\n"
    "        if apart and rng.random() < 0.3:\n"
    "            if rng.random() < 0.5: s5 = s5[:3] + [rng.choice(u + s7)]\n"
    "            else: s7 = s7[:5] + [rng.choice(u + s5)]\n"
    "        for p in f:\n"
    "            if p == 3: continue\n"
    "            r = rng.random()\n"
    "            if p == 5: cols[p] = digits_forced(heavy_parts(5, s5), 5, f[5], rng.randint(0, f[5] - 1)) if r < 0.93 else tree(p)\n"
    "            elif p == 7: cols[p] = digits_forced(heavy_parts(7, s7), 7, f[7], rng.randint(0, f[7] - 1)) if r < 0.93 else tree(p)\n"
    "            elif p == 11:\n"
    "                if f[11] >= 2 and r < 0.5:\n"
    "                    jj = list(range(m)); rng.shuffle(jj); c0, c1 = rng.sample(range(11), 2); dg = rng.sample(range(11), 11); res = {}\n"
    "                    for t, i in enumerate(jj[:11]): res[i] = c0 + 11 * dg[t]\n"
    "                    g = rng.randrange(11); res[jj[11]] = c1 + 11 * g; res[jj[12]] = c1 + 11 * (g if rng.random() < 0.7 else rng.randrange(11))\n"
    "                    cols[p] = res\n"
    "                elif r < 0.85: cols[p] = digits_forced(heavy_parts(11), 11, f[11], rng.randint(0, f[11] - 1))\n"
    "                else: cols[p] = tree(p)\n"
    "            elif p == 13: cols[p] = digits_forced(heavy_parts(13), 13, f[13], rng.randint(0, f[13] - 1)) if r < 0.6 else tree(p)\n"
    "            else: cols[p] = tree(p)\n"
    "    if mode == 'h5':\n"
    "        # built for Remark F': heavy at 5; modulo the power of 3 the ten elements T_5 + b0 laid as the ten-element multiset with the most bad\n"
    "        # signings on powers of 3 ({0,0,1,1,2,2,3,3,6,6} on Z_9, by the third text), or as a tree with few classes; the other single\n"
    "        # elements of 5 mostly congruent to b0\n"
    "        idx = list(range(m)); rng.shuffle(idx); s5 = idx[:4]; ten = idx[3:]\n"
    "        cols[5] = digits_forced(heavy_parts(5, s5), 5, f[5], rng.randint(0, f[5] - 1))\n"
    "        if f[3] >= 2 and rng.random() < 0.5:\n"
    "            tpl = [0, 0, 1, 1, 2, 2, 3, 3, 6, 6]; rng.shuffle(tpl); un = rng.choice([1, 2, 4, 5, 7, 8]); sh3 = rng.randrange(9)\n"
    "            r3 = {i: (sh3 + un * t) % 9 for i, t in zip(ten, tpl)}\n"
    "            if rng.random() < 0.3: r3[rng.choice(ten)] = rng.randrange(9)\n"
    "        else: r3 = tree_digits(rng, ten, 3, f[3], rng.randint(0, f[3] - 1), 0.1)\n"
    "        for i in idx[:3]: r3[i] = r3[idx[3]] if rng.random() < 0.9 else rng.randrange(3 ** f[3])\n"
    "        cols[3] = r3\n"
    "        for p in f:\n"
    "            if p not in (3, 5): cols[p] = tree(p)\n"
    "    if mode == 'deep':\n"
    "        # three live levels of 5 (needs 125), two live levels of 7 (needs 49), two live levels of 5 under several first structures\n"
    "        def chain(p, a, depth):\n"
    "            res = {i: 0 for i in range(m)}; group = list(range(m)); rng.shuffle(group)\n"
    "            for lev in range(min(a, depth)):\n"
    "                k = len(group)\n"
    "                if k < p: break\n"
    "                if rng.random() < 0.6: sizes = [k - p + 1] + [1] * (p - 1)\n"
    "                else:\n"
    "                    cuts = sorted(rng.sample(range(1, k), p - 1)); sizes = sorted([b_ - a_ for a_, b_ in zip([0] + cuts, cuts + [k])], reverse=True)\n"
    "                digs = rng.sample(range(p), p); pos = 0; nxt = None\n"
    "                for sz, dg in zip(sizes, digs):\n"
    "                    part = group[pos:pos + sz]; pos += sz\n"
    "                    for i in part: res[i] += dg * p ** lev\n"
    "                    if nxt is None: nxt = part\n"
    "                group = nxt\n"
    "            return res\n"
    "        for p in f:\n"
    "            if p == 5 and f[5] >= 2: cols[p] = chain(5, f[5], 3)\n"
    "            elif p == 7 and f[7] >= 2: cols[p] = chain(7, f[7], 2)\n"
    "            else: cols[p] = tree(p)\n"
    "    if mode == 'nos':\n")
rep("          'y4': [525, 525, 1575, 5775, 75075, 3675],\n",
    "          'y4': [525, 525, 1575, 5775, 75075, 3675],\n"
    "          'p3': [15015, 15015, 12705, 12705, 165165, 165165, 1155, 105, 45045, 195195],\n"
    "          'h5': [45, 45, 135, 315, 315, 15, 105, 225, 495, 3465],\n"
    "          'deep': [375, 375, 1125, 2625, 147, 735, 441, 75, 225, 525, 3675],\n")
rep('for k in sorted(sm): print("  ", k, sm[k][0], sm[k][1], sm[k][2])',
    'for k in sorted(sm): print("  ", k, sm[k][0], sm[k][1], sm[k][2])')
open('test13r.py', 'w').write(s)
print('written test13r.py,', len(s), 'characters')
