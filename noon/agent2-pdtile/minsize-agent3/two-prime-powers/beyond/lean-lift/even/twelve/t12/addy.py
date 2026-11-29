"""adds to the built family of t12test.py the kind 'y': split (8,2,2) where both ten-element multisets C_8 u P, C_8 u P'
carry the signing of N' of the third kind of N1's Lemma N ((4,1^6) at 7 with (6,1,1,1,1) at 5)"""
p = open('t12test.py').read()
old = "    kind = rng.choice(['a', 'a', 'b', 'c', 'd', 'e1', 'e2', 'f1', 'f2', 'g', 'h', 'x', 'x', 'x'])\n"
new = "    kind = rng.choice(['a', 'a', 'b', 'c', 'd', 'e1', 'e2', 'f1', 'f2', 'g', 'h', 'x', 'x', 'x', 'y', 'y', 'y', 'y'])\n"
assert old in p; p = p.replace(old, new)
old = "    for p, a in f.items():\n        r = None\n        if p == 5 and g5: r = place(5, a, g5, m, rng)\n"
new = ("    if kind == 'y':                                 # C_8 = five single elements of 7 and three of T; P = (p1, p2), P' = (q1, q2); p1, q1 one more class of 7, p2, q2 in T\n"
       "        idx = list(range(m)); rng.shuffle(idx); s = idx[:5]; t = idx[5:8]; p1, p2, q1, q2 = idx[8:]\n"
       "        g7 = [[t + [p2, q2], [p1, q1]] + [[x] for x in s]]; g5 = [[s + [p1, q1], [t[0]], [t[1]], [t[2]], [p2, q2]]]\n"
       "        g3 = ([s + t, [p1, p2], [q1, q2]], None)\n") + old
assert old in p; p = p.replace(old, new)
open('t12test.py', 'w').write(p); print('ok')
