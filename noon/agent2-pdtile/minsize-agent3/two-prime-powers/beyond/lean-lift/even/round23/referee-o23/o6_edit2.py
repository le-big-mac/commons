# one-off edit of o6_test.py: a mode p (no five-list at 7: does the generator reach signings of the kinds 11 and 13 where
# they exist? Lemma A22 says 70 and 22 are attained), with the largest |A_q(B)| met outside the five full groups.
p = 'o6_test.py'
s = open(p).read()
old = "        maxother = max(maxother, cA)\n"
new = "        maxother = max(maxother, cA)\n        for q in Aq:\n            maxq[q] = max(maxq[q], 2 * int(Aq[q].sum()))\n"
assert s.count(old) == 1; s = s.replace(old, new)
old = "ncmp = 0; nm = 0\n"
new = "ncmp = 0; nm = 0\nmaxq = {q: 0 for q in (7, 11, 13, 17, 19)}\n"
assert s.count(old) == 1; s = s.replace(old, new)
old = "print('the largest |A(B)| met outside the five full groups (Lemma A22: at most 350):', maxother)\n"
new = old + "print('the largest |A_q(B)| met outside the five full groups (Lemma A22: at most 256 or 512, 70, 22, 2, 0):', maxq)\n"
assert s.count(old) == 1; s = s.replace(old, new)
old = "    col7, cls7 = gen_seven(f[7], ref, 1.0 if mode == 'f' else (0.88 if mode == 'a' else 0.8))\n"
new = "    col7, cls7 = gen_seven(f[7], ref, 1.0 if mode == 'f' else (0.0 if mode == 'p' else (0.88 if mode == 'a' else 0.8)))\n"
assert s.count(old) == 1; s = s.replace(old, new)
old = "    n = rnd.choice(MODS_F if mode == 'f' else (MODS_A if mode == 'a' else MODS_B))\n"
new = "    n = rnd.choice(MODS_F if mode in ('f', 'p') else (MODS_A if mode == 'a' else MODS_B))\n"
assert s.count(old) == 1; s = s.replace(old, new)
old = "    else:\n        L = rnd.choice(PARTS[7])\n"
new = "    else:\n        L = rnd.choice(PARTS[7])\n        if MODE == 'p' and rnd.random() < 0.6:\n            L = rnd.choice([t for t in PARTS[7] if t[0] >= 10])\n"
assert s.count(old) == 1; s = s.replace(old, new)
open(p, 'w').write(s)
print('edited')
