p = 'ra10.py'; s = open(p).read()
def rep(old, new, cnt=1):
    global s
    assert s.count(old) == cnt, (old, s.count(old)); s = s.replace(old, new)
rep("def check_ii(n, U, Didx, sg, k, m):", "def check_ii(n, U, Didx, sg, k, m, ilev=1):")
rep("    if k <= 1: return False, 'k <= i'", "    if k <= ilev: return False, 'k <= i'")
# the level i: 1, or 2 (all residues modulo the power of 5 multiplied by 5: B in one class modulo 5, D = the class 0 modulo 25)
rep("    R5 = r5 + r5o\n", "    R5 = r5 + r5o\n    ilev = 2 if (not control and rng.random() < 0.3 and mods in ([25, 7], [125, 7], [25, 7, 11], [25, 7, 13], [25, 49])) else 1\n    if ilev == 2:\n        R5 = [5 * x for x in R5]; mods = [5 * mods[0]] + mods[1:]\n")
rep("        mode = rng.choice(['flat', 'flat', 'pal2', 'pal3', 'byclass', 'rand']) if p != 7 else rng.choice(['flat', 'pal2', 'pal2', 'pal3', 'byclass', 'seven'])",
    "        mode = rng.choice(['flat', 'flat', 'pal2', 'pal3', 'byclass', 'rand']) if p != 7 else rng.choice(['flat', 'pal2', 'pal2', 'pal3', 'byclass', 'seven', 'full7', 'full7'])")
rep("        else: r = [rng.randrange(q) for _ in range(N)]\n        res.append(r)",
    "        elif mode == 'full7':\n            sz = rng.choice([[2] * 7, [4, 2, 2, 2, 2, 2, 2], [2] * 7, [4, 4, 2, 2, 2, 2, 2], [6, 2, 2, 2, 2, 2, 2]])\n            r = []\n            for c7, s7 in enumerate(sz): r += [c7] * s7\n            r = r[:N]\n            while len(r) < N: r.append(rng.randrange(7))\n            rng.shuffle(r)\n            if q == 49: r = [x + 7 * rng.choice([0, 0, 1]) for x in r]\n        else: r = [rng.randrange(q) for _ in range(N)]\n        res.append(r)")
rep("    Didx = [z for z, t in enumerate(idx) if B[t] % 5 == 0]\n    return n, U, Didx, style, nD", "    Didx = [z for z, t in enumerate(idx) if B[t] % 5**ilev == 0]\n    assert len(set(b % 5**(ilev-1) for b in U)) == 1 and len(set(b % 5**ilev for b in U)) <= 4 or control\n    return n, U, Didx, style, nD, ilev")
rep("        n, U, Didx, style, nD = g", "        n, U, Didx, style, nD, ilev = g")
rep("                ok_ii, what = check_ii(n, U, Didx, sg, k, m)", "                ok_ii, what = check_ii(n, U, Didx, sg, k, m, ilev)\n                st['klow'] += (k < ilev); st['kat'] += (k >= ilev and ok_i)")
rep("pairs=0, pairs_i=0,", "pairs=0, klow=0, kat=0, lev2=0, pairs_i=0,")
rep("        fewD = len(Didx) <= 9; st['nine'] += fewD", "        fewD = len(Didx) <= 9; st['nine'] += fewD; st['lev2'] += (ilev == 2)")
rep("with (i): {st['pairs_i']},", "with (i): {st['pairs_i']} (of these with k >= i: {st['kat']}), with k < i: {st['klow']}, sub-multisets with i = 2: {st['lev2']},")
open(p, 'w').write(s)
