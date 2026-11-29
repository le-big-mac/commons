# second look: add to rt13.py the assertions of Proposition 3 and Corollary 4 as they stand in the revised text, and a family for them
src = open('rt13.py').read()
anchor = "    if c_ii and c_iii and c_vi and not (c_iv and c_v):"
assert src.count(anchor) == 1
block = '''    # ---------- second look: Proposition 3 and Corollary 4 as they stand in the revised text ----------
    c11 = False      # some level i of 11 has structure ((1,...,1); 2) and its two outside elements are congruent modulo 11^i
    c11any = False
    for i11 in range(1, vp(n, 11) + 1):
        for s_, R_, subs_ in full_groups(B, 11, i11):
            if s_ == (1,) * 11 and R_ == 2:
                c11any = True
                inside = set(t for sub in subs_ for t in sub)
                outs = [t for t in range(13) if t not in inside]
                if (B[outs[0]] - B[outs[1]]) % 11 ** i11 == 0: c11 = True
    if c11any: stat['P3: ((1..1);2) at 11'] += 1
    if not h5:
        stat['P3 (a) cases'] += 1; mx['P3 (a) largest'] = max(mx['P3 (a) largest'], total)
        if total > 1226: fail('Proposition 3 (a)', B, n, total)
    if not h7:
        stat['P3 (b) cases'] += 1; mx['P3 (b) largest'] = max(mx['P3 (b) largest'], total)
        if total > 1254: fail('Proposition 3 (b)', B, n, total)
    if h5 and h7:
        stat['P3 (c) cases'] += 1
        if c_vi: stat['P3 (c) cases with (vi)'] += 1
        e11 = 6 if c_iv else 4 if c11 else 0
        if n11 != e11: fail('Proposition 3 (c): |N_11|', B, n, (n11, e11))
        if n11 == 4: stat['P3 (c): |N_11| = 4'] += 1
        if n13 != (2 if c_v else 0): fail('Proposition 3 (c): |N_13|', B, n, n13)
        if y5 != 0 or y7 != (6 if c_vi else 0): fail('Proposition 3 (c): Y_5 empty, Y_7 six or empty', B, n, (y5, y7, c_vi))
        if total != 1246 + e11 + (2 if c_v else 0) + (6 if c_vi else 0): fail('Proposition 3 (c): the count', B, n, total)
        if e11 == 4 and n % 121: fail('Proposition 3 (c): 121 does not divide n', B, n)
        hist_total['P3 (c) count %d' % total] += 1
        if total not in (1246, 1248, 1250, 1252, 1254, 1256, 1258, 1260): fail('Corollary 4: the eight values', B, n, total)
    is1258 = bool(h5 and h7 and c_vi and ((c_iv and not c_v) or (c_v and c11)))
    if is1258: stat['Cor 4: first kind' if c_iv else 'Cor 4: second kind'] += 1
    if (total == 1258) != is1258: fail('Corollary 4: exactly 1258 iff', B, n, total)
    if total > 1254 and not (h5 and h7 and c_vi): fail('Corollary 4: more than 1254 only with (ii), (iii), (vi)', B, n, total)
'''
src = src.replace(anchor, block + anchor)
gen = '''def gen_p3():
    """second look, for Proposition 3 and Corollary 4: (i), (ii), (iii) built in at random levels; the single elements of 3, 5, 7
    apart or one of them moved; at 11: (3,1,...,1) at a random level, or (where 121 | n) eleven classes at level 2 and two
    outside elements, congruent modulo 121 or not, or a tree; at 13: thirteen classes at a random level, or a tree"""
    moduli = [15015, 165165, 165165, 12705, 12705, 195195, 45045, 75075, 105105, 63525, 88935, 2145 * 77, 1155, 1365]
    while True:
        n = random.choice(moduli); f, cols = eq_cols(n)
        r = random.random()
        if 11 in f:
            if f[11] == 2 and r < .5:
                dg = random.sample(range(11), 11); base = random.randrange(11); b2 = (base + random.randint(1, 10)) % 11
                res = [base + 11 * dg[x] for x in range(11)]
                o = random.randrange(11)
                res += [b2 + 11 * o, b2 + 11 * (o if random.random() < .7 else random.randrange(11))]
                random.shuffle(res); cols[11] = res
            elif r > .85: cols[11] = rand_tree(13, 11, f[11], 'heavy')
        if 13 in f and random.random() < .4: cols[13] = rand_tree(13, 13, f[13], 'heavy')
        k = random.choice([0, 0, 0, 1, 1, 2])
        for _ in range(k):       # move one single element of 3, 5 or 7 onto another's place (breaks (vi) or a heavy structure)
            p = random.choice([3, 5, 7]); t, t2 = random.sample(range(13), 2)
            if random.random() < .7: cols[p][t], cols[p][t2] = cols[p][t2], cols[p][t]
            else: cols[p][t] = cols[p][t2]
        mods = [p ** a for p, a in f.items()]
        yield [crt([cols[p][t] for p in f], mods) for t in range(13)], n

'''
a2 = "gens = {'nothree': gen_nothree,"
assert src.count(a2) == 1
src = src.replace(a2, gen + "gens = {'p3': gen_p3, 'nothree': gen_nothree,")
open('rt13.py', 'w').write(src)
print('patched')
