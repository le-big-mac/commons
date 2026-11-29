"""adds to t12c.py the mode famC2: (1) and (2) forced, the eight with a RANDOM 3-tree below the split level (so that c can be
other than 0 and 8), the pairs equal below the split level in about half of the cases"""
p = open('t12c.py').read()
old = "    elif mode == 'r11b':\n"
new = ("    elif mode == 'famC2':\n"
       "        seed = int(sys.argv[2]); lim = float(sys.argv[3]); rng = random.Random(seed); per = Counter(); k = 0; mods = (135, 135, 405, 945, 675)\n"
       "        while time.time() - t0 < lim:\n"
       "            for n in mods:\n"
       "                f, mm, coef = crt_maker(n); a3 = f[3]; idx = list(range(m)); rng.shuffle(idx); C8 = idx[:8]; P = idx[8:10]; Q = idx[10:]\n"
       "                digs = rng.sample(range(3), 3); r3 = [0] * m; sub = tree_res(3, a3 - 1, 8, rng)\n"
       "                for t, i in enumerate(C8): r3[i] = digs[0] + 3 * sub[t]\n"
       "                for pair, dg in ((P, digs[1]), (Q, digs[2])):\n"
       "                    h = rng.randrange(3 ** (a3 - 1))\n"
       "                    for i in pair: r3[i] = dg + 3 * (h if rng.random() < 0.85 else rng.randrange(3 ** (a3 - 1)))\n"
       "                res = {3: r3, 5: place(5, f[5], [[P + Q, C8[0:2], C8[2:4], C8[4:6], C8[6:8]]], m, rng)}\n"
       "                for q in f:\n"
       "                    if q not in res: res[q] = tree_res(q, f[q], m, rng) if rng.random() < 0.5 else [rng.randrange(q ** f[q])] * m\n"
       "                k += 1; both(combine(n, res, m), n, deep=(k % 4 == 0)); per[n] += 1\n"
       "        T.report('built for Theorem C (a): (1) at split level 1 and (2) forced; the eight with a random 3-tree below the split level; each pair with equal residues modulo the power of 3 in about 7 of 10; other primes a random tree or all elements equal; seed %d; multisets by modulus %s' % (seed, dict(sorted(per.items())))); xreport()\n")
assert old in p and 'famC2' not in p
p = p.replace(old, new + old).replace("usage: t12c.py named | ex45 | famC SEED SECONDS |", "usage: t12c.py named | ex45 | famC SEED SECONDS | famC2 SEED SECONDS |")
open('t12c.py', 'w').write(p); print('ok')
