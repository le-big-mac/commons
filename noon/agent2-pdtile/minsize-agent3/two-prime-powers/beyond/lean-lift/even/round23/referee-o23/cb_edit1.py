p = 'cb_n22c.py'
s = open(p).read()
def rep(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new)
rep("tight = {}                   # (structure) -> (met, bound) with the largest quotient\n",
    "tight = {}                   # (structure) -> (met, bound) with the largest quotient\nLAST = {}\n")
rep("    f = factorint(n)\n    assert n % 3 and len(D) == M\n",
    "    f = factorint(n)\n    assert n % 3 and len(D) == M\n    LAST.clear()\n")
rep("            note('5: |T(D,i)|', nT, (n, D, tuple(sz)))\n",
    "            note('5: |T(D,i)|', nT, (n, D, tuple(sz)))\n            LAST['T'] = nT\n            LAST['higher5'] = nh\n")
rep("            note('7: one level outside sum 0, not at the pure power', mixed, (n, D, gs))\n",
    "            note('7: one level outside sum 0, not at the pure power', mixed, (n, D, gs))\n"
    "            LAST['mixed7'] = max(LAST.get('mixed7', 0), mixed)\n"
    "            if kind != 'single':\n                LAST['ns7out'] = max(LAST.get('ns7out', 0), nx)\n"
    "                note('7: one level outside sum 0 without a single element, structure ' + str(gs), nx, (n, D))\n")
rep("    if fam == 'lev7':             # two or three levels of 7 (49, 343) with 5\n",
    "    if fam == 'd436b':            # (4,3^6) at 7; the eighteen elements of the classes of three in ONE class modulo 5 (or 25),\n"
    "        n = rng.choice([35, 35, 175])   # the four others in the four other classes (my design: 2*3^6 signings of sum +-2)\n"
    "        r7 = tree_digits(idx, 7, 1, [4, 3, 3, 3, 3, 3, 3])\n"
    "        cl = sorted(classes_from(r7), key=len, reverse=True)\n"
    "        m5 = n // 7\n"
    "        r0 = rng.randrange(m5)\n"
    "        step = m5 // 5\n"
    "        r5 = {}\n"
    "        for t, j in enumerate(cl[0]):\n"
    "            r5[j] = (r0 + (t + 1) * step) % m5\n"
    "        for c in cl[1:]:\n"
    "            for j in c:\n"
    "                r5[j] = r0\n"
    "        for _ in range(rng.choice([0, 0, 0, 1, 2])):\n"
    "            r5[rng.randrange(M)] = rng.randrange(m5)\n"
    "        return n, build(n, {7: r7, m5: r5})\n"
    "    if fam == 'lev7':             # two or three levels of 7 (49, 343) with 5\n")
rep("ALL = ['even7', 'ns7', 'margins', 'top', 'd436', 'lev7', 'lev5', 'q11', 'tree']\n",
    "ALL = ['even7', 'ns7', 'margins', 'top', 'd436', 'd436b', 'lev7', 'lev5', 'q11', 'tree']\n\n\n"
    "def mutate(n, D):\n"
    "    D = D[:]\n"
    "    f = factorint(n)\n"
    "    for _ in range(rng.choice([1, 1, 2])):\n"
    "        j = rng.randrange(M)\n"
    "        p = rng.choice(list(f))\n"
    "        pk = p ** f[p]\n"
    "        if rng.random() < 0.6:\n"
    "            r = D[rng.randrange(M)] % pk\n"
    "        else:\n"
    "            r = rng.randrange(pk)\n"
    "        res = {q ** k: D[j] % q ** k for q, k in f.items()}\n"
    "        res[pk] = r\n"
    "        D[j] = crt_build(n, res)\n"
    "    return D\n\n\n"
    "OBJ = {'climb': None, 'climb7': 'mixed7', 'climbns': 'ns7out', 'climbT': 'T'}\n")
rep("    fam = rng.choice(fams)\n    n, D = gen(fam)\n    test_D(D, n, fam)\n",
    "    fam = rng.choice(fams)\n"
    "    if fam in OBJ:\n"
    "        base = rng.choice({'climb': ['margins', 'top', 'tree', 'even7', 'q11'], 'climb7': ['even7', 'ns7', 'd436b', 'lev7', 'd436'],\n"
    "                           'climbns': ['even7', 'ns7', 'd436b', 'd436', 'lev7'], 'climbT': ['lev5']}[fam])\n"
    "        n, D = gen(base)\n"
    "        v = test_D(D, n, fam + ' start')\n"
    "        if OBJ[fam]:\n"
    "            v = LAST.get(OBJ[fam], 0)\n"
    "        for step in range(60):\n"
    "            if time.time() - t0 > SECONDS:\n"
    "                break\n"
    "            D2 = mutate(n, D)\n"
    "            v2 = test_D(D2, n, fam + ' step')\n"
    "            if OBJ[fam]:\n"
    "                v2 = LAST.get(OBJ[fam], 0)\n"
    "            if v2 >= v:\n"
    "                D, v = D2, v2\n"
    "        note(fam + ': largest end value', v, (n, D))\n"
    "        continue\n"
    "    n, D = gen(fam)\n    test_D(D, n, fam)\n")
f = open(p, 'w'); f.write(s); f.close()
print("edited")
