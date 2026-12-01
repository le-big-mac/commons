"""R1066, after the referees' reports: changes exh81.py (the lists by 3-split, the first referee's change 3), iiibound.py
(the mode e1: Lemma III1066+) and t_s.py (the largest n of a union that is not large; Lemma S1066+).  Each old string must stand once."""
def rep(name, pairs):
    s = open(name).read()
    for old, new in pairs:
        assert s.count(old) == 1, (name, old[:60], s.count(old)); s = s.replace(old, new)
    open(name, 'w').write(s)
rep('exh81.py', [
 ("    vx.setdefault((a, a0), (sp, t))\n", "    vx.setdefault((a, a0), [set(), t])[0].add(sp)      # after the first referee's change 3: a count vector is filed under EVERY 3-split that has it\n"),
 ("for (a, a0), (sp, t) in vx.items():\n", "for (a, a0), (sps, t) in vx.items():\n"),
 ("    if mx > bysplit.get(sp, -1): bysplit[sp] = mx\n", "    for sp in sps:\n        if mx > bysplit.get(sp, -1): bysplit[sp] = mx\n"),
 ("print('largest T by the 3-split of X: '", "print('largest T by the 3-split of X (a count vector filed under every 3-split that has it): '"),
])
rep('iiibound.py', [
 ("SHARP = len(sys.argv) > 1 and sys.argv[1] == 'sharp'", "E1 = len(sys.argv) > 1 and sys.argv[1] == 'e1'      # Lemma III1066+ (the first referee's E1): with exactly one of v_Y, v_Z below j_X a signing of N'(X) has at most 2 partners kappa\nSHARP = E1 or len(sys.argv) > 1 and sys.argv[1] == 'sharp'"),
 ("        if ey: t += npr * 8 * qb(Z, vY)\n        if ez: t += npr * 8 * qb(Y, vZ)\n", "        if ey: t += npr * (2 if E1 else 8) * qb(Z, vY)\n        if ez: t += npr * (2 if E1 else 8) * qb(Y, vZ)\n    if E1 and (ey != ez): assert t <= 16832, (npr, jX, ostar, Y, Z, t)      # exactly one level below j_X\n"),
 ("TOP = 17072 if SHARP else 17104\n", "TOP = 16992 if E1 else (17072 if SHARP else 17104)\n"),
 ("if SHARP: print('WITH THE LAST TERM OF T_C AS IN REMARK F\\':')\n", "if SHARP: print('WITH THE LAST TERM OF T_C AS IN REMARK F\\':')\nif E1: print('AND WITH 2 IN PLACE OF 8 IN THAT TERM WHEN EXACTLY ONE LEVEL IS BELOW j_X (Lemma III1066+; then at most 16832, asserted inside):')\n"),
])
rep('t_s.py', [
 ("        if not lxy: assert nxy <= 96, (n, B)\n        if not lxz: assert nxz <= 96, (n, B)\n",
  "        if not lxy: assert nxy <= 96, (n, B)\n        if not lxz: assert nxz <= 96, (n, B)\n"
  "        for l_, n_ in ((lxy, nxy), (lxz, nxz)):      # added after the reports: the largest n of a union that is not large; Lemma S1066+ (a)\n"
  "            if not l_: upd('n of a union that is not large', n_)\n"
  "        g_ = group5(B, n)\n"
  "        if g_ is not None and sorted(g_[1].values()) == [4, 4, 4, 4, 6]:\n"
  "            for l_, n_ in ((lxy, nxy), (lxz, nxz)):\n"
  "                if not l_: assert n_ <= 80, (n, B)\n"
  "            assert r['Sp'] <= 2464, (n, B); upd('S\\' (not both large, B one full group (6,4,4,4,4))', r['Sp'])\n"),
 ("    assert r['Sp'] + r['Np'] <= 11054 and r['IIIo'] <= 17104 and r['E'] == 103230 and r['union'] <= 131388, (n, B)\n",
  "    assert r['Sp'] + r['Np'] <= 11054 and r['IIIo'] <= 17104 and r['E'] == 103230 and r['union'] <= 131388, (n, B)\n"
  "    assert r['Sp'] + r['Np'] <= 10846 and r['IIIo'] <= 16992 and r['union'] <= 131068, (n, B)      # added after the reports: Lemma S1066+ (a), Lemma III1066+, Theorem R1066+ (iv)\n"),
])
print('patched: exh81.py, iiibound.py, t_s.py')
