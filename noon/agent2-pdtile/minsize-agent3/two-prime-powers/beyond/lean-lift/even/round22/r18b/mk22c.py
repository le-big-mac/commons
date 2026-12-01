"""adds the mode f4 to test22b.py (a built family for Lemma F22 (F.4): B one full group (6,4,4,4,4) modulo 5, P and P'
each over the same two classes of four, the classes modulo 7 laid so that the signings of (F.4) exist for A = B minus P'
and for A' = B minus P: every class of four of A a transversal of four residues a, b, c, d, every class of three the
three others, the class of six a, b, c, d, h, h; P' congruent to P modulo 35).  Changes nothing else."""
p = 'test22b.py'
src = open(p, encoding='utf-8').read()
old = "# ---------- the clauses ----------\n"
assert src.count(old) == 1
new = '''def make_f4():
    perm5 = rng.sample(range(5), 5)
    slots = list(range(9))
    rng.shuffle(slots)
    cl5 = {}
    for s in slots[:3]:
        cl5[s] = 0
    cl5[slots[3]] = 1
    cl5[slots[4]] = 2
    for s in slots[5:7]:
        cl5[s] = 3
    for s in slots[7:9]:
        cl5[s] = 4
    r5 = [None] * 22
    for s in range(9):
        r5[2 * s] = r5[2 * s + 1] = perm5[cl5[s]]
    r5[18] = r5[20] = perm5[1]
    r5[19] = r5[21] = perm5[2]
    p7 = rng.sample(range(7), 7)
    abcd, efg = p7[:4], p7[4:]
    h = rng.randrange(7)
    r7 = [None] * 22
    six = [k for k in range(18) if r5[k] == perm5[0]]
    pat = abcd + [h, h]
    rng.shuffle(pat)
    for k, r in zip(six, pat):
        r7[k] = r
    for lab_, pk, qk in ((1, 18, 20), (2, 19, 21)):
        el = [k for k in range(18) if r5[k] == perm5[lab_]] + [pk]
        pat = efg[:]
        rng.shuffle(pat)
        for k, r in zip(el, pat):
            r7[k] = r
        r7[qk] = r7[pk]
    for lab_ in (3, 4):
        el = [k for k in range(18) if r5[k] == perm5[lab_]]
        pat = abcd[:]
        rng.shuffle(pat)
        for k, r in zip(el, pat):
            r7[k] = r
    if rng.random() < 0.15:
        r7[rng.randrange(22)] = rng.randrange(7)
    kind = rng.choice(['rec', 'best', 'tree'])
    dig, ttag = tree_C(kind)
    r3 = []
    for s in range(9):
        v = 3 * (dig[s][1] + 3 * dig[s][2] + 9 * dig[s][3] + 27 * dig[s][4])
        r3 += [v, v]
    for cls3 in (1, 2):
        v = cls3 + 3 * rng.randrange(81)
        r3 += [v, v]
    B = []
    for k in range(22):
        x, n = crt([r3[k], r5[k], r7[k]], [243, 5, 7])
        B.append(x)
    return B, n, 'f4/d/%s' % ttag


# ---------- the clauses ----------
'''
src = src.replace(old, new)
old2 = "            B, n, tag = make(MODE)\n"
assert src.count(old2) == 1
src = src.replace(old2, "            B, n, tag = make_f4() if MODE == 'f4' else make(MODE)\n")
open(p, 'w', encoding='utf-8').write(src)
print('mode f4 added')

# second change: Theorem R22 (iv) with T20's Remark R1: |S| <= 3812 always, closed when |N'(B)| <= 5754
src = open(p, encoding='utf-8').read()
old3 = "    if pc['NP'] <= 5210:\n        check(pc['BAD'] <= 131498, 'R22 (v) closed when |N\\'(B)| <= 5210', info)\n"
assert src.count(old3) == 1, src.count(old3)
new3 = old3 + "    check(pc['S'] <= 3812, 'R22 (iv) |S| <= 3812', (info, pc['S']))\n    if pc['NP'] <= 5754:\n        check(pc['BAD'] <= 131498, 'R22 (iv) closed when |N\\'(B)| <= 5754', info)\n"
src = src.replace(old3, new3)
open(p, 'w', encoding='utf-8').write(src)
print('clause R22 (iv) with 3812 and 5754 added')
